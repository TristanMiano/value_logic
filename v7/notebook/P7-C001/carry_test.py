"""Decompose the first 32 jobs and study recovery on matching continuations."""
import sys
from pathlib import Path
import numpy as np
from transfer7 import OFF,save
from carry7 import file


def combine(work):
    blocks=[[],[],[]]
    for off in OFF:
        with np.load(file(work,off)) as r:
            for block,name in zip(blocks,"abc"):block.append(r[name])
    return [np.concatenate(k,1) for k in blocks]


def avg(x):return x.mean()
def se(x):
    y=x.mean(0)
    return y.std(ddof=1)/np.sqrt(len(y))


def report(work,out):
    a,b,c=combine(work)
    end=a[:,:,480]
    rows=[]
    for j in (32,40,64,128,256,512,1024,2048,4096):
        y=a[:,:,j-32]
        x=y[0::2]!=y[1::2]
        z=end[0::2]!=end[1::2]
        rows.append(dict(t=j,rate=avg(y),d=avg(x),se=se(x),
           lost=avg(~x&z),gained=avg(x&~z),later=avg(y!=a[:,:,-1]),
           changes=avg(np.any(a[:,:,j-32:]!=y[:,:,None],2))))
    save(out/"common.csv",rows)
    rows=[]
    for j in (32,33,40,64,128,256,512):
        u=a[0::2,:,j-32]
        v=a[1::2,:,j-32]
        p=b[0::2,:,j-32]
        q=b[1::2,:,j-32]
        diff=(u!=v)
        same_w=np.stack([u!=p,v!=q]).mean(0)
        same_o=np.stack([u!=q,v!=p]).mean(0)
        rows.append(dict(t=j,base=avg(diff),swap=avg(p!=q),
            same_w=avg(same_w),se_w=se(same_w),same_o=avg(same_o),se_o=se(same_o),
            perturb=avg((1.*p+q-u-v)/2),interaction=avg((u!=p)!=(q!=v))))
    save(out/"swap.csv",rows)
    rows=[]
    for key,acts in (("none",a[:,:,480:]),("free",c[::2]),("paid",c[1::2])):
        for j in (0,1,4,16,32,128,512):
            y=acts[:,:,j]
            standard=a[:,:,480+j]
            delta=y*1.-standard
            rows.append(dict(mode=key,delay=j,rate=avg(y),se=se(y),
                diff=avg(delta),se_diff=se(delta),buy_to_skip=avg(end&~y),
                skip_to_buy=avg(~end&y),d=avg(y[::2]!=y[1::2])))
    save(out/"later.csv",rows)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
