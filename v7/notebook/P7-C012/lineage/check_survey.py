"""Literal bid and threshold checks for the aged rosters. Codex (GPT-6)."""
from itertools import product
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.stats import t
import symptom as s
from check_pairs import close, pair_test


def explicit():
    """Sum over latent states, observations, paying clerks and fresh labels."""
    rng = np.random.default_rng(12)
    for ages in ("mature","same","rotate"):
        for _ in range(28):
            roster=rng.uniform(.02,.98,(2,2))
            w,x=s.worlds(roster,ages)
            pair,r,gram,gap=s.true_market(w,x)
            ch=np.stack((1-x,x),axis=-1)
            prior,prob=s.conditional(pair)
            mat=s.matrix(prior,prob)
            close(gap,pair_test(w,*ch),4e-8)
            # Price a real veto for a fixed default buyer and integrate
            # over uniform amendment fees with and without reports.
            z=np.tile([1/16,1/4096],len(w)//2)/2
            worth=[]
            for D in ch:
                label=w@D
                bid=(w*z)@D/label
                worth.append((label@bid**2-(w@z)**2)/(w@z**2-(w@z)**2))
            close(r,worth)
            if ages!="same":
                close(r,np.diag(gram))
            # Compare against a square grid and integrate the optimal
            # ticket's returns independently, including fitted bid errors.
            de=s.select(mat)
            grid=np.asarray(list(product(np.linspace(-1,1,41),repeat=2)))
            assert s.utility(mat,de)+1e-13>=s.utility(mat,grid).max()
            for fit,d in [(prob,de),(rng.random(prob.shape),rng.uniform(-1,1,2))]:
                expected=s.sale(mat,prior,prob,fit[None],d[None])[0]
                money=.5+np.outer(d,[-.5,.5])
                bids=.5+((fit-.5)*d).sum(-1)/2
                for i in range(2):
                    bids[0,i]=sum(pair[e,i]@money[e]/pair[e,i].sum() for e in range(2))/2
                actual=0.
                for i,h,j,e,k in product(range(2),range(len(w)),range(2),range(2),range(2)):
                    q=bids[i,j]
                    actual+=(2*i-1)*w[h]*ch[i,h,j]*.5*ch[e,h,k]*q*(money[e,k]-q/2)
                close(actual,expected)
            # Force zero-mass empirical rows and columns.
            sparse=np.zeros_like(pair)
            sparse[:,1,1]=1
            ph,qh=s.conditional(sparse)
            assert np.all(ph==1) and np.isfinite(s.matrix(ph,qh)).all()
    for b in (4,12):
        print(f"{b} services, ideal one-night count and alarm",*s.physical(b))


def verify(folder):
    with (folder/"units.csv").open(encoding="utf8") as f:
        rows=list(csv.DictReader(f))
    with (folder/"contrasts.csv").open(encoding="utf8") as f:
        checks=list(csv.DictReader(f))
    assert len(rows)==256 and len(checks)==16
    for row in checks:
        units=[u for u in rows if u["uses"]==row["uses"]]
        assert [int(u["first"]) for u in units]==list(range(131000,133048,16))
        x=np.array([float(u[row["check"]]) for u in units])
        lo,hi=t.interval(1-.05/16,127,loc=x.mean(),scale=x.std(ddof=1)/np.sqrt(128))
        close([x.mean(),lo,hi],[float(row[n]) for n in ("mean","lo","hi")],2e-9)
        passed=lo>float(row["above"] or "-inf") and hi<float(row["below"] or "inf")
        assert int(passed)==int(row["pass_all"])


if __name__=="__main__":
    explicit()
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]))
    print("All requested checks passed.")
