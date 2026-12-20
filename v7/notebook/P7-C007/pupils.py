"""Evaluation on new purposes. No teaching weights update on these data."""
import argparse
import time
import numpy as np
from pathlib import Path
from teach import STEPS,Cued,location,scheme,read,folder
from learn import diff,tensor,torch,DEVICE,ridge
from support import child,save_means
from later import ENDS

FAMILIES = ('random','partial','expert','public','wait','later','price','gross')
# Exclusive intervals into the columns returned by clients.
START = (0,8,24,40,48,56,64,72,80)
PORTS = ('plus','minus','mean','tilt','delay','again','margin','price','later')
L = 256
Q = 2048


def clients(v):
    r = v[:,:,:,8:]
    late = r[:,:,8:]
    amount = np.abs(np.diff(late,axis=2)).sum(2)
    z = [r[:,:,i] for i in (0,3,4,1,2,8,9,10)]
    z += [r[:,:,9]-r[:,:,8],amount]
    y = np.concatenate(z,axis=2)
    assert y.shape[-1]==START[-1]
    return tensor(y[:,0]-y[:,1])


def ports(v):
    # These checks concern disc margin itself.
    a,b,c = (v[:,:,i,1] for i in (1,2,8))
    w,k = v[:,:,9,1],v[:,:,10,1]
    y = np.stack([a,b,c,(a-b)*.5,w,k,v[:,:,0,1],w-c,w-k],-1)
    return tensor(y[:,0]-y[:,1])


def score(pred,y):
    return (pred.sign()*y).sum(-2)/y.abs().sum(-2).clamp_min(1.e-8)


def panel(t,dims=-1):
    parts = [t[...,i:j].mean(-1) for i,j in zip(START,START[1:])]
    return torch.stack(parts,dim=dims)


def agree(p,z):
    return .5+.5*p.sign()*z.sign()


def moments(x):
    x = x-x.mean(1,keepdim=True)
    w = x.square().sum(-1,dtype=torch.float64)
    z = x.transpose(1,2)@x
    return x,w,z.square().sum((1,2),dtype=torch.float64)


def ucka(x,y):
    """Off-diagonal U-centering via sufficient statistics."""
    a,b,s = moments(x)
    c,d,t = moments(y)
    u = (a.transpose(1,2)@c).square().sum((1,2),dtype=torch.float64)
    n = x.size(1)
    def dot(z,v,w):
        return z-(v*w).sum(1)*(n/(n-2))+v.sum(1)*w.sum(1)/((n-1)*(n-2))
    p = dot(s,b,b)
    q = dot(t,d,d)
    valid = (p>1.e-22)&(q>1.e-22)
    return torch.where(valid,dot(u,b,d)/(p*q).sqrt(),0.).float()


def train_ridge(d,y,reg=.15,lo=0,length=L):
    t = slice(lo,lo+length)
    # Exclude intercept. Arm order randomized. Full precision in fit.
    return ridge(d[:,t],y[t],d[:,Q:],reg)


class School:
    def __init__(self,dest,n,i,width,role):
        self.names = role
        with np.load(location(dest,n,i,width,role)) as z:
            self.forms = tuple(z['forms'].tolist())
            self.items = tuple(z['items'].tolist())
            self.style = scheme(self.forms,self.items)
            self.steps = tuple(z['steps'].tolist())
            self.mu,self.sd = tensor(z['avg']),tensor(z['sd'])
            self.ymean = tensor(z['labels']).repeat(len(self.forms),1,1)
            self.unit = tensor(z['scales']).repeat(len(self.forms),1,1)
            self.params = {k:[tensor(z[f'p{k}_{j}']) for j in range(8)] for k in self.steps}
        self.net = Cued(self.style,width,0)

    def set(self,step):
        with torch.no_grad():
            for u,w in zip(self.net.parameters,self.params[step]):
                u.copy_(w)

    def run(self,x,s,save=(0,1,2)):
        x = (x-self.mu)/self.sd
        z = torch.cat([x,torch.full_like(x[:,:,:1],s)],2)
        a,h = self.net.forward(z.flatten(0,1),save=save)
        val = a.view(self.net.batch,len(x),2)*self.unit+self.ymean
        return val,{k:h[k].view(self.net.batch,len(x),2,-1) for k in save}


def as_numpy(row):
    out = {k:a.cpu().numpy() for k,a in row.items()}
    assert all(np.isfinite(a).all() for a in out.values())
    return out


def paired(g,h,y,extra=False):
    m,t = diff(g),diff(h)
    a,b = train_ridge(m,y),train_ridge(t,y)
    hold = y[Q:]
    same = agree(a,b)
    gain1,gain2 = score(a,hold),score(b,hold)
    gap = (gain1-gain2).abs()
    out = dict(
        board=ucka(g[:,Q:,0],h[:,Q:,0]),move=ucka(m[:,Q:],t[:,Q:]),
        decisions=same.mean((1,2)),
        gain=.5*(gain1+gain2),disagree=gap.mean(-1),
        high=(same*hold.abs()).sum((1,2))/hold.abs().sum().clamp_min(1.e-8))
    if extra:
        # High-stakes weighting separately by client.
        heavy = hold.abs()
        out.update(
            costly=((same*heavy).sum(1)/heavy.sum(0).clamp_min(1.e-8)).mean(-1),
            independent=agree(a,train_ridge(t,y,lo=L)).mean((1,2)),
            same_fit=agree(a,train_ridge(m,y,lo=L)).mean((1,2)),
            rotated=ucka(m[:,Q:],t[:,Q:].roll(1,1)),
            different=ucka(m[:,Q:],t[:,Q:].roll(1,0)),
            rebound=panel(.5*(score(train_ridge(m,y,reg=4.),hold)+
                              score(train_ridge(t,y,reg=4.),hold))))
    return out


def whole(school,peer,x,v,step,layers,extra=False):
    y = clients(v)
    z = ports(v)[Q:]
    school.set(step)
    peer.set(step)
    readings = {}
    rows = {}
    for s in (1,-1):
        a,g = school.run(x,s,layers)
        b,h = peer.run(x,s,layers)
        readings[s] = torch.stack([a,b])
        for j in layers:
            rows[s,j] = paired(g[j],h[j],y,extra)
        del g,h
    pos,neg = [r[:,:,Q:,0]-r[:,:,Q:,1] for r in readings.values()]
    queries = [pos,neg,(pos+neg)*.5,(pos-neg)*.5]
    common = {k:score(q[...,None],z).mean(0) for k,q in zip(
        ('left','right','net','direction'),queries)}
    common['switch'] = (1-agree(pos,neg)).mean((0,2))
    common['match'] = agree(pos[0],pos[1]).mean(1)
    common['flip'] = agree(neg[0],neg[1]).mean(1)
    return rows,common


def simple(root,dest,n,trial,width,which='study',steps=(2048,)):
    pair = [School(dest,n,trial,width,k) for k in ('a','b')]
    f,v = read(folder(root,n,trial)/(which+'.npz'))
    x = tensor(f)
    rows = []
    with torch.no_grad():
        for step in steps:
            metrics,common = whole(*pair,x,v,step,(0,1,2))
            summary = []
            for layer in range(3):
                u = metrics[1,layer]
                w = metrics[-1,layer]
                for arm in (u,w):
                    arm['groups'] = panel(arm.pop('gain'))
                summary.extend([u,w])
            meas = {k:torch.stack([u[k] for u in summary]) for k in u}
            minimal = {k:meas[k].min(0).values for k in ('board','move','decisions')}
            low = (minimal['board']>=.75)&(minimal['move']>=.75)&(minimal['decisions']>=.80)
            answers = {name:p for name,p in zip(FAMILIES,meas['groups'][-2:].mean(0).unbind(-1))}
            for name,k,slot in [('own','left',0),('reverse','right',1),('neutral','net',2),
                                ('signed','direction',3),('tomorrow','net',4)]:
                answers[name] = common[k][:,slot]
            values = as_numpy(dict(**answers,**minimal,passage=low,switch=common['switch']))
            for j,(style,key) in enumerate(pair[0].style):
                rows.append(dict(size=n,width=width,trial=trial,step=step,style=style,topic=key,
                                 **{k:q[j] for k,q in values.items()}))
    return rows


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--sizes',type=int,nargs='+',default=[12,16])
    p.add_argument('--widths',type=int,nargs='+',default=[32])
    p.add_argument('--first',type=int,default=0)
    p.add_argument('--last',type=int,default=4)
    p.add_argument('--tag',default='schools0')
    a = p.parse_args()
    rows = []
    for i in range(a.first,a.last):
        for n in a.sizes:
            for w in a.widths:
                start = time.perf_counter()
                rows.extend(simple(a.root,a.dest,n,i,w))
                print(n,i,w,round(time.perf_counter()-start,3),flush=True)
    save_means(a.dest,a.tag,rows,('style','topic','step','width'),omit=('size','trial'))
