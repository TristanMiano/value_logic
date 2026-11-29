"""Reprice the same signed filings for a new distribution over the registered cases."""
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction as Q

from bird_challenges import sample
from docket_certificates import replay


def coefficients(votes,known,gold,j,i):
    dis=votes[:,j]!=votes[:,i]
    known_win=known&(votes[:,j]==gold)
    return np.where(dis,np.where(known_win,-1,1),0)


def moved(c,prob,rho):
    """Worst weighted bound; move mass to an allowed highest coefficient."""
    top=max(c)
    total=sum(bp*coef for bp,coef in zip(prob,c))
    for v in sorted(set(c)):
        if v==top:
            break
        mass=sum(p for p,a in zip(prob,c) if a==v)
        move=min(rho,mass)
        total+=move*(top-v)
        rho-=move
    return total


def direct_lp(c,p,rho):
    n=len(c)
    eye=np.eye(n)
    absrows=np.block([[eye,-eye],[-eye,-eye]])
    s=linprog(np.r_[-np.asarray(c,dtype=float),np.zeros(n)],
        A_ub=np.vstack((absrows,np.r_[np.zeros(n),np.ones(n)])),
        b_ub=np.r_[p,-np.asarray(p),2.*rho],A_eq=np.r_[np.ones(n),np.zeros(n)][None,:],
        b_eq=[1.],bounds=(0.,None),method="highs")
    assert s.success
    return -s.fun


def radius(c,base):
    origin=sum(x*y for x,y in zip(c,base))
    if origin>0:
        return None
    if max(c)<=0:
        return Q(1)
    # To reach zero, the needed moves all transfer from -1 to +1.
    return -origin/2


def class_range(c,group):
    c=np.asarray(c)
    hi=Q(int(c[group].sum()),int(group.sum()))
    lo=Q(int(c[~group].sum()),int((~group).sum()))
    if hi<=0 and lo<=0:
        return Q(0),Q(1)
    if hi>0 and lo>0:
        return None
    cross=-lo/(hi-lo)
    return (cross,Q(1)) if hi<lo else (Q(0),cross)


def tests():
    rng=np.random.default_rng(72913)
    for n in (4,8,16):
        for _ in range(20):
            c=rng.integers(-1,2,n)
            p=rng.dirichlet(np.ones(n))
            rho=rng.random()
            assert abs(moved(c,p,rho)-direct_lp(c,p,rho))<1e-9
    print("60 transported certificates checked against an independent total-variation LP")


def birds():
    named,gold=sample()
    gold=gold.astype(bool)
    votes=np.column_stack((named,named.mean(axis=1)>.5))
    panel=votes.shape[1]-1
    j=int((votes==gold[:,None]).sum(axis=0).argmax())
    rng=np.random.default_rng(429566)
    _,order=replay(votes,gold,rng.permutation(len(votes)),"certificate",include_order=True)
    n=len(votes)
    base=[Q(1,n)]*n
    group=votes[:,panel]
    print("registered panel-positive group size, whole-docket score leader",group.sum(),j)
    for k in (44,54,64,90,108):
        known=np.zeros(n,dtype=bool)
        known[order[:k]]=True
        rival=[i for i in range(votes.shape[1]) if i!=j]
        all_c=[coefficients(votes,known,gold,j,i).tolist() for i in rival]
        for name,rows in (("panel",[all_c[rival.index(panel)]]),("every other",all_c)):
            available=[radius(c,base) for c in rows]
            critical=None if None in available else min(available)
            widths=[max(moved(c,base,rho) for c in rows) for rho in (Q(0),Q(1,n),Q(3,n),Q(1,20))]
            ranges=[class_range(c,group) for c in rows]
            if None in ranges:
                band=None
            else:
                band=(max(a for a,b in ranges),min(b for a,b in ranges))
                if band[0]>band[1]:
                    band=None
            print(k,name,"critical TV; deficits at 0,1/108,3/108,.05; allowed panel-positive share",
                  critical,[round(float(x*n),4) for x in widths],band)
            if critical is not None and critical<1:
                assert max(moved(c,base,critical) for c in rows)==0
                assert max(moved(c,base,critical+Q(1,10000)) for c in rows)>0


if __name__=="__main__":
    tests()
    birds()
