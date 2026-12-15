"""Find and verify an exact collision in a frozen learned price list."""
import itertools
from fractions import Fraction as Q
import numpy as np
from gate_cases import reader
from gate import Business, Job, train


def training(seed=87003):
    jobs=[Job(seed,k,t) for k in ("count","streak","tied")
          for t in ([False] if k=="tied" else [False,True])]
    _,fits=next(train(jobs,batch=96,steps=4096,activation="relu"))
    return fits


def readout(f,x):
    u,v,w,b=f.params[0]
    a,c,r,d=f.params[2]
    m=(x@u+v>0)
    enc=(u*m)@w
    q=f.earlier(x)
    t=(q@a+c>0)
    return enc@(a*t)@r/4


def substitute(f,want,x):
    for _ in range(10):
        err=want-f.quotes(f.earlier(x))
        if np.linalg.norm(err)<1.e-10 and np.linalg.norm(x)<.94:
            return x
        try:
            x=x+np.linalg.solve(readout(f,x).T,err)
        except np.linalg.LinAlgError:
            break
    return None


def options(f):
    raw,_=reader(f)
    o=f.job.orient
    basis=.875*np.eye(4)
    trials=np.vstack([basis,-basis])
    for i,j in itertools.combinations_with_replacement(range(4),2):
        x,y=basis[i],basis[j]
        h=f.combine(f.earlier(x),f.earlier(y))
        v=f.quotes(h)
        s=substitute(f,v,raw(h[None,:])[0])
        if s is None:
            continue
        old=f.quotes(f.combine(h,f.earlier(trials)))[:,0]
        new=f.quotes(f.combine(f.earlier(s),f.earlier(trials)))[:,0]
        truth=((x@o)*(y@o)*(trials@o)).mean(1)
        for k in range(len(old)):
            if (abs(truth[k])>.005 and old[k]*truth[k]<0. and new[k]*truth[k]>0.
                and min(abs(old[k]),abs(new[k]))>.005):
                yield abs(old[k]-new[k]),i,j,k,s,old[k],new[k],truth[k]


def save(f,path):
    np.savez_compressed(path,seed=f.job.seed,
                        **{f"w{i}{j}":a.astype("float32") for i,t in enumerate(f.params)
                           for j,a in enumerate(t)})


def load(path):
    with np.load(path,allow_pickle=False) as z:
        return Business(Job(int(z["seed"]),"count"),
                        [[z[f"w{i}{j}"].astype(float) for j in range(4)] for i in range(3)],"relu")


def rational(f,i,j,k,approx):
    # Float32 parameters as exact dyadic rationals. SymPy solves a 4x4
    # system. Re-evaluate with all signs and coefficients in fractions.
    import sympy as sp
    def exact(a):
        return np.vectorize(Q,otypes=[object])(a)
    pp=[[exact(p) for p in t] for t in f.params]
    def feed(x,layer):
        a,b,c,d=pp[layer]
        return np.maximum(x@a+b,Q(0))@c+d
    def h(x):
        return feed(x,0)
    def join(x,y):
        return (feed(np.r_[x,y],1)+feed(np.r_[y,x],1))/2
    def prices(z):
        return feed(z,2)/4
    e=exact(.875*np.eye(4))
    x,y=e[i],e[j]
    z=np.vstack([e,-e])[k]
    pair=join(h(x),h(y))
    goal=prices(pair)
    a,b,c,d=pp[0]
    u,v,w,r=pp[2]
    # Choose the proposed affine cell numerically. No correctness
    # depends on these signs: check the proposed input globally below.
    origin=exact(approx)
    mask=(origin@a+b)>0
    after=(h(origin)@u+v)>0
    jac=(a*mask)@c@(u*after)@w/4
    increment=sp.Matrix(jac.T).inv()*sp.Matrix(goal-prices(h(origin)))
    s=origin+np.array([Q(int(t.p),int(t.q)) for t in increment],object)
    assert s@s<1
    assert (prices(h(s))==goal).all()
    before=prices(join(pair,h(z)))[0]
    after=prices(join(h(s),h(z)))[0]
    assert before*after<0 and pair.tolist()!=h(s).tolist()
    print("sensors",i,j,k,"cash",float(before),float(after))
    print("common quotes",goal.astype(float))
    print("substitute",s.astype(float),"squared length",float(s@s))
    print("exact coordinates",*[str(v) for v in s])
    return before,after


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("weights")
    p.add_argument("--generate",action="store_true")
    opt=p.parse_args()
    if opt.generate:
        save(training()[0],opt.weights)
    f=load(opt.weights)
    gap,i,j,k,s,old,new,physical=max(options(f),key=lambda t:t[0])
    print("wrong choice on the original, target value",physical,"in",f.job)
    rational(f,i,j,k,s)
