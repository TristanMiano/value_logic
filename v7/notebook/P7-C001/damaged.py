"""What context must an archive of judgments retain?"""
import sys
from pathlib import Path
import numpy as np
from scipy.stats import binom
from link7 import draw,fit,choose,summary,save,N,LAWS,permute


def estimate(n,k,y,select,rate):
    index=k+np.arange(len(k))[:,None]*(n+1)
    a=np.bincount(index[select],minlength=len(k)*(n+1)).reshape(-1,n+1)
    b=np.bincount(index[select],weights=y[select],minlength=a.size).reshape(a.shape)
    mu=.75*n
    h=(b+mu)/(1+a)
    r=np.asarray(rate).reshape(-1,1)
    return np.where(r>=.05,(mu+(h-mu)/r.clip(.05)).clip(0,n),mu)


def adjust(n,k,l,level):
    d=k.shape[1]
    a=round(d*level)
    actual=(a+int(a<d))/d
    bit=np.random.default_rng([18924,d]).integers(16,size=k.shape)
    j=permute(np.arange(d)[None,:].repeat(N,axis=0),level,703+d)
    y=np.take_along_axis(l,j,axis=1)
    z=np.take_along_axis(bit,j,axis=1)
    mask=np.ones_like(y,bool)
    good=k+y>=n
    beta=binom.cdf(n-1,2*n,.75)
    rate=(1-(~good).mean(1)/beta).clip(0,1)
    yield "clean",fit(n,k,l),1.
    yield "as_is",fit(n,k,y),actual
    yield "known",estimate(n,k,y,mask,actual),actual
    yield "exclude",estimate(n,k,y,good,1),actual
    yield "impossible",estimate(n,k,y,mask,rate),rate
    for b in (1,4):
        # Use the same bits for all worlds and the low bit of the four for b=1.
        same=(bit%(2**b))==(z%(2**b))
        r=(1-(~same).mean(1)/(1-2.**(-b))).clip(0,1)
        enriched=r/(r+(1-r)*2.**(-b))
        yield "keep"+str(b),estimate(n,k,y,same,1.),r
        yield "fix"+str(b),estimate(n,k,y,same,enriched),r


def run(out):
    rows=[]
    for n in (2,8):
        for law in LAWS:
            k,l=draw(n,law,17)
            for t in (256,4096,16384):
                for level in (.25,0):
                    vals={}
                    for rule,g,rate in adjust(n,k[:,:t],l[:,:t],level):
                        data=choose(n,law,g)
                        vals[rule]=data
                        for i,z in enumerate(data):
                            d=summary(z,n=n,law=law,t=t,linked=level,adjust=rule)
                            d["rate"]=np.mean(rate)
                            d["rate_sd"]=np.std(rate)
                            comp=z["profit"]-vals.get("as_is",data)[i]["profit"]
                            if rule=="clean":
                                d.update(difference="",difference_se="")
                            else:
                                d.update(difference=comp.mean(),difference_se=comp.std(ddof=1)/np.sqrt(N))
                            rows.append(d)
    save(out/"adjusted.csv",[{k:float(f"{v:.9g}") if isinstance(v,(float,np.floating)) else v
           for k,v in row.items()} for row in rows])


if __name__=="__main__":
    run(Path(sys.argv[1]))
