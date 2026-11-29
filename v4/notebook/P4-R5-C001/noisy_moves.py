"""Sharp center-move prices from fallible terminal valuations on the pinned game graph."""

import argparse
from collections import defaultdict
import json
from pathlib import Path

import frozen_boards as boards
import numpy as np
from scipy.optimize import linprog,minimize
from values_reveal_moves import counts


PRICES=(0.,.005,.02,.05,.10)
DISCOUNTS=(.15,.30,.50,.70,.85,.95,.99)


def robust(F,h,eta,designed):
    n,d=F.shape
    if designed:
        # Shift coefficient minimum to zero; constant repayment is free.
        objective=np.r_[0.,np.zeros(d),1.,eta]
        plus=np.c_[np.ones(n),F,-np.ones(n),np.zeros(n)]
        minus=np.c_[-np.ones(n),-F,-np.ones(n),np.zeros(n)]
        envelope=np.c_[np.zeros(d),np.eye(d),np.zeros(d),-np.ones(d)]
        rows=np.vstack((plus,minus,envelope))
        rhs=np.r_[h,-h,np.zeros(d)]
    else:
        objective=np.r_[0.,eta*np.ones(2*d),1.]
        plus=np.c_[np.ones(n),F,-F,-np.ones(n)]
        minus=np.c_[-np.ones(n),-F,F,-np.ones(n)]
        rows=np.vstack((plus,minus))
        rhs=np.r_[h,-h]
    lp=linprog(objective,A_ub=rows,b_ub=rhs,bounds=[(None,None)]+[(0,None)]*(len(objective)-1),method="highs")
    assert lp.success
    w=lp.x[1:1+d].copy()
    if not designed:
        w-=lp.x[1+d:1+2*d]
    b=lp.x[0]
    sensitivity=np.ptp(w) if designed else np.abs(w).sum()
    attained=np.abs(F@w+b-h).max()+eta*sensitivity
    assert abs(attained-lp.fun)<1e-7
    return lp.fun,b,w


def ambiguity(F,h,eta,designed):
    n,d=F.shape
    reports=np.c_[F.T,-F.T]
    norm=np.zeros((2,2*n))
    norm[0,:n]=1
    norm[1,n:]=1
    if designed:
        # Each hypothetical unit-range quote can be identical on two laws
        # when their outcome distributions are at most 2 eta apart in TV.
        upper=np.r_[np.c_[reports,-np.eye(d)],np.c_[-reports,-np.eye(d)],
                    np.r_[np.zeros(2*n),np.ones(d)][None,:]]
        rhs=np.r_[np.zeros(2*d),4*eta]
        norm=np.c_[norm,np.zeros((2,d))]
        cost=np.r_[-h,h,np.zeros(d)]
    else:
        upper=np.r_[reports,-reports]
        rhs=np.full(2*d,2*eta)
        cost=np.r_[-h,h]
    lp=linprog(cost,A_ub=upper,b_ub=rhs,A_eq=norm,b_eq=[1,1],bounds=(0,None),method="highs")
    assert lp.success
    return -lp.fun/2


def fit_simplex(F,observed):
    """Fit a candidate move mixture to the full revealed outcome histogram."""
    init=np.full(len(F),1/len(F))
    def obj(p):
        residual=p@F-observed
        return residual@residual,2*F@residual
    opt=minimize(obj,init,jac=True,method="SLSQP",bounds=[(0,1)]*len(F),
                 constraints=[dict(type="eq",fun=lambda p:p.sum()-1,jac=lambda p:np.ones_like(p))],
                 options=dict(ftol=1e-11,maxiter=250))
    assert opt.success or abs(opt.x.sum()-1)<1e-8 and np.linalg.norm(opt.jac)<1e-5
    return opt.x


def instruments(raw):
    # Row order is the externally named next move, columns are timed terminal receipts.
    n=len(raw)
    f=raw/raw[0].sum()
    full=f.reshape(n,-1)
    signed=f[:,:,2]-f[:,:,0]
    disc=(1+signed@(np.array(DISCOUNTS)[None,:]**np.arange(10)[:,None]))/2
    return f,dict(terminal=(f.sum(1),True),discounts=(disc,False),separate=(full,False),designed=(full,True))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("noisy_moves.json"))
    args=ap.parse_args()
    boards.acquire(args.cache)
    g=boards.game(args.cache)
    law=counts(g)
    unique=defaultdict(list)
    for s,edges in g["groups"].items():
        child=g["child"][edges]
        moves=[next(i for i,(a,b) in enumerate(zip(g["boards"][s],g["boards"][j])) if a!=b) for j in child]
        if 4 not in moves or len(moves)<2:
            continue
        c=moves.index(4)
        others=sorted(tuple(row.flatten()) for i,row in enumerate(law[child]) if i!=c)
        key=(tuple(law[child[c]].flatten()),*others)
        unique[key].append(g["boards"][s])
    rng=np.random.default_rng(755739)
    assays=defaultdict(list)
    games=defaultdict(list)
    selected=[]
    faulty=defaultdict(list)
    for key,names in unique.items():
        raw=np.array(key).reshape(-1,10,3)
        n=len(raw)
        h=np.eye(n)[0]
        f,menus=instruments(raw)
        fits={}
        for label,(F,design) in menus.items():
            for eta in PRICES:
                err,b,w=robust(F,h,eta,design)
                if eta in (0,.02,.10):
                    assert abs(err-ambiguity(F,h,eta,design))<3e-7
                fits[label,eta]=(err,b,w)
                assays[label,eta].extend([err]*len(names))
        # An unregistered receipt replaces the true one with probability delta;
        # its entire distribution is allowed to vary by file. Keep price error .02.
        for delta in (.025,.05,.10,.20):
            eta=(.02+delta/2)/(1-delta)
            F=menus["designed"][0]
            value,_,_=robust(F,h,eta,True)
            assert abs(value-ambiguity(F,h,eta,True))<1e-7
            faulty[delta].extend([value]*len(names))
        if fits["terminal",0][0]<1e-7 or fits["designed",0][0]>1e-7:
            continue
        selected+=names
        full=f.reshape(n,-1)
        for board in names:
            c=rng.uniform(.1,.9)
            law0=np.r_[c,(1-c)*rng.dirichlet(np.ones(n-1))]
            for draws in (64,256):
                joint=rng.multinomial(draws,(law0[:,None]*full).ravel()).reshape(full.shape)
                hist=joint.sum(0)/draws
                obs=hist.reshape(10,3)
                samples={"terminal":obs.sum(0),"separate":hist,"designed":hist,
                         "discounts":(1+(obs[:,2]-obs[:,0])@(np.array(DISCOUNTS)[None,:]**np.arange(10)[:,None]))/2}
                pred={"direct_move":joint[0].sum()/draws,"timed_histogram_fit":fit_simplex(full,hist)[0],
                      "prior_half":.5}
                for label,z in samples.items():
                    _,b,w=fits[label,.05]
                    pred[label]=np.clip(b+w@z,0,1)
                for label,v in pred.items():
                    games[label,draws].append(float(v-c))
    total=sum(map(len,unique.values()))
    fractions={}
    for (name,eta),z in assays.items():
        a=np.array(z)
        fractions[f"{name}_{eta:.3f}"]=dict(exact=int((a<1e-7).sum()),within_05=int((a<=.05+1e-7).sum()),
                                      within_10=int((a<=.10+1e-7).sum()),mean_ambiguity=float(a.mean()),
                                      quartiles=np.quantile(a,[.25,.50,.75]).tolist())
    scored={f"{name}_{n}":dict(rmse=float(np.mean(np.array(z)**2)**.5),
                               mean_cash_regret=float(np.mean(np.array(z)**2)/2)) for (name,n),z in games.items()}
    args.output.write_text(json.dumps(dict(total=total,distinct_local_games=len(unique),new_positions=len(selected),
                                          comparison=fractions,trials=scored,
                                          contamination={str(k):int((np.array(v)<=.10+1e-7).sum()) for k,v in faulty.items()}),indent=2)+"\n",
                           encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
