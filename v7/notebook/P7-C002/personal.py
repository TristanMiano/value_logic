"""Personalized selection, delayed commitment and swaps after retention tests."""
from pathlib import Path
import sys
import numpy as np

from retainer import OPTIONS, COST, COMPARE, TEST
from school import save


def analyze(data,width):
    fee=np.array([0.,0.,COST,COST])[:,None,None,None]
    n=int(data["size"])
    r=data["rates"]
    shape=(4,len(r),n,2)
    real=data["observed"].reshape(shape)-fee
    path=data["log"][:,:,0].mean(0,dtype=float).reshape(shape)-fee
    direct=data["direct"][:,:,0].mean(0,dtype=float).reshape(shape)-fee
    assert TEST==COMPARE and len(data["direct"])==2*TEST
    assert np.array_equal(real.argmax(0).reshape(-1),data["best"])
    trial=data["judge"][0].reshape(shape[1:])
    def value(choices):
        return (choices*path).sum(0)
    selected=(real.argmax(0)[None]==np.arange(4)[:,None,None,None]).astype(float)
    own=value(selected)
    opp=value(selected[...,::-1])
    shuffled=value((selected.sum(2,keepdims=True)-selected)/(n-1))
    # Other pairs' own validation earnings, conditioned on the same role and
    # same rate. This benchmark gets an additional, external network of peers.
    mandate=(real.sum(2,keepdims=True)-real).argmax(0)
    group=value(mandate[None]==np.arange(4)[:,None,None,None])
    families=selected[2:].sum(0)
    independent=(families.sum(1,keepdims=True)-families)/(n-1)
    same_other=(families*independent[...,::-1]+(1-families)*(1-independent[...,::-1]))
    same=(families==families[...,::-1])
    # Retention fees for an immediate commitment either apply from day one,
    # or are waived in the trial period for every customer including it.
    carried=(own+trial)/2
    peer_gap=(own-opp).mean(-1)
    data=dict(own=own,opponent=opp,same_role=shuffled,role_mandate=group,
              agree=same,null=same_other,agree_extra=same-same_other,
              trial=trial,second=carried,paid=carried-COST/4,
              own_positive=own>opp,own_negative=own<opp,swap=own-opp)
    for i,name in enumerate(OPTIONS):
        data["now_"+name]=direct[i]
    for i,rate in enumerate(r):
        a={k:u[i].mean() for k,u in data.items()}
        best=direct[:,i].mean((1,2))
        free=best+fee[:,0,0,0]/2
        # 'paid' customers spend half the comparison blocks with square.
        yield dict(width=width,rate=rate,**a,
                   se_swap=peer_gap[i].std(ddof=1)/np.sqrt(n),
                   best_now=best.max(),best_free=free.max(),
                   compared=a["second"]-best.max(),
                   compared_waive=a["second"]-free.max(),
                   compared_paid=a["paid"]-best.max())


if __name__=="__main__":
    work,out=map(Path,sys.argv[1:])
    rows=[]
    for j in [1,8]:
        with np.load(work/f"retainer_market_{j}.npz") as data:
            rows.extend(analyze(data,j))
    save(out/"personal.csv",rows)
