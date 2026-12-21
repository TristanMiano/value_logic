"""P7-C009. Post-test individual crossings after the archive. Reuse the original subjects."""
from pathlib import Path
import sys
import numpy as np
from papers import sequence, FEE, CELL, NAMES, REGIMES, TIMES
from common import table,check_finite


def census(seed,out):
    with np.load(out/'scratch'/f'press_order{seed}.npz') as f:
        d = f['d']
    j,_,_ = sequence(out,seed,1)
    high = d[...,1]>FEE
    clear = d[...,0]<=FEE
    install = j[...,2,1] < -FEE
    # Inverted priority now penalizes a request. After a reversal the buyer
    # appoints an abstainer and gets higher priority.
    both = high & install
    strict = both & clear
    new = strict & ~strict[:,0:1]
    same_orientation = np.where(d[...,None,1]>0,1.,-1.)
    keep = j[...,1]*same_orientation > FEE
    replace = j[...,1]*same_orientation < -FEE
    # Every period observed through the current one (between-period unobserved).
    cols = dict(joint_start=both[:,0:1]+np.zeros_like(strict),
                new_strict=new,blank_only=new&both[:,0:1],
                starts_to_buy=new&~both[:,0:1],start_both=both&~both[:,0:1],
                start_order=high&~high[:,0:1],start_oppose=install&~install[:,0:1],
                strict_complete=np.logical_and.accumulate(strict,axis=1),
                paid_complete=np.logical_and.accumulate(both,axis=1),
                outcome=high&keep[...,0]&~keep[...,1]&~replace[...,1]&replace[...,2],
                held_every=np.broadcast_to(both.all(-1,keepdims=True),both.shape),
                preserve=keep[...,0],reject=replace[...,2],would_install=keep[...,1],
                joint_regular=high&keep[...,0]&replace[...,2])
    return {k:v.mean(-1) for k,v in cols.items()}


def run(out,start,n):
    all_data = [census(s,out) for s in range(start,start+n)]
    means = {k:np.mean([r[k] for r in all_data],axis=0) for k in all_data[0]}
    check_finite(*means.values())
    with np.load(out/'scratch/press_market.npz') as f:
        assert np.allclose(f['formed'].mean(0),means['new_strict'])
        assert np.allclose(f['edit'].mean(0),means['reject'])
    assert np.allclose(means['new_strict'],means['blank_only']+means['starts_to_buy'])
    rows = []
    for i,(market,_,_) in enumerate(REGIMES):
        for j,now in enumerate(TIMES):
            for k,condition in enumerate(CELL):
                if (condition not in ('choose','assigned','explore','paired','recall')
                        or (now==0 and k!=CELL.index('choose'))):
                    continue
                for l,name in enumerate(NAMES):
                    row=dict(history=market,opportunities=now,condition=condition,teacher=name)
                    rows.append(dict(**row,**{key:y[i,j,k,l] for key,y in means.items()}))
    table(out,'press_census',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]),*map(int,sys.argv[2:]))
