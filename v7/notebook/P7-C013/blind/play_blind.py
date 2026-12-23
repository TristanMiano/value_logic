"""P7-C013 · Codex (GPT-6). Frozen before new tests as documented in plan.md."""
from pathlib import Path
import sys
import numpy as np
from scipy.special import ndtri
from listen import T, SIG, VAR, READ, fit, generate
from first import error_band, exact, dump

def mapped(y,rules):
    ix=np.minimum(rules,31-rules)
    flip=(rules>=16)
    return (y@READ[ix])*np.where(flip,-1,1)[:,None,None]

def match(vectors,p,goals):
    """Each member makes its own best move on the opposing payoff."""
    vals=np.einsum('bnij,bnj->bni',goals,vectors).round(9)
    actual=np.einsum('bnij,bnj->bni',goals,p)
    pay=0
    for d in [-1,1]:
        best=(d*vals)==(d*vals).max(axis=-1,keepdims=True)
        pay=pay+d*((actual*best).sum(axis=2)/best.sum(axis=2)).mean(axis=1)/2
    return pay

def reference(rng,b):
    # Signed integers in units 1/275 give deviations ±.8/11 in steps of .16/11.
    # Each twin has the same exact judgment and coupled report error.
    labs=rng.integers(16,size=b)
    j=T[labs].astype(np.int64)
    z=rng.permuted(np.broadcast_to(np.arange(-20,21,4),(b,32,11)),axis=2)
    e=rng.normal(0,SIG,size=z.shape)
    a=(z+25)@j.transpose(0,2,1)/275+e
    d=(25-z)@(-j).transpose(0,2,1)/275+e
    assert np.array_equal(a,d)
    assert np.array_equal(fit(a)['inverse'],fit(d)['inverse'])
    # The known reference is the entire 11-entry table against hand zero.
    # Recover the whole signed rule even without knowing the opposite pair.
    noise=rng.normal(0,SIG,size=(b,11))
    cand=T[:,:,0].T
    v1=(j[:,:,0]+noise)@cand
    v2=(-j[:,:,0]+noise)@cand
    return (v1.argmax(axis=1)==labs)&(v2.argmax(axis=1)==31-labs)

def run(seed):
    r=np.random.default_rng(seed)
    b=64
    labels=r.integers(32,size=b)
    y=generate(r,labels,128)
    p=r.dirichlet(np.ones(11),size=(b,32))
    x=r.multinomial(128,p)/128
    report=x@T[labels].transpose(0,2,1)+r.normal(0,SIG,size=x.shape)
    goals=T[r.integers(32,size=(b,32))]
    scale=r.uniform(.3,2,(b,1,11))
    shift=r.normal(size=scale.shape)
    shape=r.uniform(.3,3,(b,1,11))
    def warp(m):
        return shift+scale*np.arcsinh(m*shape)
    seen=warp(y)
    new=warp(report)
    outcome={"known":match(mapped(report,labels),p,goals),
             "raw128":match(x,p,goals)}
    for n in (8,32,128):
        for ord_only in [False,True]:
            methods=fit(seen[:,:n],True) if ord_only else fit(y[:,:n])
            prefix=("rank" if ord_only else "metric")+str(n)
            if ord_only:
                h=(seen[:,None,:n,:]<new[:,:,None,:]).sum(axis=2)
                # Midpoint of consecutive plotting positions.
                estimate=ndtri((h+.5)/(n+1))*np.sqrt(VAR)
            else: estimate=report
            for k,cand in methods.items():
                target=np.minimum(labels,31-labels) if k=="pair" else labels
                outcome[prefix+k]=(cand==target).astype(float)
                if n==32:
                    outcome[prefix+k+"_pay"]=match(mapped(estimate,cand),p,goals)
    outcome['edge']=outcome['metric32inverse']-outcome['metric32direct']
    outcome['gap']=outcome['known']-outcome['metric32inverse_pay']
    outcome['vs_pair']=outcome['metric32inverse_pay']-outcome['metric32pair_pay']
    outcome['twins']=reference(r,b).astype(float)
    return outcome

def save(path):
    path.mkdir(parents=True,exist_ok=True)
    runs=[run(seed) for seed in range(13026000,13026064)]
    d={k:np.concatenate([r[k] for r in runs]) for k in runs[0]}
    test=[]
    for k,margin,binary in [('metric32inverse',.95,1),('rank32inverse',.90,1),('edge',.25,0),
                             ('metric128direct',.65,1),('gap',.020,0),('rank32inverse_pay',.20,0),
                             ('vs_pair',.20,0),('twins',.99,1)]:
        l,h=(exact if binary else error_band)(d[k],.05/8)
        passed=(l>-margin and h<margin) if k=='gap' else l>margin
        test.append([k,d[k].mean(),l,h,margin,int(passed)])
    dump(path/'recover.csv',['measure','estimate','low','high','margin','clears'],test)
    dump(path/'full.csv',['measure','mean','sd'],[[k,v.mean(),v.std(ddof=1)] for k,v in d.items()])
    print((path/'recover.csv').read_text())
if __name__=='__main__':
    save(Path(sys.argv[1]))
