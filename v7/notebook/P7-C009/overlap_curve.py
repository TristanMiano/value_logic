"""Descriptive fee and quantity checks after the frozen archive test."""
from pathlib import Path
import sys
import numpy as np
from common import table
from overlap import valuation,quote


def run(out):
    cases=[]
    for seed in range(443000,443256):
        with np.load(out/'scratch'/f'over{seed}.npz') as f:
            w,h=f['w'],f['h']
        z,old=quote(h,w)
        # Three independent trained systems for this world.
        y=w[0,2,0]
        full=.8*old[0,2,0,:,0,1]
        rates=[]
        for shift in (.125,.25,.375):
            offers=[]
            for joint in (False,True):
                bids=[]
                for role in (0,1):
                    a=valuation(h[0],y[:,role],.5,.5,.5,.75,role,joint)
                    b=valuation(h[0],y[:,role],.5-shift,.5,0.,1.-.5*shift,-role,joint)
                    bids.append(a-b)
                offers.append(np.stack(bids,-1))
            rates.append(np.stack(offers,1))
        data=np.stack(rates,1)
        np.testing.assert_allclose(data[:,1,0,:],z[0,2,0,:,:2,1],rtol=0,atol=1e-12)
        np.testing.assert_allclose(data[:,1,1,:],z[0,2,0,:,:2,0],rtol=0,atol=1e-12)
        cases.append((data,full))
    data,full=map(np.stack,zip(*cases))
    rows=[]
    for i,d in enumerate((.125,.25,.375)):
        for j,x in enumerate(('product','joint')):
            bids=data[:,:,i,j]
            for cost in (0.,.005,.01,.02,.025,.03,.035,.04,.05):
                pay=bids>cost
                both=pay.all(-1)
                rows.append(dict(d=d,feature=x,fee=cost,win_loss=.25-.5*d,mean=bids[...,0].mean(),
                                 direct=pay[...,0].mean(),hire=pay[...,1].mean(),both=both.mean(),
                                 no_interest=(full<=cost).mean(),switch=(pay[...,0]&(full<=cost)).mean(),
                                 all_both=both.all(1).mean(),all_pay=pay[...,0].all(1).mean()))
    table(out,'overlap_curve',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
