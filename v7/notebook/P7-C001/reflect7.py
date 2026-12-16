"""Elicit self-preservation from binary choices under varying future prices."""
import sys
from pathlib import Path
import numpy as np
from valuation import save,WIDTHS
from premium import workfile
from wager7 import policies

TRAIN=(0.,.5,1.)
TEST=(.10,.25,.40,.60,.75,.90)
N=1024


def uniform(a,b,n=N):
    grid=a+(b-a)*(np.arange(n)+.5)/n
    return grid,np.full(n,1/n)


def bids(x,y,dist):
    c,w=dist
    own=x[:,None]>c
    other=y[:,None]>c
    act=own*1.-other
    gain=act*(x[:,None]-c)
    cost=-act*(y[:,None]-c)
    assert gain.min()>=0 and cost.min()>=0
    return gain@w,cost@w,abs(act)@w


def task(data,law):
    a=policies(data["linked"][-1])
    b=policies(data["independent"][-1])
    assert abs(a).max()<1. and abs(b).max()<1.
    v=[]
    for p in TRAIN+TEST:
        x=(1-p)*a[:,0]+p*a[:,1]
        y=(1-p)*b[:,0]+p*b[:,1]
        old,new,act=bids(x,y,law)
        v.append(np.stack((old,new,act,x,y),1))
    return np.stack(v,1)


def predict(samples):
    # Lagrange polynomials for inputs 0,.5,1
    t=np.array(TEST)
    basis=np.array([2*(t-.5)*(t-1),4*t*(1-t),2*t*(t-.5)])
    line=np.array([1-t,np.zeros_like(t),t])
    return samples@basis,samples@line


def report(work,out):
    rows=[]
    diagnostics=[]
    x,w=uniform(-1,1)
    laws=dict(uniform=(x,w),point=(np.array([.20]),np.ones(1)),
              rising=(x,w*(x+1)),positive=uniform(0,.60))
    for width in WIDTHS:
        data=workfile(work,width,"zero")
        for name,law in laws.items():
            v=task(data,law)
            old,new,act,a,b=v.transpose(2,0,1)
            if name=="uniform":
                np.testing.assert_allclose(.25*(a-b)**2,old,atol=.001,rtol=0)
                np.testing.assert_allclose(.25*(a-b)**2,new,atol=.001,rtol=0)
                np.testing.assert_allclose(.5*abs(a-b),act,atol=.001,rtol=0)
            for i,p in enumerate(TRAIN+TEST):
                x,y=old[:,i],new[:,i]
                rows.append(dict(width=width,law=name,p=p,old=x.mean(),new=y.mean(),
                    abs_gap=abs(x-y).mean(),old02=(x>.02).mean(),new02=(y>.02).mean(),
                    both02=((x>.02)&(y>.02)).mean(),disagree=act[:,i].mean(),
                    direction=(a[:,i]-b[:,i]).mean(),old_error=(x-.25*(a[:,i]-b[:,i])**2).mean()))
            for k,q in enumerate((old,new)):
                calib=q[:,:3]
                target=q[:,3:]
                for count in (32,256,2048,16384):
                    # Binomial counts are exact for independent uniform fee offers.
                    g=np.random.default_rng([400016,width,k,count])
                    heard=g.binomial(count,calib,size=(128,)+calib.shape)/count
                    average=heard.mean(1,keepdims=True)
                    for method,z in (("personal",heard),("mean",average)):
                        for typ,pred in zip(("quadratic","line"),predict(z)):
                            actual=target[None]
                            change=(pred>.02)!=(actual>.02)
                            loss=change*abs(actual-.02)
                            error=pred-actual
                            diagnostics.append(dict(width=width,law=name,who=k,n=count,
                                method=method,formula=typ,average_mae=abs(error.mean(1)).mean(),
                                personal_mae=abs(error).mean(),purchase_error=change.mean(),
                                regret=loss.mean(),p90=np.quantile(loss.mean((1,2)),.90)))
    save(out/"retention.csv",rows)
    save(out/"retention_prediction.csv",diagnostics)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
