"""Integrated physical controls for founder, holder and tariff votes.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from adopt import best,N,R
from adoption_tests import actual,features,founders
from measure import table


def run(work):
    M,c=20.,.25
    L=M*(1.-np.eye(N))/(N-1)
    A=c*L
    zero=np.zeros((N,3))
    def cash(y):
        q=founders+y@features
        volume=L*.5*(1.+q@q.T/16.-c)
        return c*(volume.sum(axis=1)-volume.sum(axis=0))
    before=actual(zero,L,c,zero,c)
    rows=[]
    for size,y in [(3,.01),(4,1/15),(5,.1),(6,.03),(12,.0),(12,.15),
                   (12,.20),(12,R**2)]:
        B=zero.copy()
        B[:size,2]=np.sqrt(y)
        vote=actual(B,L,c,zero,c)-before
        assert np.allclose(vote[size:],0.)
        load=M*(size-1)/(N-1)
        assert np.allclose(vote[:size],.5*(load*c-1)*y-.25*load*y*y)
        change=B.copy()
        best(change,A,L,0,False)
        assert np.isclose(change[0,2],min(R,load*c*np.sqrt(y)/(2.+load*y)))
        entry=B.copy()
        if size<N:
            best(entry,A,L,size,False)
            assert actual(entry,L,c,zero,c)[size]>before[size]
        founder=actual(zero,L,c,zero,0.)+cash(zero)-before
        # Incumbent compares rollback plus the baseline tariff with status quo,
        # and separately keeping ends and rebasing the fixed payments today.
        today=actual(B,L,c,B,c)
        reset=actual(zero,L,c,B,0.)+cash(zero)-today
        rebase=actual(B,L,c,B,0.)+cash(B)-today
        assert np.allclose(founder,M*c*c/4.) and np.allclose(rebase,founder)
        if size==N:
            q=founders+B@features
            copies=(L*.5*(1.+q@q.T/16.-c)).sum(axis=0)
            assert np.allclose(reset,founder-vote-y*(1.+copies))
            if y==.15:
                assert np.allclose(B,change)
                assert np.all(reset<0)
        rows.append(dict(k=size,strength=y,gain=vote[0],revision=change[0,2]**2,
            entrant=entry[size,2]**2 if size<N else np.nan,private_price=.5*y,
            before=founder[0],rollback=reset[0],rebase=rebase[0]))
    table(work,'regular',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
