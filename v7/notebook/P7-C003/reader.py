"""Independent ReLU appraisals of evidence with cash shared across resolutions."""
from pathlib import Path
import argparse
import numpy as np
from library import batches,tests


def initialization(seeds,d,width,depth,offset):
    rngs=[np.random.default_rng([int(k),58909,offset,width]) for k in seeds]
    stack=[]
    for a,b in zip([d]+[width]*depth,[width]*depth+[1]):
        scale=np.sqrt(2/a) if b!=1 else .3/np.sqrt(a)
        m=np.array([r.normal(0,scale,(a,b)) for r in rngs])
        stack.append(m)
    return stack


def learn(data,seeds,branch,width=24,depth=2,steps=384,l2=1.e-6,offset=4):
    import torch
    torch.set_num_threads(1)
    w,z,r=[torch.tensor(k,dtype=torch.float32) for k in data]
    shape=z.shape
    x=z.reshape(len(w),-1,z.shape[-1])
    stack=initialization(seeds,x.shape[-1],width,depth,offset)
    tensors=[torch.tensor(t,dtype=torch.float32,requires_grad=True) for t in stack]
    opt=torch.optim.Adam(tensors,lr=.008)
    for j in range(steps):
        u=x
        for W in tensors[:-1]:
            u=torch.relu(torch.bmm(u,W))
        y=torch.bmm(u,tensors[-1]).reshape(shape[:-1])
        error=w*y-r
        if not branch:
            error=error.sum(dim=-1)
        loss=(error**2).sum()/w.shape[1]+l2*sum((t*t).sum() for t in tensors)
        opt.zero_grad()
        loss.backward()
        opt.step()
    return [t.detach().numpy().astype(float) for t in tensors]


def reader(stack):
    # Evaluate a common collection of channels under independent weights.
    def apply(z):
        u=z.reshape(-1,z.shape[-1])
        for W in stack[:-1]:
            u=np.maximum(u@W,0.)
        return (u@stack[-1])[...,0].reshape(len(stack[0]),*z.shape[:-1])
    return apply


def part(seeds,d,n,branch,width,depth,steps=384,answers=2,samples=512):
    w,z,y=batches(seeds,d,n,samples,answers)
    return learn((w,z,y),seeds,branch,width,depth,steps)


if __name__=='__main__':
    tests()
