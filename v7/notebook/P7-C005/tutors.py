"""Teachers for adaptive play. Reuse C004's common-initialization batched optimizer."""
from pathlib import Path
import os,sys,time
os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG',':4096:8')
import numpy as np
from banks import path, costs, N, MAP, START, MAIN, RIVAL, TOTAL, NEW, TRAIN
from legacy import FOUND
from learn import tensor,Class,fit,DEVICE
import torch

SCALARS=('random_win','random_loss','half_win','win','lose','margin','anti_margin',
         'edge','corner','churn','initiative','derivative','weight','count','mine',
         *FOUND,'neutral_space','shuffled')
PAIRS=('same','negated','related','mixed','victories','fixed','blur','one_of_two')
NAMES=(*SCALARS,'dual',*PAIRS,'one_of_many','joint')
NS=len(SCALARS)
FIRST=NS+1
HEADS=16
TIMES=(64,512,2048)
WIDTHS=(32,96)
ROLES=('a','b','init','order','data')


def targets(data,index,source):
    r=data['v'].astype(np.float64)
    v=r[:,:,0]
    plus=r[:,:,3]
    minus=r[:,:,4]
    rng=np.random.default_rng([3431,index,int(source=='b')])
    values=[
        v[...,0],-v[...,0],r[:,:,1,0],plus[...,0],minus[...,0],plus[...,1],minus[...,1],
        plus[...,4],plus[...,5],plus[...,20],(plus[...,1]+minus[...,1])*.5,
        r[:,:,6,1],(plus[...,1]-minus[...,1])*.5,
        data['tally'][:,:,2],data['aux'][...,2],*np.moveaxis(plus[:,:,22:27],-1,0),
        v[...,23],plus[rng.permutation(len(v)),:,0]]
    assert len(values)==len(SCALARS)
    a=plus[...,1]
    pairs=[(a,a),(a,-a),(a,plus[...,4]),(a,plus[...,16]),
           (plus[...,0],minus[...,0]),(v[...,1],-v[...,1]),
           (r[:,:,1,1],r[:,:,2,1]),(a,minus[...,1])]
    assert len(pairs)==len(PAIRS)
    return np.stack(values),costs(r)[...,:HEADS],np.stack([np.stack(x,-1) for x in pairs])


def standard(x,l,minimum=1.e-5,stats=False):
    a=x.mean(l,keepdims=True,dtype='f8')
    b=x.std(l,keepdims=True,dtype='f8').clip(minimum)
    if stats:
        return a.astype('f4'),b.astype('f4')
    return ((x-a)/b).astype('f4')


class Stack(Class):
    """Extra outputs are masked for the scalar tasks. Sum loss over teachers."""
    def __init__(self,size,width,seed):
        super().__init__(size,(width,)*3,len(NAMES),HEADS,seed)
        mask=np.zeros((len(NAMES),1,HEADS),np.float32)
        mask[:NS,0,0]=np.sqrt(HEADS)
        mask[NS,0,2:4]=np.sqrt(HEADS/2)
        mask[FIRST:-2,0,2:4]=np.sqrt(HEADS)
        mask[-2,0]=np.sqrt(HEADS)
        mask[-1,0]=1.
        self.mask=tensor(mask)

    def forward(self,x,save=()):
        # Last 32 coordinates are cost-free supervision masks, inaccessible
        # to the entire network. Omit them at test and when exporting.
        d=self.dims[0]
        p,h=super().forward(x[...,:d],save)
        if x.size(-1)==d:
            return p*self.mask,h
        assert x.ndim==2 and x.size(-1)==d+2*HEADS
        visible=x[:,d:].view(-1,2,HEADS).transpose(0,1)
        return torch.cat([p[:FIRST]*self.mask[:FIRST],
                          p[FIRST:-2]*visible[:1]*np.sqrt(HEADS),
                          p[-2:-1]*visible[1:]*np.sqrt(HEADS),
                          p[-1:]],dim=0),h


def exposures(size,n,index,source):
    assert size%HEADS==0
    rng=np.random.default_rng([2321,n,index,int(source=='b')])
    channels=[2+rng.permutation(size)%2,rng.permutation(size)%HEADS]
    return np.eye(HEADS,dtype='f4')[np.stack(channels,-1)]


def inputs(labels,visible):
    s,j,paired=labels
    y=torch.zeros((len(NAMES),len(j),2,HEADS),device=DEVICE)
    y[:NS,:,:,0]=tensor(standard(s,(1,2)))*np.sqrt(HEADS)
    y[-1]=tensor(standard(j,(0,1)))
    y[NS,:,:,2:4]=y[-1,:,:,2:4]*np.sqrt(HEADS/2)
    for i in (0,1):
        for k in range(HEADS):
            mask=visible[:,i,k]!=0
            if mask.any():
                where=tensor(mask).bool()
                if i==0:
                    y[FIRST:-2,where,:,k]=tensor(
                        standard(paired[...,k-2][:,mask],(1,2)))*np.sqrt(HEADS)
                else:
                    y[-2,where,:,k]=tensor(
                        standard(j[mask,:,k],(0,1)))*np.sqrt(HEADS)
    return y


def train(work,n,index,width,role='a',times=TIMES,save_last=True):
    folder=path(work,n,index)
    source='b' if role in ('b','data') else 'a'
    seeds=np.random.SeedSequence([470056,n,index,width]).generate_state(4)
    seed=int(seeds[2 if role in ('init','b') else 0])
    order=int(seeds[3 if role in ('order','b') else 1])
    with np.load(folder/f'{source}.npz') as data:
        train=data['features']
        mean,sd=standard(train,(0,1),.1,True)
        visible=exposures(len(train),n,index,source)
        values=inputs(targets(data,index,source),visible)
    with np.load(folder/'users.npz') as f:
        user=f['features']
    X=tensor((train-mean)/sd)
    schools=Stack(X.size(-1),width,seed)
    tags=tensor(visible.reshape(len(train),1,-1)).expand(-1,2,-1)
    X=torch.cat((X,tags),dim=-1)
    U=tensor((user-mean)/sd)
    for k in fit(schools,X,values,times,order,batch=256):
        out,h,m,z=schools.features(U,save=(0,1,2),limit=2*TOTAL)
        if save_last and k==max(times):
            file=folder/f'final{width}_{role}.npz'
            np.savez(file,mean=mean,sd=sd,step=k,*schools.export())
        yield k,(out,h,m,z)


def profile(work,n,index,width,roles):
    start=time.perf_counter()
    print(n,index,width,DEVICE,flush=True)
    for role in roles:
        for k,bank in train(work,n,index,width,role):
            print(role,k,round(time.perf_counter()-start,3),float(bank[0][:-1,...,0].std()),
                  float(bank[-1].std()),flush=True)


if __name__=='__main__':
    profile(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5:])
