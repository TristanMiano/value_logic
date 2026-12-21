"""Independently choose the best procedure at price grid probes and audit threshold assumptions."""
import sys
from pathlib import Path
import numpy as np
from attention_market import sample, rebates, H, WIDTHS, COPIES, FEES
from evidence import table


def audit(out, begin, count):
    roots=range(begin,begin+count)
    rows=[]
    for n in (0,256,1024,16384):
        total=missed=wrong=blind=mismatch=cross=0
        largest=0.
        for w in WIDTHS:
            for rep in range(COPIES):
                file=out/'scratch'/f'att_{w}_{rep}_{n}.npz'
                raw=np.load(file)
                d=raw['d'].reshape(count,12,4)
                packs=[sample(k,rep,n,24) for k in roots]
                cost,mass,noise=(np.stack([p[i] for p in packs]) for i in (3,4,5))
                B=rebates()
                premium=d[:,:,None]+(B@H.T)
                intercept=(premium[:,:,:,None]*mass[:,None,None]).sum(-1)
                value=intercept-cost[:,None,None]+noise[:,None,None]
                chance=mass.sum(-1)[:,None,None]
                target=raw['mids']
                spread=raw['widths']
                # At 1/32 of markets, actually perform 14 interactive bisection
                # steps at both crossings, observing only the best procedure's
                # aggregate purchase rate. Tie break toward higher purchases.
                V,m=value[::32],chance[::32]
                for side in [0,1]:
                    lo=np.full(V.shape[:-1],-10.)
                    hi=-lo
                    for _ in range(14):
                        mid=(hi+lo)/2
                        plan=V-m*mid[...,None]
                        # blind buy if beats intermediate and refusal,
                        # some purchase if any plan meets a zero threshold
                        yes=((plan[...,0]>=np.maximum(0,plan[...,1:].max(-1))) if not side
                             else (plan.max(-1)>=0))
                        lo=np.where(yes,mid,lo)
                        hi=np.where(yes,hi,mid)
                    expected=target[::32]+(2*side-1)*spread[::32]
                    largest=max(largest,np.max(abs(.5*(hi+lo)-expected)))
                    cross+=mid.size
                # Check which procedures actually beat both alternatives near
                # the lower and upper boundaries in every diagnostic region.
                for k,t in enumerate([target-spread+.001,target+spread-.001]):
                    decided=value-chance*t[...,None]
                    chosen=np.where(decided.max(-1)>=0,decided.argmax(-1),-1)
                    sub=chosen[...,1:].reshape(count,12,6,7)
                    off=sub!=(1+np.arange(6))[:,None]
                    if k==0:
                        fail=off; early=sub
                    else:
                        mismatch+=np.any(early!=sub,axis=(-1,-2)).sum()
                        fail |= off
                # Count nonzero ordinary plateaus without rounding.
                margin=value[...,0,:]-chance[...,0,:]*value[...,0,0,None]
                blind+=(np.max(margin[...,1:],-1)<=0).sum()
                missed+=np.any(fail,axis=(-1,-2)).sum()
                wrong+=fail.sum()
                total+=count*12
        assert largest<1.e-9
        rows.append(dict(ntrial=n,panels=total,no_test=blind,unexpected=missed,
                         off_targets=wrong,different=mismatch,quotes=cross,largest=largest))
    table(out,'attention_audit',rows)
    print(rows)


if __name__=='__main__':
    audit(Path(sys.argv[1]), *map(int,sys.argv[2:4]))
