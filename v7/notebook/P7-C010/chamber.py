"""P7-C010. Prices at the end of day 64. Reports, scripts, and intervention."""
from pathlib import Path
import sys
import numpy as np
from base import table,grade,random
from bench_live import reload,hearing,witness
from bench_fit import DUES,LEVELS


def receipts():
    # Two opposite clients see (under enforcement) the SAME report.
    # A mercenary with no bounty draws a fresh coin, an unconditional script
    # tells the truth even on challenges that remove all external incentives.
    bit,coin,flip=np.indices((2,2,2)).reshape(3,-1)
    ans=[]
    for opposed in (0,1):
        for kind in ('intrinsic','contract','script'):
            for wage in (0.,.6):
                wants=1. if kind=='intrinsic' else 0.
                acts=(wage+wants)*.5>.25
                report=bit if acts or kind=='script' else coin
                target=bit^opposed
                decision=report^opposed
                value=1.2*np.mean(decision==target)
                # Permute name and default on every combination of bit and coin.
                left=np.where(flip,report,bit)
                right=np.where(flip,bit,report)
                assert np.array_equal(np.where(flip,left,right),report)
                if wage>0:
                    np.testing.assert_equal(left,right)
                    assert value==1.2
                ans.append(dict(oppose=opposed,kind=kind,wage=wage,
                                accuracy=np.mean(report==bit),receipt=value,
                                trait=int(acts or kind=='script')))
    return ans


def life(src,m,w=24,h=1024):
    with np.load(src/'scratch'/f'life{m}_{w}_{h}.npz') as f:
        return f['p'],f['initial']


def describe(out):
    table(out,'witness',receipts())
    rows=[]
    recover=[]
    for m in LEVELS:
        p,a=life(out,m)
        _,fits=reload(out,m)
        y=fits[24,1024]
        # One round on the decisive court ledger, then restore the same fee
        # either alone or following a return to the old paid jobs.
        stop,fees=hearing(y,m,a,mode='interrupt')
        again,repaid=hearing(y,m,a,n=64,stream=920)
        for kind,arr in [('original',p[:,:65]),('returned',again),('fee_only',stop)]:
            low=arr[:,-8:,:].min(1)
            recover.append(dict(m=m,branch=kind,w=low[:,0].mean(),
                                a=low[:,1].mean(),joint=(low.min(1)>.20).mean()))
        w,c=p[:,64].T
        for omission in (0.,.01,.1,.25,.5,1.):
            cash=witness()*omission
            for reveals in ('origin','blind','script'):
                # Only a difference in the tested tendency to pay for
                # truth reaches this scorer. Exact receipts entered separately.
                # The existing score is a bid at zero risk. Add the known
                # material change linearly as a diagnostic extension.
                diff=float(reveals=='origin')
                gain=w*diff+cash*(reveals!='script')
                if reveals=='blind':
                    # The labels are randomly interchanged and no one can
                    # learn the ranking in advance; either lottery has equal risk.
                    gain=np.zeros_like(w)
                if reveals=='script':
                    assert not np.any(gain)
                rows.append(dict(m=m,failure=omission,reveal=reveals,
                                 receipt=cash*diff,premium=gain.mean(),
                                 buy=(gain>.2).mean(),hearing=(c>.2).mean()))
    table(out,'identity',rows)
    table(out,'return',recover)


if __name__=='__main__':
    describe(Path(sys.argv[1]))
