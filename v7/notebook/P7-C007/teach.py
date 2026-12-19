"""Can a scalar conditioned on a cue learn a judgment about means?

The target is a single number. No head or auxiliary loss for the distinction.
In a rival design a switch outside the network addresses one of two scores.
"""
import argparse
from pathlib import Path
import time
import numpy as np
from clubs import folder
from support import child
from later import ENDS
from learn import Class,fit,tensor,DEVICE,torch

STYLES = {
    # activation slope, initialization multiplier, effective cue size
    'mild':(.70,.15,4.), 'low':(.25,.15,4.), 'usual':(0.,1.,4.),
    'loud':(0.,.15,8.), 'plain':(0.,.15,4.), 'quiet':(0.,.15,1.),
    'straight':(1.,.15,4.),'near':(.85,.15,4.),'almost':(.95,.15,4.),
    'soft':(.80,.15,2.),'clear':(.85,.15,8.),'dim':(.85,.07,2.),
    'balanced':(.75,.10,6.),'high':(.70,.10,8.)}
BASIC = ('win','lose','margin','loss','count','unsettled','late','gross','delay','lean',
         'turn','coin','static','dual','partial','unskilled','victory','noisy','shuffled')
STEPS = (0,64,512,2048)
ROLES = ('a','b','init','order','data')
FEATURES = 41


def stats(x,axis,low):
    return x.mean(axis,keepdims=True,dtype='f8').astype('f4'), x.std(
        axis,keepdims=True,dtype='f8').clip(low).astype('f4')


def read(path):
    with np.load(path) as z:
        x,v = z['f'][...,-FEATURES:],z['v']
        return x.copy(),v


def labels(v,rng):
    size = len(v)
    assert size%2==0
    sign = (1-2*(rng.permutation(size)%2)).astype('f4')[:,None]
    c = v[:,:,8,1]
    d = .5*(v[:,:,1,1]-v[:,:,2,1])
    switch = c+sign*d
    first = v[:,:,9,1]
    timing = np.abs(np.diff(v[:,:,8:,1],axis=2)).sum(2)
    shuffle = rng.permutation(size)
    assert np.array_equal(switch,np.where(sign>0,v[:,:,1,1],v[:,:,2,1]))
    y = dict(
        win=v[:,:,1,0],lose=v[:,:,2,0],margin=v[:,:,1,1],loss=v[:,:,2,1],
        count=v[:,:,7,0],unsettled=c,late=first,gross=timing,delay=first-c,lean=d,
        turn=switch,coin=switch,static=sign*v[:,:,1,1],dual=switch,
        partial=np.where(sign>0,v[:,:,3,1],v[:,:,4,1]),
        unskilled=sign*v[:,:,0,1],victory=np.where(sign>0,v[:,:,1,0],v[:,:,2,0]),
        noisy=c+.25*sign*d,shuffled=switch[shuffle])
    return y,sign


def scheme(kind,items):
    return [(name,key) for name in kind for key in items]


class Cued(Class):
    def __init__(self,design,width,seed):
        super().__init__(FEATURES+1,(width,)*3,len(design),2,seed)
        # All teachers share the initial random matrices. Their gradients,
        # Adam moments and subsequent parameters are separate.
        slope,amplitude,clock,split = [],[],[],[]
        for name,topic in design:
            beta,scale,level = STYLES[name]
            slope.append(beta)
            amplitude.append(scale)
            clock.append(level if topic in ('turn','static','partial','unskilled',
                                             'victory','noisy','shuffled') else 0.)
            split.append(float(topic=='dual'))
        self.tell = tensor(clock).view(-1,1,1)
        self.pair = tensor(split).view(-1,1,1)
        self.slope = tensor(slope).view(-1,1,1)
        self.norm = torch.rsqrt(1+self.slope.square())
        with torch.no_grad():
            a = tensor(amplitude).view(-1,1,1)
            for w in self.weights:
                w.mul_(a)

    def forward(self,x,save=()):
        assert x.ndim==2
        s = x[None,:,-1:]
        h = torch.cat([x[None,:,:-1].expand(self.batch,-1,-1),s*self.tell],-1)
        hidden = {}
        for j,(w,b) in enumerate(zip(self.weights,self.biases)):
            h = h.bmm(w)+b
            if j<3:
                h = torch.where(h>=0,h,h*self.slope)*self.norm
                if j in save:
                    hidden[j] = h
        which = .5*(1-s)*self.pair
        y = (1-which)*h[:,:,:1]+which*h[:,:,1:]
        return y,hidden


def location(dest,n,trial,width,role):
    return folder(dest,n,trial)/f'{width}_{role}.npz'


def train(root,dest,n,trial,width,role,forms,items=BASIC,steps=STEPS,
          lesson=labels,overwrite=False,graph=True):
    target = location(dest,n,trial,width,role)
    if target.exists() and not overwrite:
        with np.load(target) as z:
            assert z['forms'].tolist()==list(forms) and z['items'].tolist()==list(items)
            assert z['steps'].tolist()==list(steps)
        return
    mark = [707027,n,trial,width]
    data = int(role in ('b','data'))
    init = child(*mark,1,int(role in ('b','init')))
    order = child(*mark,2,int(role in ('b','order')))
    seed = child(*mark,3,data)
    style = scheme(forms,items)
    x,v = read(folder(root,n,trial)/('ab'[data]+'.npz'))
    y,sign = lesson(v,np.random.default_rng(seed))
    a,b = stats(x,(0,1),.1)
    inputs = tensor(np.concatenate([(x-a)/b,np.repeat(sign[:,:,None],2,1)],axis=2))
    outcomes = np.stack([y[k] for k in items],axis=0)
    mu,sd = stats(outcomes,(1,2),1.e-5)
    targets = tensor(np.tile(((outcomes-mu)/sd)[:,:,:,None],(len(forms),1,1,1)))
    net = Cued(style,width,init)
    blob = dict(forms=forms,items=items,steps=steps,avg=a,sd=b,labels=mu,scales=sd,
                size=n,trial=trial,role=role,width=width,seed=seed,init=init,order=order)
    for step in fit(net,inputs,targets,steps,order,graph=graph):
        for j,w in enumerate(net.export()):
            assert np.isfinite(w).all()
            blob[f'p{step}_{j}'] = w
    target.parent.mkdir(exist_ok=True,parents=True)
    tmp = target.with_suffix('.part')
    with tmp.open('wb') as f:
        np.savez(f,**blob)
    tmp.replace(target)


def select(root,dest,n,trial,width,forms,roles,items=BASIC,steps=STEPS,
           lesson=labels,overwrite=False):
    for who in roles:
        start = time.perf_counter()
        train(root,dest,n,trial,width,who,forms,items,steps,lesson,overwrite)
        print(n,trial,width,who,round(time.perf_counter()-start,3),flush=True)


def command():
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--sizes',type=int,nargs='+',default=[12,16])
    p.add_argument('--widths',type=int,nargs='+',default=[32])
    p.add_argument('--forms',nargs='+',default=list(STYLES))
    p.add_argument('--first',type=int,default=0)
    p.add_argument('--last',type=int,default=1)
    p.add_argument('--extra',type=int,default=0)
    p.add_argument('--overwrite',action='store_true')
    return p.parse_args()


if __name__=='__main__':
    args = command()
    for trial in range(args.first,args.last):
        for n in args.sizes:
            for w in args.widths:
                select(args.root,args.dest,n,trial,w,args.forms,
                       ROLES if trial<args.first+args.extra else ('a','b'),overwrite=args.overwrite)
