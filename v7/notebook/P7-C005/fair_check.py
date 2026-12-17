"""Test exposure masking, hidden geometry and isolation of concurrent networks."""
import numpy as np
import torch
from tutors import (NAMES,FIRST,NS,HEADS,Stack,DEVICE,exposures,tensor,inputs)
from learn import Class,diff,levels
from stability import moments,cka


def check():
    rng=np.random.default_rng(451)
    n=512
    v=exposures(n,8,201,'a')
    m=tensor(v)
    assert np.all(v.sum(axis=-1)==1)
    assert np.all(v.sum(axis=0)[0,2:4]==n//2) and np.all(v.sum(axis=0)[1]==n//HEADS)
    x=tensor(rng.normal(size=(n,2,17)))
    s=rng.normal(size=(NS,n,2))
    j=rng.normal(size=(n,2,16))
    c=rng.normal(size=(len(NAMES)-FIRST-2,n,2,2))
    y=inputs((s,j,c),v)
    change=c.copy()
    for col in range(2):
        change[...,col][:,v[:,0,col+2]==0]=200
    other=j.copy()
    for col in range(16):
        other[v[:,1,col]==0,:,col]=-90
    alt=inputs((s,other,change),v)
    assert (y[FIRST:-1]==alt[FIRST:-1]).all()
    assert (y[-1]!=alt[-1]).any()
    design=torch.cat((x,m.reshape(n,1,-1).expand(-1,2,-1)),-1)
    group=Stack(17,32,447)
    solo=Class(17,(32,)*3,1,16,447)
    i=NAMES.index('one_of_two')
    group_pred,group_h=group.forward(design.flatten(0,1),(0,1,2))
    solitary,solo_h=solo.forward(x.flatten(0,1),(0,1,2))
    for k in range(3):
        torch.testing.assert_close(group_h[k][i],solo_h[k][0],atol=1.e-5,rtol=1.e-5)
    loss=group_pred.view_as(y)-y
    (.5*(diff(loss).square()+levels(loss).square()).sum()/(n*HEADS)).backward()
    # Independent loss directly selects only the one observed output on each example.
    actual=solitary.view(n,2,HEADS)
    chosen=m[:,0].argmax(-1)
    idx=torch.arange(n,device=DEVICE)
    z=actual[idx,:,chosen]-y[i,idx,:,chosen]/np.sqrt(HEADS)
    own=((z[:,0]-z[:,1]).square()+z.mean(1).square()).mean()*.5
    own.backward()
    for a,b in zip(group.parameters,solo.parameters):
        torch.testing.assert_close(a.grad[i],b.grad[0],atol=2.e-5,rtol=1.e-5)
    # Independent direct U-centering of Gram matrices.
    def u(z):
        w=z@z.T
        np.fill_diagonal(w,0)
        a=w.sum(0)/(len(w)-2)
        h=w-a-a[:,None]+a.sum()/(len(w)-1)
        np.fill_diagonal(h,0)
        return h/np.linalg.norm(h)
    a=rng.normal(size=(156,96))
    b=a+rng.normal(size=a.shape)
    fast=cka(moments(tensor(a[None])),moments(tensor(b[None])))
    assert abs(fast.item()-(u(a)*u(b)).sum())<1.e-5
    print(DEVICE,'selective labels, isolated gradients, geometry OK')


if __name__=='__main__':
    check()
