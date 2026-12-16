"""Arbitrary rules without an interpersonal tradeoff. P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import numpy as np
from numba import njit
from measure import table
import sys


@njit
def issue(s):
    j=np.random.randint(2)
    x=2*np.random.random()-1
    z=s[j,int((x+1)*s.shape[1]*.5)]-.5
    return x*z,(2*j-1)*z


@njit
def compare(seed,P,Q,n):
    np.random.seed(seed)
    local,globalp=0,0
    for _ in range(n):
        u,v=issue(P)
        y,z=issue(Q)
        _,w=issue(P)
        _,b=issue(Q)
        if u+z>y+v:
            local+=1
        if u+w>y+b:
            globalp+=1
    return local/n,globalp/n


def score(P):
    dx=2./P.shape[1]
    x=np.linspace(-1.+.5*dx,1.-.5*dx,P.shape[1])
    v=np.array([-1.,1.])[:,None]
    return ((P-.5)*x).mean(),((P-.5)*v).mean()


def run(work):
    rng=np.random.default_rng(75198431)
    rows=[]
    for j in range(64):
        P,Q=(rng.random((2,2,17))<.5).astype(float)
        u,v=score(P)
        y,z=score(Q)
        n=250000
        p,q=compare(59512+j,P,Q,n)
        h=.5+(u-v-y+z)*.5
        k=.5+(u+v-y-z)*.5
        t=max(abs(p-h)/np.sqrt(h*(1.-h)/n),abs(q-k)/np.sqrt(k*(1.-k)/n))
        assert t<5.
        rows.append(dict(case=j,n=n,local=h,duel=p,independent=k,score=q,z=t))
    table(work,'arbitrary',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
