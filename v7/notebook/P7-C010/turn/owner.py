"""A buyer can pay for the correction of *one* price at a time."""
import sys,time
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from base import random,table,grade,check_finite
from mlp import init,torch,forward,ten,DEVICE,pack

AXES=np.eye(3)
X,Y,Z=AXES
FEE=.0004
REPLAY=.0016


def sphere(g,n):
    x=g.standard_normal((n,3))
    return x/np.linalg.norm(x,axis=-1,keepdims=True)


def triangle(k):
    points=[Z]
    for a,b in [(Z,X),(X,Y),(Y,Z)]:
        for i in range(1,k):
            t=i*np.pi/(2*k)
            points.append(a*np.cos(t)+b*np.sin(t))
        points.append(b)
    return np.array(points)


def roundtrip(n):
    theta=2*np.pi*np.arange(n+1)/n
    s=np.sqrt(7)/4
    c=.75
    x=np.stack((s*c*(np.cos(theta)-1),s*np.sin(theta),s*s*np.cos(theta)+c*c),1)
    x[-1]=Z
    return x


def prepare(keys,w,field,ages=(1024,),read=None,n=4096):
    x=ten(np.stack([sphere(random(int(k),961),n) for k in keys]))
    if field=='general':
        target=.90*x
    elif field=='copies':
        target=.90*x[:,:,:1].expand(-1,-1,3)
    elif field=='alone':
        target=.90*x[:,:,:1]
    elif field=='lien':
        target=.90*x[:,:,[0,2,2]]
    elif field=='person':
        target=.90*x[:,:,[0,1,1]]
    elif field=='split':
        m=np.array([[1.,0.,0.],[1.,1.,1.],[1.,1.,-1.]])
        target=.90*x@ten((m/np.linalg.norm(m,axis=1)[:,None]).T)
    elif field=='rotation':
        m=np.array([[1.,0.,0.],[0.,1.,1.],[0.,1.,-1.]])
        target=.90*x@ten((m/np.linalg.norm(m,axis=1)[:,None]).T)
    else:
        raise ValueError(field)
    p=pack([init(random(int(k),962,w),[3,w,w,target.shape[2]]) for k in keys])
    tape=torch.as_tensor(np.stack([random(int(k),963).integers(n,size=(max(ages),64),
           dtype=np.int64) for k in keys],1),device=DEVICE)
    index=torch.arange(len(keys),device=DEVICE)[:,None]
    opt=torch.optim.Adam(p,lr=.005,fused=DEVICE=='cuda')
    if read and 0 in ages:
        read(p,0)
    for j,idx in enumerate(tape):
        opt.zero_grad(set_to_none=True)
        y=forward(x[index,idx],p)
        (y-target[index,idx]).square().mean((1,2)).sum().backward()
        opt.step()
        if read and j+1 in ages:
            read(p,j+1)
    return p


class Quotes:
    """A common position representation and the original judge's price."""
    def __init__(self,p):
        self.p=p

    @torch.no_grad()
    def get(self,points,layer=1):
        n=len(self.p[0])
        x=ten(np.concatenate([points,-points])).expand(n,-1,-1)
        h=forward(x,self.p,layers=True)
        raw=h[layer].cpu().numpy().astype(float)
        bids=h[-1][...,0].cpu().numpy().astype(float)
        hm=(raw[:,:len(points)]-raw[:,len(points):])/2
        p=(bids[:,:len(points)]-bids[:,len(points):])/2
        check_finite(hm,p)
        return hm,p


def loss(quote,truth):
    return (np.clip(quote,-1.,1.)-truth)**2/4.


def unit(x):
    length=np.linalg.norm(x,axis=-1,keepdims=True)
    return x/np.maximum(length,1e-12)


def apply(vector,w):
    return np.sum(vector*w,axis=-1)


def advance(h,error,select=True):
    # Zero pairing has no possible local improvement.
    e=apply(h,h)
    feasible=e>1.e-16
    alpha=error/np.where(feasible,e,1.)
    return -h*np.where(feasible&select,alpha,0.)[...,None]


def path(h,base,points,policy='local',cost=FEE):
    # h and base include the three axes as the last three rows
    v=np.zeros_like(h[:,0])
    bill=np.zeros(len(h))
    paid=np.zeros(len(h))
    price_change=np.zeros(len(h))
    max_error=np.zeros(len(h))
    for i,n in enumerate(points):
        z=h[:,i]
        current=base[:,i]+apply(z,v)
        debit=loss(current,.5*n[0])
        feasible=apply(z,z)>1.e-16
        decision=feasible&((debit>cost) if policy=='local' else (debit>0.))
        change=advance(z,current-.5*n[0],decision)
        v+=change
        bill+=np.where(decision,cost,debit)
        paid+=decision
        price_change+=np.linalg.norm(change,axis=-1)
        max_error=np.maximum(max_error,np.where(decision,0.,np.abs(current-.5*n[0])))
    prices=base[:,-3:]+np.einsum('nkd,nd->nk',h[:,-3:],v)
    return dict(px=prices[:,0],py=prices[:,1],pz=prices[:,2],
          paid=paid,bill=bill,height=max_error,motion=price_change,
          over=(np.abs(prices).max(1)>1.).astype(float),
          ax=np.abs(prices[:,0]-.50),az=np.abs(prices[:,2]),cost=loss(prices[:,1],0.)),v


def course(reader,points,layer=1,anchor='learned',policy='local',cost=FEE):
    h,q=reader.get(np.vstack((points,AXES)),layer)
    if anchor!='learned':
        q=np.broadcast_to(float(anchor)*np.r_[points[:,0],[1.,0.,0.]],q.shape)
    f,w=path(h,q,points,policy,cost)
    ids=np.r_[np.arange(len(points))[::-1],np.arange(len(points),len(points)+3)]
    r,rev=path(h[:,ids],q[:,ids],points[::-1],policy,cost)
    diff=(f['py']-r['py'])/2.
    out=dict(initial=q[:,-2],dist=diff,spread=np.abs(diff),start_x=q[:,-3],
          two=((f['py']>.08)&(r['py']<-.08)).astype(float),
          flips=((f['py']<-.08)&(r['py']>.08)).astype(float),
          small=(np.abs(diff)<.02).astype(float))
    for x,rec in [('F',f),('R',r)]:
        out.update({x+'_'+name:v for name,v in rec.items()})
    return out


if __name__=='__main__':
    for field in sys.argv[1].split(','):
        for w in map(int,sys.argv[2].split(',')):
            p=prepare(range(32),w,field)
            desk=Quotes(p)
            for anchor in ('learned',.9):
                for k in (2,4,8):
                    r=course(desk,triangle(k),anchor=anchor)
                    print(field,w,anchor,k,*['%.3f'%r[name].mean() for name in
                          'start_x F_py R_py dist two F_ax R_ax F_paid R_paid'.split()],flush=True)
