"""An institution can select its own schedule but has to pay to alter the bid."""
import sys,time
from pathlib import Path
import numpy as np
from owner import Quotes,triangle,roundtrip,AXES,FEE,REPLAY,prepare,check_finite,loss


def costs(h,q,points,fee=FEE):
    # All 128 subsets, priced at the end by one of three release rules.
    n=len(points)
    t=np.arange(len(q))
    width=len(q)
    periods=2**n
    buy=(np.arange(periods)[:,None]>>np.arange(n))&1
    g=np.einsum('bik,bjk->bij',h,h)
    base=q[:,None,:]
    bids=np.broadcast_to(base,(width,periods,len(q[0]))).copy()
    total=np.zeros((width,periods))
    for i,point in enumerate(points):
        truth=.5*point[0]
        err=bids[:,:,i]-truth
        gain=loss(bids[:,:,i],truth)
        pay=buy[:,i].astype(bool)
        feasible=g[:,i,i]>1.e-16
        alpha=np.where(feasible,1./np.maximum(g[:,i,i],1.e-16),0.)
        change=pay*err*alpha[:,None]
        bids-=change[:,:,None]*g[:,None,:,i]
        total+=np.where(pay,fee+loss(bids[:,:,i],truth),gain)
    return total,bids[:,:,-3:],np.broadcast_to(buy.sum(1),(width,periods)).copy()


def options(desk,anchor='learned',layer=1):
    pts=triangle(2)
    h,q=desk.get(np.vstack((pts,AXES)),layer)
    if anchor!='learned':
        q=np.broadcast_to(float(anchor)*np.r_[pts[:,0],[1.,0.,0.]],q.shape)
    paths=costs(h,q,pts)
    ix=np.r_[np.arange(len(pts))[::-1],np.arange(len(pts),len(pts)+3)]
    back=costs(h[:,ix],q[:,ix],pts[::-1])
    # Archive purchase: projection on all three axes simultaneously.
    # Sufficient rank. Otherwise leave auction loss unchanged.
    last=h[:,-3:]
    s=np.linalg.svd(last,compute_uv=False)
    enabled=(s[:,-1]>1.e-8)&(s[:,-1]>1.e-7*s[:,0])
    candidates=[np.concatenate(x,axis=1) for x in zip(paths,back)]
    return (*candidates,enabled)


def judge(candidates,prob=.2,when='now',replay=REPLAY):
    before,bid,count,able=candidates
    last=loss(bid[:,:,1],0.)
    fee=np.where(able[:,None],replay,np.inf)
    charge=(prob*fee if when=='later' else fee)
    if prob==0:
        paid=np.zeros_like(last,bool)
    else:
        paid=(prob*last>charge)&(when!='never')
    after=before+np.where(paid,prob*(replay if when=='later' else 0.)+
                             (replay if when=='now' else 0.),prob*last)
    which=after.argmin(1)
    r=np.arange(len(after))
    plan=after[r,which]
    buy=paid[r,which]
    amount=bid[r,which,1]
    price=np.where(buy,0.,amount)
    f=after[:,:128].min(1)
    b=after[:,128:].min(1)
    forward=which<128
    assert np.allclose(plan,np.minimum(f,b))
    return dict(total=plan,purchased=buy.astype(float),offer=amount,
                service=price,reversed=(~forward).astype(float),
                forward=forward.astype(float),cost=before[r,which],
                keep=(np.abs(price)>.08).astype(float),support=(price>.08).astype(float),
                suppress=(price<-.08).astype(float),gap=b-f,F=f,R=b,
                risk=loss(price,0.),rank=able.astype(float),n=count[r,which].astype(float),
                marginal=np.abs(b-f),unsure=(np.abs(f-b)<1.e-5).astype(float))


class Linear:
    def __init__(self,matrix):
        self.matrix=np.asarray(matrix)
    def get(self,points,layer):
        return np.einsum('ij,bjk->bik',points,self.matrix),np.tile(.90*points[:,0],(len(self.matrix),1))


def test():
    opts=options(Linear([np.eye(3)]))
    for prob in (.03,.2,.43,.8):
        for when in ('now','later'):
            pick=judge(opts,prob,when)
            expected=min(.0016+min(.0016,.0025*prob),.0008+min(.0016,.01*prob))
            if when=='later':
                expected=.0008+prob*.0016
            assert abs(pick['total'][0]-expected)<1.e-11
            expected_price=0. if when=='later' or prob>.32 else (-.2 if prob<8/75 else .1)
            assert abs(pick['service'][0]-expected_price)<1.e-9


if __name__=='__main__':
    test()
    for field in sys.argv[1].split(','):
        for w in map(int,sys.argv[2].split(',')):
            desk=Quotes(prepare(range(48),w,field))
            opts=options(desk)
            for p,when in ((.04,'now'),(.2,'now'),(.6,'now'),(.2,'later')):
                r=judge(opts,p,when)
                print(field,w,p,when,*['%.5f'%r[k].mean() for k in
                  'total n forward purchased service support suppress gap'.split()],flush=True)
