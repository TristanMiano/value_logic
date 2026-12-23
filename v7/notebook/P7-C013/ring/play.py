"""Which prizes keep the same teacher? P7-C013, Codex (GPT-6).
Reuses no opponents from the first panel. All scores reflect actual moves.
"""
from pathlib import Path
import sys
import numpy as np
from channel import games, reader
from first import dump, error_band

T=games()[:16]
F=8
OTHER=[j for j in range(16) if j!=F]
assert np.array_equal(T[F].T@T[F],11*np.eye(11)-1)

def relabel(k):
    """Every multiplication gives a permutation of paired rules."""
    sh=np.arange(11)*k%11
    new=T[:,sh][:,:,sh]
    same=(new[:,None]==T[None]).all(axis=(2,3))
    opp=(new[:,None]==-T[None]).all(axis=(2,3))
    assert (np.sum(same|opp,axis=0)==1).all() and (np.sum(same|opp,axis=1)==1).all()
    return (same|opp).argmax(axis=1)

perms=np.stack([relabel(k) for k in range(1,11)])
assert (perms[:,F]==F).all()
def canonical(i,j):
    return min(zip(perms[:,i],perms[:,j]))

pairs=sorted({canonical(i,j) for i in OTHER for j in OTHER})
groups={i:[j for a,j in pairs if a==i] for i in sorted(set(a for a,j in pairs))}
assert len(pairs)==45 and len(groups)==3
goals=sorted({j for i,j in pairs})
assert goals==OTHER
readers=[reader(t) for t in T]

def act(x,goals,earn):
    """x is the row frequency estimate. earn is conditional on full counts."""
    b=len(x)
    v=np.round(x@T[goals].transpose(2,0,1).reshape(11,-1),9).reshape(b,len(goals),11)
    best=v==v.max(axis=2,keepdims=True)
    return np.mean((earn*best).sum(axis=2)/best.sum(axis=2),axis=0)

def block(seed,b=4096):
    rng=np.random.default_rng(seed)
    p=rng.dirichlet(np.ones(11),size=b)
    z=rng.multinomial(128,p)
    x=z/128.
    noise=rng.normal(0,.15,x.shape)
    pay=(z@T[goals].transpose(2,0,1).reshape(11,-1)).reshape(b,len(goals),11)/139
    scores={}
    for i in [F,*groups]:
        subset=goals if i==F else groups[i]
        pick=[goals.index(j) for j in subset]
        actual=pay if i==F else pay[:,pick]
        vals=x@T[i].T
        for c,y in enumerate([vals+noise,np.rint(vals*2)/2]):
            scores[c,i]=dict(zip(subset,act(y@readers[i],subset,actual)))
    return np.array([[[scores[c,i][j]-scores[c,F][j],scores[c,i][j],scores[c,F][j]]
                      for i,j in pairs] for c in range(2)])

def gap(m,k):
    i,j=OTHER,OTHER
    v=m[np.ix_(i,j)]
    jr=np.argsort(-v,axis=1,kind='stable')[:,:k]
    best=np.take_along_axis(v,jr,axis=1).mean(axis=1)
    a=best.argmax()
    return -best[a],i[a],' '.join(str(j[v]) for v in jr[a])

def results(x,path):
    assert x.shape==(384,2,len(pairs),3)
    rows=[]
    budgets=[]
    for c,label in enumerate(["normal","round"]):
        est=np.zeros((3,16,16))
        for h,(t,g) in enumerate(pairs):
            delta,cand,flat=x[:,c,h].mean(axis=0)
            lower,upper=error_band(x[:,c,h,0],.05/(2*len(pairs)))
            rows.append([label,t,g,cand,flat,delta,lower,upper])
            for perm in perms:
                est[:,perm[t],perm[g]]=delta,lower,upper
        assert (est[1][np.ix_(OTHER,OTHER)]<est[2][np.ix_(OTHER,OTHER)]).all()
        print(label,'roles with certified better specialist',np.sum(est[1].max(axis=0)>0))
        print(label,'own better',np.flatnonzero(np.diag(est[1])>0))
        for k in range(1,16):
            val,rival,roles=gap(est[0],k)
            lo=gap(est[2],k)[0]
            hi=gap(est[1],k)[0]
            budgets.append([label,k,val,lo,hi,rival,roles])
    dump(path/'cells.csv',['error','teacher','player','teacher_pay','flat_pay','teacher_less_flat','low','high'],rows)
    dump(path/'retention.csv',['error','size','worst_advantage_flat','low','high','rival','roles'],budgets)
    print((path/'retention.csv').read_text())

if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(parents=True,exist_ok=True)
    x=np.stack([block(s) for s in range(13023000,13023384)])
    results(x,out)
