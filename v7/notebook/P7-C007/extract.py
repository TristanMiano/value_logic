"""Pairwise audit of hidden activity, independent pupils and changes of setting."""
import argparse
from pathlib import Path
import time
import numpy as np
from pupils import (paired,whole,panel,L,Q,clients,ports,train_ridge,School,
                    score,as_numpy,diff,agree,tensor,torch,DEVICE)
from teach import STEPS,ROLES,location,read,folder,labels,stats


def basic(root,n,i,which='study'):
    f,v = read(folder(root,n,i)/(which+'.npz'))
    return tensor(f),v


def merge(root,n,i):
    x,v = basic(root,n,i)
    f,u = basic(root,n,i,'deeper')
    q,z = basic(root,20,i)
    # Train the pupils at n. The separate recharge uses the 20-board
    # labels instead. No refit is made on the eight-vacancy condition.
    allx = torch.cat([x,f,q[:L],q[Q:]])
    alls = torch.cat([clients(v),clients(u),clients(z)[:L],clients(z)[Q:]])
    cut = len(x)+len(f)
    assert len(q)==len(x)==2*Q
    return allx,alls,cut


def shift(a,b,y,cut):
    x,z = diff(a),diff(b)
    px,pz = train_ridge(x,y),train_ridge(z,y)
    qx,qz = train_ridge(x,y,lo=cut),train_ridge(z,y,lo=cut)
    rows = {}
    for name,lo,hi in [('home',2*Q,cut),('far',cut+L,len(y)),('adapt',cut+L,len(y))]:
        pa,pb = (qx,qz) if name=='adapt' else (px,pz)
        j = slice(lo-Q,hi-Q)
        truth = y[lo:hi]
        rows[name] = panel(.5*(score(pa[:,j],truth)+score(pb[:,j],truth)))
        rows[name+'_agree'] = agree(pa[:,j],pb[:,j]).mean((1,2))
    return rows


def joined(root,netpair,x,y,cut):
    g,h = netpair
    data = []
    for s in (1,-1):
        a = g.run(x,s,(2,))[1][2]
        b = h.run(x,s,(2,))[1][2]
        data.append(shift(a,b,y,cut))
    return {tag:torch.stack([d[tag] for d in data]) for tag in data[0]}


def standard_map(root,n,i,role,network,x):
    # Explicit two conditional affine scores with an intercept. Same
    # visible labels as dual. Contingency supplied, roles not inferred.
    f,v = read(folder(root,n,i)/(role+'.npz'))
    with np.load(location(network[0],n,i,network[1],role)) as z:
        seed = int(z['seed'])
    y,sign = labels(v,np.random.default_rng(seed))
    a,b = stats(f,(0,1),.1)
    g = ((f-a)/b).astype(float)
    ones = np.ones_like(g[:,:,:1])
    g = np.concatenate([g,ones],axis=2)
    param = []
    for s in (1,-1):
        q = sign[:,0]==s
        r = g[q]
        z = y['turn'][q].astype(float)
        def split(v):
            return np.concatenate([v[:,0]-v[:,1],v.mean(1)])
        design,values = split(r),split(z)
        gram = design.T@design
        gram[:-1,:-1] += 1.e-6*(gram.trace()/len(gram))*np.eye(len(gram)-1)
        param.append(np.linalg.solve(gram,design.T@values))
    w = np.stack(param,axis=1)
    m = (x-tensor(a))/tensor(b)
    return (m@tensor(w[:-1])+tensor(w[-1]))[None]


def control(root,dest,n,i,width,x,y,cut):
    out = {}
    a,b = [standard_map(root,n,i,k,(dest,width),x) for k in ('a','b')]
    # All single-score pupils use the first 256 offers for fit.
    def both(tag,g,h):
        one = paired(g[:,:2*Q],h[:,:2*Q],y[:2*Q])
        out[tag+'_gain'] = panel(one['gain']).flatten()
        out[tag+'_primary'] = torch.cat([one[k] for k in ('board','move','decisions')])
        far = shift(g,h,y,cut)
        out[tag+'_shift'] = torch.cat([far[k] for k in ('home','far','adapt')]).flatten()
    both('affine',a,b)
    g,h = (
        torch.stack([u.mean(-1),.5*(u[...,0]-u[...,1])],-1) for u in (a,b))
    both('common',g[...,:1],h[...,:1])
    both('slant',g[...,1:],h[...,1:])
    mu = x[:L].mean(dim=(0,1))
    sd = x[:L].std(dim=(0,1),unbiased=False).clamp_min(.1)
    basic = ((x-mu)/sd)[None]
    both('tactic',basic[..., -10:],basic[..., -10:])
    both('raw',basic,basic)
    return out


def load(root,n,i,width,role):
    return folder(root,n,i)/f'read_{width}_{role}.npz'


def track(root,dest,n,i,width,role,overwrite=False):
    p = load(dest,n,i,width,role)
    if p.exists() and not overwrite:
        return
    start = time.perf_counter()
    a,b = nets = [School(dest,n,i,width,key) for key in ('a',role)]
    x,v = basic(root,n,i)
    blob = {}
    def keep(tag,row):
        for k,value in as_numpy(row).items():
            blob[tag+k] = value
    with torch.no_grad():
        for step in STEPS if role=='b' else STEPS[-1:]:
            rows,marks = whole(*nets,x,v,step,(0,1,2),extra=step==STEPS[-1] and role=='b')
            keep(f'm{step}_',marks)
            out = {}
            for name in rows[1,0]:
                out[name] = torch.stack([rows[j,k][name] for j in (1,-1) for k in range(3)])
            keep(f'g{step}_',out)
            del rows,marks,out
        if role=='b':
            g,y,cut = merge(root,n,i)
            keep('q_',joined(root,nets,g,y,cut))
            keep('ctrl_',control(root,dest,n,i,width,g,y,cut))
    blob.update(forms=a.forms,items=a.items,size=n,trial=i,width=width,role=role)
    tmp = p.with_suffix('.part')
    with tmp.open('wb') as f:
        np.savez(f,**blob)
    tmp.replace(p)
    print(n,i,width,role,round(time.perf_counter()-start,2),flush=True)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--sizes',type=int,nargs='+',default=[12,16])
    p.add_argument('--widths',type=int,nargs='+',default=[32,64])
    p.add_argument('--first',type=int,default=100)
    p.add_argument('--last',type=int,default=180)
    p.add_argument('--extra',type=int,default=8)
    p.add_argument('--overwrite',action='store_true')
    a = p.parse_args()
    for i in range(a.first,a.last):
        for n in a.sizes:
            for w in a.widths:
                for role in (ROLES[1:] if i<a.first+a.extra else ['b']):
                    track(a.root,a.dest,n,i,w,role,a.overwrite)
