"""Rare rank comparisons and finite archive propagation. Historical center
uses an additive surrogate for spreading. See fixation_rank for the corrected
centered-rank law. Codex (GPT-6)."""
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np
from scipy.stats import binom
from numba import njit
from contest import rare,pieces,global_score,versus,linear
from ranking import contest
from measure import table


def raw(b,r,q):
    return (24*(r-q)*b-6*(1-q)*abs(b)-(5*(1-q)+4*q*(1-r))*b*b-r*(1-q)*b**3)/128


def checks(work):
    for b in [F(k,16) for k in range(-16,17)]:
        d,p,z=pieces(b,F(0),0)
        assert d-F(1,2)==-(6*b+b*b)/32
        assert p-F(1,2)==(24*b-6*abs(b)-5*b*b-b**3)/128
        assert z-F(1,2)==-(6*abs(b)+5*b*b)/128
        for r,q in [(F(1,5),0),(F(2,5),F(3,10)),(F(4,5),F(1,5))]:
            assert rare(b,F(0),r,q)==raw(b,r,q)
            assert rare(b,F(0),r,q,F(4))==linear(b,F(0),r,q)
    rows=[]
    for r,q in [(F(1,5),0),(F(2,5),F(3,10)),(F(1,2),F(1,2))]:
        for eta in [F(0),F(1,100),F(1,4),F(1),F(4)]:
            b=F(1,1000000)
            left=rare(-b,F(0),r,q,eta)/(-b)
            right=rare(b,F(0),r,q,eta)/b
            slope=3*(r-q)/16-r*(1-q)*(eta/64+eta**2/192)
            if eta==0:
                assert abs(right-slope+3*(1-q)/64)<b
                assert abs(left-slope-3*(1-q)/64)<b
            elif eta<=1:
                assert max(abs(left-slope),abs(right-slope))<b*4/eta
            rows.append(dict(r=float(r),q=float(q),width=float(eta),
                minus=float(left),plus=float(right),mutant=float(rare(F(1,5),F(0),r,q,eta))))
    table(work,'contest',rows)


def probability(i,n,base):
    # One sample for each contestant from each rule, conditional on type.
    x=i/n
    h=0.
    b=r=.2
    pop=x*b
    if base=='center':
        edge=4.*linear(b,h,r,0.)
    elif base=='centered_rank':
        wi=.5*(r*b+(1.-r)*pop)
        wj=.5*(r*h+(1.-r)*pop)
        edge=.5*(wi-wj)+(.5+2*wi*wj)*(h*h-b*b)/4
    elif base=='linear':
        edge=linear(b,h,r,0.)
    else:
        left=global_score(b,r*b+(1.-r)*pop)
        right=global_score(h,(1.-r)*pop)
        edge=float(versus(left,right,1. if base=='shock' else 0.)-.5)
    return x+2*x*(1.-x)*edge


@njit
def direct(number,n,base,fair,noise,seed):
    np.random.seed(seed)
    x=np.zeros(n)
    x[:number]=.2
    yes=0
    for j in range(750000):
        k=contest(x,.2,0.,base,fair,noise,1.)
        yes+=k<number
    return yes/750000.


def trials(work):
    rows=[]
    out=[]
    n=256
    index=np.arange(n+1)
    for k,label in enumerate(['raw','center','linear','shock','centered_rank']):
        p=np.array([probability(i,n,label) for i in index])
        for i in [1,32,128,200]:
            yes=direct(i,n,.5 if label.startswith('center') else 0.,label=='linear',
                       label=='shock',9141569+k*10+i)
            score=(yes-p[i])/np.sqrt(p[i]*(1-p[i])/750000)
            assert abs(score)<5.
            rows.append(dict(type=label,seats=i,predicted=p[i],actual=yes,z=score))
        T=binom.pmf(index[None,:],n,p[:,None])
        assert np.allclose(T.sum(axis=1),1.)
        B=np.eye(n-1)-T[1:n,1:n]
        win,life=np.linalg.solve(B,np.column_stack([T[1:n,n],np.ones(n-1)]))[0]
        rng=np.random.default_rng([9630015,k])
        x=np.ones(8192,dtype=int)
        for epoch in range(10000):
            active=(x>0)&(x<n)
            if not active.any():
                break
            x[active]=rng.binomial(n,p[x[active]])
        out.append(dict(type=label,neutral=1./n,fix=win,duration=life,
            wins=int((x==n).sum()),experiments=len(x),unresolved=((x>0)&(x<n)).sum()))
    table(work,'count_checks',rows[:-4])
    table(work,'fixation',out[:-1])
    table(work,'count_rank',rows[-4:])
    table(work,'fixation_rank',out[-1:])


if __name__=='__main__':
    work=Path(sys.argv[1])
    checks(work)
    trials(work)
