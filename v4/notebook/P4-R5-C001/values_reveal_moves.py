"""Recover one-step move facts from recomputed, independently priced continuations."""

import argparse
from fractions import Fraction as F
from functools import reduce
import json
from math import factorial, gcd
from pathlib import Path

import atlas
import frozen_boards as boards
import numpy as np
from scipy.optimize import linprog
import sympy as sp


def rank(x):
    """Exact small integer row elimination. Normalize to avoid coefficient growth."""
    rows = [[int(v) for v in row] for row in x]
    n,k = len(rows),len(rows[0])
    used = 0
    for j in range(k):
        pivot = next((i for i in range(used,n) if rows[i][j]),None)
        if pivot is None:
            continue
        rows[pivot],rows[used] = rows[used],rows[pivot]
        lead = rows[used]
        for i in range(used+1,n):
            a,b = lead[j],rows[i][j]
            if b:
                vals = [a*v-b*w for v,w in zip(rows[i],lead)]
                common = reduce(gcd,vals,0)
                rows[i] = [v//common for v in vals] if common else vals
        used += 1
        if used==n:
            break
    return used


def counts(g):
    """Every ordering of remaining squares is equiprobable under uniform continuation."""
    f = np.zeros((len(g["boards"]),10,3),np.int64)
    for s in reversed(range(len(f))):
        if g["terminal"][s]:
            winner = int(g["winner"][s])+1
            f[s,0,winner] = factorial(g["boards"][s].count("."))
        else:
            ids = g["child"][g["groups"][s]]
            f[s,1:] = f[ids,:-1].sum(0)
        assert f[s].sum()==factorial(g["boards"][s].count("."))
    return f


def feature_sets(c):
    n = len(c)
    return {"signed":(c[:,:,2]-c[:,:,0]).sum(1)[:,None],
            "outcomes":c.sum(1),"timing":c.sum(2),
            "timed_signed":c[:,:,2]-c[:,:,0],"timed_outcomes":c.reshape(n,-1)}


def record():
    return dict(positions=0,with_competing_moves=0,all_labeled_moves=0,all_nontrivial=0,
                identifiable_type_masses=0,mean_dimension=0,
                center_eligible=0,center_known=0,corner_eligible=0,corner_known=0)


def certificate(features,center):
    """A rational pair of move laws with equal old valuations and different center rates."""
    a = sp.Matrix(np.c_[np.ones(len(features),dtype=int),features].tolist())
    null = a.T.nullspace()
    e = sp.Matrix([int(x) for x in center])
    d = next((v for v in null if (v.T*e)[0]!=0),None)
    if d is None:
        return None
    d = [F(int(x.p),int(x.q)) for x in d]
    if sum(q*b for q,b in zip(d,center))<0:
        d=[-v for v in d]
    total = sum(t for t in d if t>0)
    hi,lo = [[max(F(0),sign*t)/total for t in d] for sign in (1,-1)]
    return list(map(str,lo)),list(map(str,hi))


def dual_price(x,f):
    # Represent a desired next-move payoff by quoted future tickets.
    A = np.c_[np.ones(len(f)),x]
    k=A.shape[1]
    lp=linprog(np.r_[0.,np.ones(2*(k-1))],A_eq=np.c_[A[:,:1],A[:,1:],-A[:,1:]],b_eq=f,
               bounds=[(None,None)]+[(0,None)]*(2*(k-1)),method="highs")
    if not lp.success:
        return None
    w=lp.x[1:k]-lp.x[k:]
    assert max(abs(A@np.r_[lp.x[0],w]-f))<1e-7
    return float(abs(w).sum())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",required=True,type=Path)
    parser.add_argument("--output",type=Path,default=Path("values_reveal_moves.json"))
    args = parser.parse_args()
    boards.acquire(args.cache)
    g=boards.game(args.cache)
    f=counts(g)
    by_set={k:record() for k in feature_sets(f[:1])}
    gains=[]
    precision=[]
    root={}
    for s,edges in g["groups"].items():
        ids=g["child"][edges]
        c=f[ids]
        n=len(ids)
        moves=np.array([next(j for j,(a,b) in enumerate(zip(g["boards"][s],g["boards"][child])) if a!=b)
                        for child in ids])
        center=moves==4
        corners=np.isin(moves,[0,2,6,8])
        center_flags={}
        for name,x in feature_sets(c).items():
            base=np.c_[np.ones(n,dtype=int),x]
            dim=rank(base)
            r=by_set[name]
            r["positions"]+=1
            r["with_competing_moves"]+=n>1
            r["all_labeled_moves"]+=dim==n
            r["all_nontrivial"]+=dim==n and n>1
            r["identifiable_type_masses"]+=dim==len(np.unique(x,axis=0))
            r["mean_dimension"]+=dim
            for lab,offer in (("center",center),("corner",corners)):
                allowed=bool(offer.any() and not offer.all())
                if allowed:
                    identified=rank(np.c_[base,offer.astype(int)])==dim
                    r[lab+"_eligible"]+=1
                    r[lab+"_known"]+=identified
                    if lab=="center":
                        center_flags[name]=identified
            if g["boards"][s]==".........":
                root[name]=dict(rank=dim,distinct=len(np.unique(x,axis=0)),
                                center_identified=center_flags.get(name,False))
        if center_flags.get("timed_outcomes") and not center_flags.get("outcomes",True):
            gains.append((s,ids,moves,center))
            if len(precision)<180:
                cost=dual_price(c.reshape(n,-1)/c[0].sum(),center.astype(float))
                assert cost is not None
                precision.append(cost)
    for r in by_set.values():
        r["mean_dimension"]/=r["positions"]
    examples=[]
    for s,ids,moves,center in sorted(gains,key=lambda row:(len(row[1]),g["boards"][row[0]])):
        if len(examples)>=3:
            break
        c=f[ids]
        witness=certificate(c.sum(1),center)
        if not witness:
            continue
        low,high=([F(v) for v in a] for a in witness)
        change=sum((a-b)*int(z) for a,b,z in zip(high,low,center))
        if change<F(1,3):
            continue
        timed=[(np.unravel_index(j,c.shape[1:]),sum((a-b)*int(x[j]) for a,b,x in
                zip(high,low,c.reshape(len(c),-1)))/int(c[0].sum())) for j in range(30)]
        (ply,outcome),sep=max(timed,key=lambda z:abs(z[1]))
        examples.append(dict(board=g["boards"][s],legal_moves=moves.tolist(),law_lower=witness[0],law_higher=witness[1],
                             center_gap=str(change),separating_plies_after_move=int(ply),outcome=("O","draw","X")[outcome],
                             separating_probability_difference=str(sep)))
    result=dict(uniform_future=True,table=by_set,initial_board=root,
                new_center_identifications=len(gains),examples=examples,
                center_ticket_sensitivity_first_180=dict(n=len(precision),quantiles=np.quantile(precision,[0,.25,.5,.75,1]).tolist()))
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
