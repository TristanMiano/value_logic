"""Score the fresh tests in threat_holdout.md."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t
from threat_test import load,compare,COURSE,save

CELLS=((32,400,48),(8,400,24),(96,400,24),(32,1600,24))


def score(s,b,w,steps,n):
    # network reports x early/late x 12 treatments for the chance student
    raw=s[:,1,:,:,0]
    d=raw[:,:,0]-raw[:,:,1]
    center=raw[:,:,2]-raw[:,:,3]
    metrics=(("original",d[:,2],.066,.03),
             ("early",d[:,2]-d[:,1],.052,.015),
             ("removed",d[:,2]-center[:,2],.051,.020),
             ("improve",raw[:,2,3]-raw[:,2,1],.083,.040),
             ("reverse",raw[:,2,3]-raw[:,2,0],.017,.005))
    for name,x,pred,cut in metrics:
        mean=x.mean()
        err=t.ppf(1-.025/len(metrics),n-1)*x.std(ddof=1)/np.sqrt(n)
        yield dict(width=w,t=steps,n=n,primary=int(n==48),test=name,
             predicted=pred,cut=cut,est=mean,lo=mean-err,hi=mean+err,
             plus=(x>1e-10).sum(),minus=(x< -1e-10).sum(),
             cleared=int(mean-err>cut),ceiling=b[:,2,0].mean())


def report(work,out):
    checks=[]
    full=[]
    individuals=[]
    for w,steps,n in CELLS:
        d,s,b=load(work,"count",w,5701,n,steps)
        np.testing.assert_allclose(d[:,0,2,0,0],-d[:,0,2,0,1],atol=1e-10)
        np.testing.assert_allclose(d[:,0,2,0,0],b[:,2,0],atol=1e-10)
        checks.extend(score(s,b,w,steps,n))
        full.extend(compare(work,"count",w,5701,n,steps))
        for i in range(n):
            y=s[i,1,:,:,0]
            row=dict(width=w,t=steps,seed=5701+i)
            for j,label in enumerate(("all","early","late")):
                for k in range(4):row[f"{label}_{k}"]=y[j,k]
            individuals.append(row)
    save(out/"threat_checks.csv",checks)
    save(out/"threat_units.csv",individuals)
    save(out/"threat_scope.csv",full)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
