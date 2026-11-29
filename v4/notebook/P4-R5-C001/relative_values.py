"""Gauge-invariant cash effects of physical edits in a three-option verification network."""

import argparse
from itertools import product
import json
from pathlib import Path

import atlas
from archive import COUNTS, SCALES, draw, targets
import numpy as np
from price_geometry import load_model
from scipy.optimize import linprog


def exact_scale(q,edges):
    # Directed arcs are the upper constraints on each potential difference.
    arcs=np.array(list(edges)+[(j,i) for i,j in edges],int)
    diff=q[arcs[:,1]]-q[arcs[:,0]]
    l=np.ptp(diff,axis=1).max()/2
    rows=np.zeros((len(arcs),len(q)+1))
    rows[np.arange(len(arcs)),arcs[:,1]]=1
    rows[np.arange(len(arcs)),arcs[:,0]]=-1
    rows[:,-1]=-1
    result=linprog(np.r_[np.zeros(len(q)),1.],A_ub=rows,b_ub=diff.min(1),
                   bounds=[(0,0)]+[(None,None)]*(len(q)-1)+[(0,None)],method="highs")
    assert result.success
    scale=float(result.x[-1])
    centered=diff-diff.mean(1)[:,None]
    half=abs(centered).max()
    assert l<=scale+1e-8 and scale<=half+1e-8
    # Cycle mean for unit edges by Karp's formula on each connected graph.
    dp=np.zeros((len(q)+1,len(q)))
    for k in range(1,len(q)+1):
        dp[k]=np.inf
        np.minimum.at(dp[k],arcs[:,1],dp[k-1,arcs[:,0]]+diff.min(1))
    mean=np.min(np.max((dp[-1]-dp[:-1])/(len(q)-np.arange(len(q)))[:,None],axis=0))
    assert abs(scale+mean)<1e-7
    return dict(edge_half_spread=float(l),global_minimum=scale,centered=float(half),
                original=float(abs(diff).max()))


def graph_prices(fn):
    types=COUNTS[3]
    files=np.array([tuple(a)+tuple(b) for a,b in product(types,repeat=2)])
    raw=files[:,[1,2,4,5]]
    delta=abs(raw[:,None]-raw[None]).sum(2)
    edges=list(zip(*np.nonzero(np.triu(delta==1,1))))
    lookup={tuple(k):i for i,k in enumerate(raw)}
    squares=[]
    for i,x in enumerate(raw):
        for a,b in product((0,1),(2,3)):
            u=x+np.eye(4,dtype=int)[a]
            v=x+np.eye(4,dtype=int)[b]
            z=u+np.eye(4,dtype=int)[b]
            if all(tuple(key) in lookup for key in (u,v,z)):
                squares.append([i,lookup[tuple(u)],lookup[tuple(z)],lookup[tuple(v)]])
    out=[]
    for dx,dj in ((.5,.5),(.25,.85),(.82,.42)):
        x=np.column_stack((files,np.tile([dx,dj,.02],(len(files),1))))
        q=fn(x)
        groups=q[np.array(squares)]
        d=np.roll(groups,-1,axis=1)-groups
        pair=np.ptp(d,axis=2).max(1)/2
        cyclic=np.maximum(-d.min(2).mean(1),d.max(2).mean(1))
        ratio=np.maximum(pair,cyclic)/np.maximum(pair,1e-10)
        out.append(dict(case_reliability=dx,ref_reliability=dj,squares=len(squares),
                        cyclic_excess_squares=int(np.sum(cyclic>pair+1e-7)),
                        maximal_square_ratio=float(ratio.max()),all_files=exact_scale(q,edges)))
    return out


def hstate(layers,x):
    z=x/SCALES
    for w,b in layers[:-1]:
        z=np.maximum(0,z@w+b)
    return z


def assemble(layers,base,donor):
    fee=base.copy()
    fee[:,-1]=donor[:,-1]
    other=donor.copy()
    other[:,-1]=base[:,-1]
    h,b,c,f=(hstate(layers,k) for k in (base,donor,other,fee))
    truth=[targets(k)[:,:3]-targets(base)[:,:3] for k in (fee,other)]
    return b-h,f-h,c-h,truth


def groups(delta,fee,other,w):
    # Compare an actual disjoint split of hidden units with complementary uses.
    part=delta[:,:,None]*w
    y=(fee@w+delta@w-other@w)/2

    xt=part.transpose(0,2,1).reshape(-1,len(w))
    target=y.reshape(-1)
    gram=xt.T@xt/len(xt)
    cross=xt.T@target/len(xt)
    g=np.zeros(len(w))
    for _ in range(4*len(w)):
        sign=1-2*g
        change=2*sign*(gram@g-cross)+np.diag(gram)
        pick=np.argmin(change)
        if change[pick]>=-1e-13:
            break
        g[pick]=1-g[pick]
    return g


def edits(layers,train,test,seed):
    w=layers[-1][0][:,:3]/2
    wc=w-w.mean(1)[:,None]
    d,fee,other,_=assemble(layers,*train)
    td,tf,to,truth=assemble(layers,*test)
    actual=[t-t.mean(1)[:,None] for t in truth]
    rng=np.random.default_rng(seed+29)
    ph=rng.normal(size=len(w))
    ph*=.5/np.std(d@ph)
    wg=w+ph[:,None]
    assert np.max(abs((wg-wg.mean(1)[:,None])-wc))<1e-13
    g=groups(d,fee,other,wc)
    trial={"relative":g,"settled_absolute":groups(d,fee,other,w),
           "shifted_absolute":groups(d,fee,other,wg),"keep_recipient":np.zeros(len(w))}
    def scores(mask):
        cost=(td*mask)@wc
        rest=(td*(1-mask))@wc
        return [float(np.mean((pred-y)**2)**.5) for pred,y in zip((cost,rest),actual)]
    results={key:dict(size=int(z.sum()),cash_rms=scores(z)) for key,z in trial.items()}
    results["random_same_size"]=dict(cash_rms=np.mean([scores(rng.permutation(g)) for _ in range(24)],axis=0).tolist())
    results["legal_recompute"]=dict(cash_rms=[float(np.mean((z@wc-y)**2)**.5) for z,y in zip((tf,to),actual)])
    return results


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("relative_values.json"))
    args=ap.parse_args()
    examples=[]
    for n in (3,4,8,16):
        inc=np.eye(n)-1/n
        q=np.vstack((np.zeros(n),inc.cumsum(0)[:-1]))
        example=exact_scale(q,[(i,(i+1)%n) for i in range(n)])
        assert abs(example["global_minimum"]-(1-1/n))<1e-8
        examples.append(example)
    train=tuple(draw(8192,False,s) for s in (62062,87921))
    test=tuple(draw(8192,True,s) for s in (81724,87933))
    rows=[]
    for seed in atlas.SEEDS:
        for condition in ("full","initial","shuffled"):
            layers=atlas.affines(load_model(args.cache,"deep",seed,condition))
            rows.append(dict(seed=seed,condition=condition,
                             graphs=graph_prices(lambda x:.5+atlas.forward(layers,x/SCALES)[:,:3]/2),
                             edits=edits(layers,train,test,seed)))
    data=dict(tight_cycles=examples,physical=graph_prices(lambda x:targets(x)[:,:3]),network=rows)
    args.output.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
