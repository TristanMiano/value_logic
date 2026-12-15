"""Paired environments. Ordinary contracts with all first two moments fixed."""
import numpy as np
from jobs import Arm, UNIT, frame, record, truth, pair, rand, train


def challenge(arm,n=512,radius=.20,stream=90):
    g=rand(arm.seed,stream)
    o=arm.o
    # Take three independent isotropic vectors in the old comparison's
    # invisible plane, and include their simultaneous negatives.
    b=record(arm.test,frame(arm.seed))
    b[0]=0.
    b=b/np.linalg.norm(b)
    z=g.normal(size=(n,3,4))
    z[:,:,0]=0.
    z=z-(z@b)[:,:,None]*b
    z=radius*z/np.linalg.norm(z,axis=2,keepdims=True)
    z=np.concatenate([z,-z])
    u,v,t=np.moveaxis(z+.5*UNIT,1,0)
    # The price of a joint project under the zero-third-interaction rule.
    k=.5*(pair(u,v)+pair(v,t)+pair(t,u))-.25
    probs=truth(u,o)*truth(v,o)*truth(t,o)
    y=probs.mean(1)
    assert abs((y-k)[:n]+(y-k)[n:]).max()<1.e-12
    assert ((k>=0)&(k<=1)).all()
    return u,v,t,k,y


def options(f,arm,n=512,radius=.20):
    u,v,t,k,y=challenge(arm,n,radius)
    uv=f(u,v)
    decision=f(uv,t)[:,0]
    probe=pair(uv,t)
    good=y>k
    signal=abs(y-k)
    err=lambda value: ((value>k)!=good)
    cost=lambda value: (signal*err(value)).sum()/signal.sum()
    return [signal.mean(),1-err(decision).mean(),1-err(probe).mean(),cost(decision),cost(probe)]


def development():
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--activation", default="silu")
    p.add_argument("--width",type=int,default=48)
    p.add_argument("--steps",type=int,default=4096)
    p.add_argument("--n",type=int,default=2)
    p.add_argument("--arms",nargs="+",default=["paid","three","four","four_tied","varied"])
    a=p.parse_args()
    arms=[Arm(i,name.split("_")[0],name.endswith("_tied"),twin)
          for name in a.arms for i in range(401,401+a.n) for twin in (False,True)]
    print("Arm | mean absolute margin, choice accuracy, paired-reader accuracy, normalized losses")
    for step,models in train(arms,steps=a.steps,widths=[a.width],activation=a.activation,
                             batch=64,keep=(a.steps//2,)):
        for name in a.arms:
            ds=[options(f,f.arm) for f in models if f.arm.name==name]
            print(step,name,np.mean(ds,0).round(5),flush=True)


if __name__=="__main__":
    development()
