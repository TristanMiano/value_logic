"""Held pricing test on the M4 archive. Frozen design eeb08147. P5-C002."""
import os
for key in ["OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"]:
    os.environ[key] = "1"

import argparse
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import t

from record_reader import read, solve, conceal


N = 6
BIT = 2**np.arange(N)
SIGN = ((np.arange(2**N)[:,None]&BIT)>0).astype(float)
KEYS = ("adviser","outcome")
AGR = np.array([(SIGN[:,i]==SIGN[:,j]) for i in range(N) for j in range(i+1,N)],float)


def markets():
    yield "agree",AGR,np.full(len(AGR),1/len(AGR))
    yield "anchor",np.vstack([AGR,SIGN[:,0]]),np.r_[np.full(len(AGR),5/(6*len(AGR))),1/6]
    yield "direct",SIGN.T,np.full(N,1/N)


def prep(vals,h):
    last,scale = vals["last"],vals["scale"]
    signal = vals["pred"][:,h]-last[:,None]
    up = (signal>0).astype(float)
    code = (up[:,:N]@BIT).astype(int)
    old = np.clip(signal[:,:N]/scale[:,None],-10,10)
    mom = np.clip(vals["momentum"]/scale[:,None],-10,10)
    targets = np.column_stack((up[:,N:].mean(1),vals["truth"][:,h]>last))
    return code,targets,old,mom


def fit_rates(code,response,tr):
    count = np.bincount(code[tr],minlength=2**N)
    pooled = response[tr].mean()
    q = (count+.5)/(len(tr)+len(count)*.5)
    tot = np.bincount(code[tr],weights=response[tr],minlength=2**N)
    v = (tot+.5*pooled)/(count+.5)
    assert abs(q@v-pooled)<1e-10
    return q,v


def classes(s):
    return np.unique(s,axis=1,return_inverse=True)[1].reshape(-1)


def bid(q,v,g):
    return (np.bincount(g,weights=q*v)/np.bincount(g,weights=q))[g]


def logistic(X,y,tr):
    inputs = np.column_stack([np.ones(len(y)),X])
    x = inputs[tr]
    def evaluate(b):
        s = x@b
        return ((np.logaddexp(0,s)-s*y[tr]).sum()+.5*b[1:]@b[1:],
                x.T@(expit(s)-y[tr])+np.r_[0.,b[1:]])
    res = minimize(evaluate,np.zeros(inputs.shape[1]),jac=True,method="BFGS",
                   options={"gtol":1e-6})
    assert res.success or np.linalg.norm(res.jac)<1e-3,(res.message,res.jac)
    return expit(inputs@res.x)


def stats(c):
    c = np.asarray(c)
    n = len(c)
    se = np.std(c,ddof=1)/np.sqrt(n)
    margin = t.ppf(1-.05/8,n-1)*se
    return np.array([c.mean(),c.mean()-margin,c.mean()+margin])


def earn(y,x):
    return x*y-x*x/2


def transfer(q,s,p,v,d):
    lo,hi,reading,prices,lam,C = solve(q,p,s,v,d,common=True,return_channel=True)
    assert hi-lo<3e-6 and abs(reading-hi)<3e-6,(lo,hi,reading)
    C = C[C.sum(1)>0]
    post = C/C.sum(1,keepdims=True)
    f = post@s.T
    conditional = post@v
    universal = read(f,q,p,s,v,prices,lam)
    kernel = C/q
    np.testing.assert_allclose(kernel.sum(0),1.,atol=1e-9)
    w = p.sum(1)
    old_loss = .5*(kernel*((f*f)@w[:,None]-2*(f*w)@s+(w@(s*s))[None,:])).sum(0)
    assert -1e-9<=(old_loss@q)<=d/2+1e-7
    assert abs(lo-(q@(v*v)-(C.sum(1)@(conditional**2))))<1e-8
    def moments(z):
        return z@kernel,(z*z)@kernel
    return lo,hi,reading,old_loss,moments(conditional),moments(universal)


def benchmark(vals,h,k):
    code,targets,raw,mom = prep(vals,h)
    y = targets[:,k]
    tr,te=vals["tr"],vals["test"]
    q,v=fit_rates(code,y,tr)
    y0 = y[te]
    mu = q@v
    base = earn(y0,mu)
    def lift(z):
        return earn(y0,z[te])-base
    scores = {"vote":lift(SIGN[code].mean(1)), "lr_bits":lift(logistic(SIGN[code],y,tr)),
              "lr_changes":lift(logistic(raw,y,tr)), "lr_momentum":lift(logistic(mom,y,tr))}
    print("h",1+5*h,KEYS[k],"calibration, test",mu,y0.mean(),"baseline",base.mean())
    print("raw vote, logistic directions, changes, momentum", [round(x.mean(),7) for x in scores.values()])
    var = q@((v-mu)**2)
    for market,s,w in markets():
        g = classes(s)
        p = w[:,None]*q
        ideal = bid(q,v,g)
        perfect = lift(ideal[code])
        scores[market] = perfect
        blind = .5*(w@((s*s)@q-(s@q)**2))
        d = 2*.1*blind
        threshold = conceal(q,p,s,v)/2
        lo,hi,reading,loss,conditional,universal = transfer(q,s,p,v,d)
        def pooled(pair):
            m,m2 = (z[code[te]] for z in pair)
            return y0*m-.5*m2-base
        scores[market+"_pooled"] = pool=pooled(conditional)
        scores[market+"_reader"] = reader=pooled(universal)
        print(market,"training ideal, eval ideal, training adverse, eval adverse, reader,",
              "old allowance,eval old loss,hide cost,gap",*[round(x,9) for x in
                 (.5*q@((ideal-mu)**2),perfect.mean(),.5*(var-lo),pool.mean(),
                  reader.mean(),d/2,loss[code[te]].mean(),threshold,hi-lo)],flush=True)
    np.testing.assert_allclose(scores["anchor"],scores["direct"])
    return scores


def run(vals):
    out = {}
    for k in range(2):
        a,b = (benchmark(vals,i,k) for i in (0,1))
        for name in a:
            out[KEYS[k]+"_"+name]=(a[name]+b[name])/2
    for key,value in out.items():
        print(key,round(value.mean(),8))
    panel = out["adviser_anchor"]-out["adviser_agree"]
    truth = out["outcome_anchor"]-out["outcome_agree"]
    for x in [panel,truth,panel-truth,out["outcome_anchor_pooled"]]:
        print("planned",np.round(stats(x),8))
    return out


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("npz")
    p.add_argument("--out")
    args = p.parse_args()
    out=run(dict(np.load(args.npz,allow_pickle=False)))
    if args.out:
        np.savez_compressed(args.out,**out)
