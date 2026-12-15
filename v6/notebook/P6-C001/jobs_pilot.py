"""Exploratory diagnostics for repeated use on new projects."""
import numpy as np
from jobs import Arm, frame, record, truth, profiles, first_order, pair, rand, train

def rms(x):
    return np.mean(x*x)**.5

def parity():
    from itertools import permutations,product
    a=np.array([1,1,0,0])
    b=np.array([1,0,1,0])
    c=np.array([1,0,0,1])
    return np.array([[a[list(p)],b[list(p)],(c if sign else 1-c)[list(p)]]
                  for p,sign in product(permutations(range(4)),[False,True])],float)

def pilot(f,arm,n=2048):
    g=rand(arm.seed,70)
    o=arm.o
    u,v,z=[profiles(g,n) for i in range(3)]
    b=record(arm.test,o)
    p,q,t=[truth(x,o) for x in (u,v,z)]
    uv=f(u,v)
    y=(p*q*t).mean(-1)
    target=(p*q*arm.test).mean(-1)
    true_product=p*q
    measured=truth(uv,o)
    pivot=rms(pair(uv,b)-target)
    second=rms(uv[:,0]-pair(u,v))
    soft=rms(measured-true_product)
    triple=rms(pair(uv,z)-y)
    actual=rms(f(uv,z)[:,0]-y)
    four=rms(pair(uv,f(z,b))-pair(f(u,z),f(v,b)))
    a=g.integers(0,2,(n,4))
    b=g.integers(0,2,(n,4))
    test=np.eye(4)[g.integers(4,size=n)]
    combo=f(record(a,o),record(b,o))
    answer=(a*b*test).sum(1)
    learned=f(combo,record(test,o))[:,0]
    logical=((learned>.125)==answer).mean()
    bit=((truth(combo,o)>.5)==(a*b)).mean()
    u,v,z=np.moveaxis(parity(),1,0)
    h=f(record(u,o),record(v,o))
    prereq=record(z,o)
    choice=(u*v*z).sum(1)>.5
    called=((f(h,prereq)[:,0]>.125)==choice).mean()
    probed=((pair(h,prereq)>.125)==choice).mean()
    return np.array([second,pivot,four,soft,triple,actual,logical,bit,called,probed])

if __name__=="__main__":
    import argparse
    par=argparse.ArgumentParser()
    par.add_argument("--n",type=int,default=2)
    par.add_argument("--steps",type=int,default=2048)
    par.add_argument("--layers",type=int,nargs="+",default=[32])
    par.add_argument("--activation",default="relu")
    par.add_argument("--factor3",type=float,default=3.)
    par.add_argument("--factor4",type=float,default=15.)
    par.add_argument("--peak",type=float,default=.004)
    par.add_argument("--batch",type=int,default=64)
    par.add_argument("--arms",nargs="+",default=["paid","three","four","four_tied","varied"])
    args=par.parse_args()
    arms=[Arm(s,kind.split("_")[0],kind.endswith("_tied")) for kind in args.arms
          for s in range(401,401+args.n)]
    print("name | pair pivot check4 conditional triple actual3 logical internal parity_call parity_probe",flush=True)
    print("omit",np.mean([pilot(first_order,a) for a in arms],0).round(5),flush=True)
    for step,fits in train(arms,steps=args.steps,widths=args.layers,activation=args.activation,
                           batch=args.batch,factor3=args.factor3,factor4=args.factor4,
                           peak=args.peak,keep=(args.steps//2,)):
        for name in args.arms:
            out=[pilot(f,f.arm) for f in fits if f.arm.name==name]
            print(step,name,np.round(np.mean(out,0),5),flush=True)
