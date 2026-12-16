"""Learn a contract's price and interpretation from partially joined records."""
import sys
from pathlib import Path
from functools import lru_cache
import numpy as np
from dispatcher import save
from transport7 import hist,couple,number,neutral

N=128
LAWS=("lo","iid","neutral","hi")
SIZES=(4,16,64,256,1024,4096,16384)
QS=np.array([0.,.25,.75,1.])
FEE=np.array([0.,.005,.010,.04])
DAYS=16384


@lru_cache(None)
def truth(n,law):
    w=neutral(n)[0] if law=="neutral" else couple(n,law)
    v,p,a=number(w)
    b=np.array(w,float)/4**n
    pk=np.array(hist(n),float)/4**n
    pif=b/pk[:,None]
    g=pif@np.arange(n+1)
    np.testing.assert_allclose(b.sum(1),pk,atol=1e-12)
    np.testing.assert_allclose(b.sum(0),pk,atol=1e-12)
    return pk,pif,g,float(v),float(p),float(a)


def draw(n,law,stage,d=DAYS):
    pk,pif,_,_,_,_=truth(n,law)
    gen=np.random.default_rng([893,n,stage])
    k=gen.choice(n+1,size=(N,d),p=pk)
    u=gen.random((N,d))
    l=np.zeros_like(k)
    for i in range(n):
        l+=u>=pif.cumsum(1)[k,i]
    assert np.all(k+l>=n)
    return k,l


def permute(x,level,stage):
    if level==1:return x
    g=np.random.default_rng([1913,stage])
    j=int(round(x.shape[1]*level))
    # Crop to the checkpoint first. Then keep a random fraction and scramble the rest.
    idx=np.arange(x.shape[1])[None].repeat(N,axis=0)
    g.permuted(idx,axis=1,out=idx)
    sub=idx[:,j:]
    a=x.copy()
    r=np.arange(N)[:,None]
    a[r,sub]=g.permuted(a[r,sub],axis=1)
    return a


def fit(n,k,l):
    index=k+np.arange(len(k))[:,None]*(n+1)
    count=np.bincount(index.ravel(),minlength=len(k)*(n+1)).reshape(-1,n+1)
    total=np.bincount(index.ravel(),weights=l.ravel(),minlength=count.size).reshape(count.shape)
    return (total+.75*n)/(count+1)


def choose(n,law,g):
    # Public score marginal known, one pseudocount at its mean per conditional cell.
    pk,_,t,v,p,a=truth(n,law)
    weight=np.outer(pk,pk)/n
    delta=g[:,:,None]-g[:,None,:]
    dist=t[:,None]-t[None,:]
    w=(np.sign(np.subtract.outer(np.arange(n+1),np.arange(n+1)))*delta*weight).sum((1,2))
    values=(np.abs(delta)*weight).sum((1,2))
    achieved=(np.sign(delta)*(weight*dist)).sum((1,2))
    assert np.all(achieved<=p+1.e-12)
    cost=np.abs(g-t)@pk/n
    ret=[]
    for q in QS:
        h=np.stack([np.zeros(len(w)),(1-q)*abs(w)+q*w,
                    (1-q)*values+q*w,np.full(len(w),a)],1)-FEE
        y=np.stack([np.zeros(len(w)),(1-q)*np.sign(w)*v+q*v,
                    (1-q)*achieved+q*v,np.full(len(w),a)],1)-FEE
        opt=np.array([0.,(1-q)*abs(v)+q*v,(1-q)*p+q*v,a])-FEE
        for direct in (0,1):
            pick=h[:,:3+direct].argmax(1)
            oracle=opt[:3+direct].argmax()
            net=y[np.arange(len(pick)),pick]
            take=(pick==1)|(pick==2)
            keep=net*np.where(take,1.,0.)
            ret.append(dict(q=q,direct=direct,bid=w,mae=cost,
                   calibration=abs(w-v),match=(np.sign(w)==np.sign(v)),
                   profit=net,regret=opt[oracle]-net,optimal=opt[oracle],
                   correct=pick==oracle,buy=take,same=pick==1,pair=pick==2,own=pick==3,
                   paid=keep,profitable=take&(net>0),losing=take&(net<0),
                   ranking=y[:,1],counts=y[:,2],forecast=h[:,2],choice=pick))
    return ret


def summary(z,**meta):
    d=dict(**meta,q=z["q"],direct=z["direct"])
    for key,x in z.items():
        if key in ("choice","direct","q"):continue
        d[key]=np.mean(x)
        if key in ("profit","bid","counts"):
            d[key+"_se"]=np.std(x,ddof=1)/np.sqrt(len(x))
    d["p10"]=np.quantile(z["profit"],.10)
    return d


def run(out):
    rows=[]
    shifts=[]
    for n in (2,8):
        worlds={law:draw(n,law,1) for law in LAWS}
        for law,(k,l) in worlds.items():
            assert (k==worlds["iid"][0]).all()
            for level in (1,.25,0):
                last=None
                for t in SIZES:
                    g=fit(n,k[:,:t],permute(l[:,:t],level,t))
                    data=choose(n,law,g)
                    for i,z in enumerate(data):
                        new=summary(z,n=n,law=law,linked=level,t=t)
                        new["changed"]="" if last is None else np.mean(z["choice"]!=last[i]["choice"])
                        rows.append(new)
                    last=data
        for before,after in (("lo","hi"),("hi","lo"),("iid","neutral"),("neutral","iid")):
            old=worlds[before]
            fresh=draw(n,after,2,d=32768)
            for memory in (256,65536):
                prior=None
                for t in (0,16,64,128,256,1024,4096,8192,16384,32768):
                    k,l=[np.c_[x[:,:4096],y[:,:t]][:,-memory:] for x,y in zip(old,fresh)]
                    data=choose(n,after,fit(n,k,l))
                    if prior is None:
                        prior=choose(n,before,fit(n,k,l))
                    for i,z in enumerate(data):
                        if z["direct"]:continue
                        new=summary(z,n=n,before=before,after=after,memory=memory,t=t)
                        new["kept"]=(z["buy"]&prior[i]["buy"]).mean()
                        new["new"]=(z["buy"]&~prior[i]["buy"]).mean()
                        new["changed"]=(z["choice"]!=prior[i]["choice"]).mean()
                        shifts.append(new)
    save(out/"linked.csv",rows)
    save(out/"shifts.csv",shifts)


if __name__=="__main__":
    run(Path(sys.argv[1]))
