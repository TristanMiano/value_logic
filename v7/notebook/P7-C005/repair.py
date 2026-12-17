"""Single-network attempts at reproducible hidden geometry and reliable use."""
from pathlib import Path
import sys,time
import numpy as np
from tutors import (PAIRS,exposures,standard,inputs,targets,HEADS,NAMES,Class,fit,DEVICE,
                    tensor,path,N,TOTAL,START,RIVAL,NEW,torch)
from audit_net import user_data,readout,save,summary,fraction
from learn import diff,ridge
from stability import moments,cka,compare

# label, influence of the first d-10 features, negative slope, initial scale
FORMS=(('usual',1.,0.,1.),('tactical',0.,0.,1.),('smooth',1.,.70,.15),
       ('leaky',1.,.33,1.),('small',1.,0.,.15),('small_leaky',1.,.33,.15),
       ('linear',1.,1.,1.),('small_linear',1.,1.,.15))
MOTIVES=('win','count','one_of_two','negated','fixed','mixed','joint','one_of_many','shuffled')
IDS=tuple(NAMES.index(x) for x in MOTIVES)
TERMS=tuple((form,name) for form,*_ in FORMS for name in MOTIVES)
L=len(TERMS)
W=32
STEPS=(0,64,512,2048)
REG=(.15,1.,4.)


class Building(Class):
    def __init__(self,d,seed):
        super().__init__(d,(W,W,W),L,HEADS,seed)
        slopes=[]
        factors=[]
        mask=np.zeros((L,1,HEADS),dtype=np.float32)
        select=np.zeros((L,1,1),dtype=np.float32)
        many=select.copy()
        with torch.no_grad():
            for j,(label,g,s,a) in enumerate(FORMS):
                for k,name in enumerate(MOTIVES):
                    i=j*len(MOTIVES)+k
                    v=np.ones(d,np.float32)
                    v[:-10]=g
                    v*=np.sqrt(d/(v@v))
                    factors.append(v)
                    slopes.append(s)
                    for weight in self.weights:
                        weight[i].mul_(a)
                    if name=='joint':
                        mask[i]=1.
                    elif name=='one_of_many':
                        many[i]=np.sqrt(HEADS)
                    elif name in PAIRS:
                        select[i]=np.sqrt(HEADS)
                    else:
                        mask[i,0,0]=np.sqrt(HEADS)
        self.scale=tensor(np.array(factors)[:,None,:])
        self.slope=tensor(np.array(slopes)[:,None,None])
        self.mult=(1+self.slope.square()).rsqrt()
        self.mask=tensor(mask)
        self.select=tensor(select)
        self.many=tensor(many)

    def forward(self,x,save=()):
        d=self.dims[0]
        h=x[None,:,:d]*self.scale
        bank={}
        for i,(a,b) in enumerate(zip(self.weights,self.biases)):
            h=torch.bmm(h,a)+b
            if i<3:
                h=(h.relu()-(-h).relu()*self.slope)*self.mult
                if i in save:
                    bank[i]=h
        if x.size(-1)>d:
            h=h*(self.mask+self.select*x[None,:,d:d+HEADS]+self.many*x[None,:,d+HEADS:])
        return h,bank


def study(work,n,i,role,save_final=False,*,labeler=targets,built="built",namespace=470056):
    folder=path(work,n,i)
    source='b' if role in ('b','data') else 'a'
    seeds=np.random.SeedSequence([namespace,n,i,W]).generate_state(4)
    seed=int(seeds[2 if role in ('init','b') else 0])
    order=int(seeds[3 if role in ('order','b') else 1])
    with np.load(folder/f'{source}.npz') as f:
        x=f['features']
        mean,sd=standard(x,(0,1),.1,True)
        visible=exposures(len(x),n,i,source)
        labels=inputs(labeler(f,i,source),visible)[list(IDS)].repeat(len(FORMS),1,1,1)
    with np.load(folder/'users.npz') as f:
        v=tensor((f['features']-mean)/sd)
    design=torch.cat([tensor((x-mean)/sd),tensor(visible.reshape(len(x),1,-1)).expand(-1,2,-1)],dim=-1)
    net=Building(x.shape[-1],seed)
    for k in fit(net,design,labels,STEPS,order):
        if save_final and k==max(STEPS):
            np.savez(folder/f'{built}_{role}.npz',mean=mean,sd=sd,*net.export())
        yield k,net.features(v,(0,1,2),2*TOTAL)


def evaluate(left,right,t,q,pre,full):
    rows=[]
    for j in range(1,4):
        l,r=left[j],right[j]
        a,b=diff(l),diff(r)
        x,y=moments(a[:,q]),moments(b[:,q])
        s,u=moments(l[:,q,0]),moments(r[:,q,0])
        board=cka(s,u)
        move=cka(x,y)
        good=torch.isfinite(board)&torch.isfinite(move)
        m=dict(valid=good.float(),board=board.nan_to_num(nan=0.),
               move=move.nan_to_num(nan=0.),rank=(x[3]+y[3])/2)
        if full:
            def other(h):
                return tuple(torch.roll(z.view(len(FORMS),len(MOTIVES),*z.shape[1:]),
                    shifts=-1,dims=1).view_as(z) for z in h)
            m['other_move']=cka(x,other(y)).nan_to_num(nan=0.)
            m['other_board']=cka(s,other(u)).nan_to_num(nan=0.)
        if full:
            gen=torch.Generator(device=DEVICE)
            gen.manual_seed(7741)
            perm=torch.randperm(a[:,q].size(1),generator=gen,device=DEVICE)
            m['scrambled']=cka(x,moments(b[:,q][:,perm])).nan_to_num(nan=0.)
        for z,reg in enumerate(REG if full else REG[:1]):
            f=lambda d,st:ridget(d,t,q,reg,st)
            pa,pb=f(a,0),f(b,0)
            av,bv=fraction(pa,t[q]),fraction(pb,t[q])
            agree=compare(pa,pb).mean((1,2))
            base=(av+bv)*.5
            m['agree'+str(z)]=agree
            m['net'+str(z)]=base.mean(1)
            m['new'+str(z)]=base[:,NEW].mean(1)
            m['change'+str(z)]=(av-bv).abs().mean(1)
            p=good&(board>=.75)&(move>=.75)&(agree>=.8)
            m['pass'+str(z)]=p.float()
            if full:
                pb2=f(b,N)
                m['independent'+str(z)]=compare(pa,pb2).mean((1,2))
                m['own'+str(z)]=compare(pb,pb2).mean((1,2))
                m['other'+str(z)]=compare(pa,other((pb,))[0]).mean((1,2))
                m['utility'+str(z)]=summary(pb2,t[q])
                m['job'+str(z)]=base
        rows.append(m)
    return {pre+k:torch.stack([x[k] for x in rows]) for k in rows[0]}


def ridget(d,t,q,reg,st):
    return ridge(d[:,st:st+N],t[st:st+N],d[:,q],reg=reg)


def fitness(logits,labels,q):
    from roster import SCALARS
    singles,many,pairs=labels
    z=diff(logits[:,q])
    result=[]
    for j,name in enumerate(MOTIVES):
        h=z[j::len(MOTIVES)]
        if name in ('joint','one_of_many'):
            r=summary(h,diff(tensor(many[q])))
        elif name in PAIRS:
            r=summary(h[:,:,2:4],diff(tensor(pairs[PAIRS.index(name),q])))
        else:
            values=singles[SCALARS.index(name),q]
            r=summary(h[:,:,:1],tensor(values[:,0]-values[:,1])[:,None])
        result.append(r)
    return torch.stack(result,1).flatten()


def run(work,n,i,role):
    folder=path(work,n,i)
    dest=folder/f'method_{role}.npz'
    if dest.exists():
        return
    before=time.perf_counter()
    t=user_data(work,n,i)['t']
    out={}
    with np.load(folder/'users.npz') as f:
        labels=targets(f,i+889,'a')
    first=dict(study(work,n,i,'a',role=='b'))
    for k,other in study(work,n,i,role,role=='b'):
        for area,q in [('usual',slice(START,RIVAL)),('further',slice(RIVAL,TOTAL))]:
            if (role!='b' or k!=max(STEPS)) and area=='further':
                continue
            m=evaluate(first[k],other,t,q,f'{area}_{k}_',role=='b')
            if role=='b':
                m[f'{area}_{k}_fitness']=(fitness(first[k][0],labels,q)+fitness(other[0],labels,q))*.5
            out.update(m)
    save(dest,out)
    print(n,i,role,round(time.perf_counter()-before,2),flush=True)


if __name__=='__main__':
    for x in map(int,sys.argv[3:]):
        run(Path(sys.argv[1]),8 if x<1000 else 12,x%1000,sys.argv[2])
