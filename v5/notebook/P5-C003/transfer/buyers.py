"""Private working tables stay beside the two input archives, outside Git."""
from run import submit,write,location,perf_counter,Path,argparse
import numpy as np
from baskets import market,payment,PROBLEMS,SOURCES,GROUPS,POOL
from compare import Comparison,CTL,CRITERIA,DIRECT,SIZE,HAZ
from models import fitnet,fresh


def study(folder,k,b):
    name,source=k.split("-")
    g,h=[market(name,r) for r in HAZ]
    prizes,judges,exam=payment(folder.parent,SOURCES.index(source),b,g)
    compare=Comparison(g,h,b,judges,exam)
    k=500+b
    init=fresh([g.raw.shape[1],64],k)[0].astype(float)
    untrained=np.maximum(g.raw@init[:-1]+init[-1],0)
    controls=[np.empty((g.n,0)),g.raw,untrained]
    score=np.empty((len(SIZE),len(controls)+POOL,len(CRITERIA)))
    result=np.empty((len(SIZE),len(controls)+POOL,len(HAZ),2))
    direct=np.array([compare.rivals(n) for n in SIZE])
    def apply(j,f):
        for i,n in enumerate(SIZE):
            out=[compare.transfer(x,n) for x in f]
            score[i,j]=np.mean([a for a,b in out],axis=0)
            result[i,j]=np.mean([b for a,b in out],axis=0)
    for i,z in enumerate(controls):
        apply(i,[z])
    y=g.scatter(g.solve(prizes)[0])
    targets=np.repeat(y,2,axis=2)
    index=len(controls)
    for ix,F,_,_,_ in fitnet(g.raw,targets,g.legal,compare.train,k,chunk=16):
        for m in range(0,len(F),2):
            apply(index,F[m:m+2])
            index+=1
    assert index==len(controls)+POOL
    assert direct.shape==(len(SIZE),len(DIRECT),len(HAZ),2)
    assert np.min(direct[:,None,-2]-result)>-1e-10
    assert np.min(direct[:,[-2]]-direct)>-1e-10
    assert all(np.isfinite(a).all() for a in (result,direct,score))
    return dict(cash=result,direct=direct,forecast=score)


def compute(folder,k,b):
    start=perf_counter()
    write(location(folder,k,b),study(folder,k,b))
    return round(perf_counter()-start,2)


def settings():
    return [name+"-"+s for name in PROBLEMS for s in SOURCES]


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("data",type=Path)
    p.add_argument("--workers",type=int,default=1)
    args=p.parse_args()
    jobs=[(k,b) for b in range(GROUPS) for k in settings()]
    submit(compute,args.data/"buyers",args.workers,jobs,location)
