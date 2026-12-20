"""Experimentally weakening a signal. CPU double, no gradient estimator."""
from pathlib import Path
import numpy as np

SCHOOLS = {'clear':(.85,8.),'usual':(0.,4.),'mild':(.70,4.),'straight':(1.,4.)}
TARGETS = ('turn','partial','unskilled','victory','noisy','static')
LEVELS = (0.,.1,.25,.50,.75,.95)


def paths(root,n,i):
    return Path(root)/'boards'/str(n)/f'{i:04d}'


def incentives(v,key):
    p = v[:,:,1:3,1]
    y = p
    if key=='partial':
        y = v[:,:,3:5,1]
    if key=='unskilled':
        y = np.stack([v[:,:,0,1],-v[:,:,0,1]],axis=2)
    if key=='victory':
        y = v[:,:,1:3,0]
    if key=='static':
        y = np.stack([p[...,0],-p[...,0]],axis=2)
    c = .5*(y[:,:,0]+y[:,:,1])
    d = .5*(y[:,:,0]-y[:,:,1])
    d *= .25 if key=='noisy' else 1.
    return c[:,0]-c[:,1],d[:,0]-d[:,1]


def board(src,n,i,role='study',span=slice(2048,None)):
    with np.load(paths(src,n,i)/f'{role}.npz') as z:
        x = z['f'][span,:,-41:].astype(float)
        v = z['v'][span].astype(float)
    return x,{key:incentives(v,key) for key in TARGETS}


def restore(root,n,i,w,who,step):
    with np.load(paths(root,n,i)/f'{w}_{who}.npz') as f:
        names = [(p,q) for p in f['forms'].tolist() for q in f['items'].tolist()]
        pack = [f[f'p{step}_{j}'].astype(float) for j in range(8)]
        return f['avg'],f['sd'],names,pack


class Scale:
    def __init__(self,x,state,mode,key):
        avg,sd,names,pack = state
        slope,self.level = SCHOOLS[mode]
        self.pos,self.neg = np.array([1.,slope])/np.sqrt(1+slope*slope)
        self.w = [w[names.index((mode,key))] for w in pack]
        self.x = ((x-avg)/sd).reshape(-1,x.shape[-1])
        w = self.w[0]
        self.base = self.x@w[:-1]+self.w[4]
        self.cue = self.level*w[-1:]
        self.ends = {}
        self.hidden = {}
        self.d = {}

    def output(self,r,hold=(),origin=None,delta=None):
        h=self.base+self.cue*r
        gains=[]
        trace=[]
        for layer in range(3):
            if hold:
                gate = self.ends[hold[layer]][layer]
            else:
                gate = np.where(h>=0,self.pos,self.neg)
            h = h*gate
            if origin==layer:
                h = h+delta
            trace.append(h)
            gains.append(gate)
            h = h@self.w[layer+1]+self.w[layer+5]
        val = h[:,0].reshape(-1,2)
        if not hold and origin is None and r in (-1,1):
            self.ends[r]=gains
            self.hidden[r]=trace
        return val[:,0]-val[:,1]

    def components(self):
        up,down = self.output(1),self.output(-1)
        a,b = [self.output(0,(s,)*3) for s in (1,-1)]
        c,d = (up+down)/2,(up-down)/2
        g,q = (a-b)/2,(a+b)/2
        # d-g is the input term. c-q is the interaction in the mean.
        return c,d,g,q

def payout(f,g,a,b):
    return (np.sign(f)@a+np.sign(g)@b)/max(abs(a).sum()+abs(b).sum(),1.e-10)


def direction(a,b):
    return (a@b)/max(1.e-16,b@b)


def norm(a,b):
    return (a@a)/max(1.e-16,b@b)


def threshold(c,d,t):
    a,b = abs(c),abs(d)
    value = np.maximum(a,t*b)
    # Both policies see the same messages, one treats them as certain.
    loss = (a-t*b).clip(0)*((a<b)+.5*(a==b))
    gain = payout(c+d,c-d,c+t*d,c-t*d)
    if value.sum()>1.e-8:
        np.testing.assert_allclose(gain,1-loss.sum()/value.sum(),atol=1.e-10)
    return dict(oracle=value.mean(),irrelevant=(a==0).mean(),optimal=gain,
                boundary=((t*b<a)&(a<b)).mean(),
                slope=b[a<=t*b].sum()/max(b.sum(),1.e-8),
                move=((a<t*b)+.5*(a==t*b)).mean(),
                dominated=(a>b).mean(),cost=loss.mean(),
                ties=(loss*(a==b)).sum()/max(1.e-9,loss.sum()),
                gross=value.sum()/max(b.sum(),1.e-8))


def rule(net):
    c,d,_,_ = net.components()
    return (c@c)/max(1.e-12,(c@c)+(d@d))


def scores(net,truth,meta=None,levels=LEVELS,check=False,share=None):
    c,d,g,q = net.components()
    x,y = truth
    assert d@d>1.e-9
    z = dict(g=direction(g,d),g_size=norm(g,d),anchor=direction(q,c),
             direct=payout(c+d,c-d,x+y,x-y),pulse=norm(d,c) if c@c>1.e-8 else 0.,
             correct=np.sign(d)@y/abs(y).sum().clip(1.e-12),
             fixed=norm(c,d))
    for k in range(3):
        z['gate'+str(k+1)] = np.mean(net.ends[1][k]!=net.ends[-1][k])
    if check:
        for s in (1,-1):
            f = net.output(-s,(s,)*3)
            target = 2*(q+s*g)-(c+s*d)
            np.testing.assert_allclose(f,target,atol=1.e-9)
        num = 1.e-7
        slope = (net.output(1-num)-net.output(-1+num))*.5
        z['edge'] = norm((d-slope)/num-(d-g),d)
    rows = []
    for t in levels:
        u = net.output(t)
        v = net.output(-t) if t else u
        e,j = (u+v)*.5,(u-v)*.5
        ae = (1-t)*q+t*c
        aj = (1-t)*g+t*d
        a,b = x+t*y,x-t*y
        zt = dict(level=t,retain=direction(j,d),
                  impulse=norm(j,d),average=norm(e-c,d),
                  smooth=norm(j-t*d,d),binary=norm(j-d,d),
                  tangent=norm(j-aj,d),amp=norm(e-ae,d),
                  opaque=payout(u,v,a,b),
                  combine=payout(c+t*d,c-t*d,a,b),
                  insist=payout(c+d,c-d,a,b),
                  frozen=payout(ae+aj,ae-aj,a,b),
                  swing=.5-.5*np.mean(np.sign(u)*np.sign(v)),
                  pivot=.5-.5*np.mean(np.sign(c+t*d)*np.sign(c-t*d)))
        if share is not None:
            # Earlier, disjoint and unlabeled offers for calculating share.
            buy = share>=.05
            both = zt['combine']-.02
            zt.update(share=share,buy=float(buy),expense=both,
                      advise=both if buy else zt['insist'],**threshold(x,y,t))
        if meta:
            zt={**meta,**zt}
        rows.append(dict(**zt,**z))
    return rows


def run(params):
    src,root,n,i,w,modes,keys,steps,who,levels,check,*screen = params
    if screen:
        calibration,_ = board(src,n,i,span=slice(768,1280))
    x,target = board(src,n,i)
    rows = []
    for step in steps:
        state = restore(root,n,i,w,who,step)
        for mode in modes:
            for key in keys:
                meta = dict(size=n,seed=i,width=w,mode=mode,topic=key,step=step,who=who)
                share = rule(Scale(calibration,state,mode,key)) if screen else None
                rows.extend(scores(Scale(x,state,mode,key),target[key],meta,levels,check,share))
    return rows
