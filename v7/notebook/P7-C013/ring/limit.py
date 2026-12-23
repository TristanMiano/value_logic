"""Upper and lower pay bounds on what reports of either judgment can do.
Codex (GPT-6) · P7-C013. See ceil_plan.md. Output runs with one OpenBLAS thread.
"""
from pathlib import Path
import sys
import numpy as np
from cells import W,F,reader,aligned,pool,counts
from first import dump

def code(x,t,cut):
    raw=x@t.T
    if cut is None:
        return np.rint(raw/64).astype(np.int64)
    a,b=cut
    return np.sign(raw).astype(np.int64)*((abs(raw)*100>128*a).astype(np.int64)+(abs(raw)*100>128*b))

def linear_pay(y,t,w):
    v=np.round((y/2)@reader(t)@W.T,9)
    top=v==v.max(axis=1,keepdims=True)
    return np.mean((top*w).sum(axis=1)/top.sum(axis=1))/139

def cell_pass(x):
    w=x@W.T
    out={"hire":w.max(axis=1).mean()/139}
    for name,t,cut in (("W",W,None),("F",F,None),("Wr",W,(15,35)),("Fr",F,(10,33))):
        y=code(x,t,cut)
        key,earn=aligned(y,w,2)
        out[name+" attain"]=linear_pay(y,t,w)
        out[name+" ceiling"]=pool(key,earn)[2].max(axis=1).sum()/(139*len(y))
    return out

def slow_check():
    # Independent direct construction using tuples. Include cases where every
    # rounded value is identical, and rotations of every synthetic example.
    rng=np.random.default_rng(13024003)
    x=counts(rng,120)
    x=np.vstack([np.roll(x,i,axis=1) for i in (0,5,10)])
    u=cell_pass(x)
    for name,t,cut in (("W",W,None),("F",F,None),("Wr",W,(15,35)),("Fr",F,(10,33))):
        bins={}
        for row,score in zip(code(x,t,cut),x@W.T):
            if np.ptp(row)==0: continue
            h,i=min((tuple(np.roll(row,-j)),j) for j in range(11))
            bins[h]=bins.get(h,0)+np.roll(score,-i)
        assert abs(sum(max(v) for v in bins.values())/139/len(x)-u[name+" ceiling"])<1e-11
        assert u[name+" ceiling"]>=u[name+" attain"]-1e-12
        assert u["hire"]>=u[name+" ceiling"]-1e-12

def score(dest):
    slow_check()
    rng=np.random.default_rng(13024002)
    nb,n=16,2**18
    reports=[cell_pass(counts(rng,n)) for _ in range(nb)]
    err=(128/139)*np.sqrt(2*np.log(9/.05)/(n*nb))
    means={k:np.mean([r[k] for r in reports]) for k in reports[0]}
    bounds={k:v+err*(1 if "ceiling" in k else -1) for k,v in means.items()}
    dest.mkdir(parents=True,exist_ok=True)
    dump(dest/"info.csv",["channel","estimate","bound","direction"],
         [[k,v,bounds[k],"upper" if "ceiling" in k else "lower"] for k,v in means.items()])
    pairs=(("F attain","W ceiling",.004),("Wr attain","F ceiling",.003),
           ("Fr attain","Wr ceiling",.001),("hire","Fr ceiling",.003))
    dump(dest/"gaps.csv",["lower","upper","gap_bound","threshold","pass"],
         [[a,b,bounds[a]-bounds[b],m,int(bounds[a]-bounds[b]>m)] for a,b,m in pairs])
    print((dest/"info.csv").read_text(),(dest/"gaps.csv").read_text())

if __name__=='__main__':
    score(Path(sys.argv[1]))
