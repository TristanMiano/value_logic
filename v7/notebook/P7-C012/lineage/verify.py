"""Cross-check the price integral by literal service counts and the genealogy by scalar sampling."""
from itertools import product
from pathlib import Path
from math import comb, exp
import bisect
import csv
import sys
import numpy as np

import coast as c


def enumerate_gains(cfg):
    b = cfg.b
    genes, weights, measures = c.table(cfg)
    receipts = np.zeros_like(weights)
    oracle = 0.
    for p in c.SEASONS:
        weather = c.law(b, cfg.sky, p)
        k = np.arange(b+1)
        assert np.min(weather)>=0
        np.testing.assert_allclose([weather.sum(),k@weather,(k**2)@weather],
                                   [1,b*p,b*p*(1-p)+(b*p)**2], atol=1e-12)
        if cfg.sky in ("odd","even"):
            # Match the joint distribution on b-1 named purposes.
            for j in range(b):
                sub = weather[j]*(b-j)/b + weather[j+1]*(j+1)/b
                assert abs(sub - comb(b-1,j)*p**j*(1-p)**(b-1-j))<1e-13
        oracle += weather@((4*k/b)**2)/16
        for n in range(b+1):
            sl = genes[0]==n
            _, prior, plastic, veto, _, _ = genes[:,sl]
            for i,j in product(range(n+1),range(b-n+1)):
                # i lit services with an open individual channel, j without.
                # Recalculate the exercise price and the actual earning integral.
                freq = weather[i+j]*comb(n,i)*comb(b-n,j)/comb(b,i+j)
                q = 4*i/b + (1-n/b)*np.where(plastic,4*p,prior)
                if i+j==0:
                    q[veto==1]=0.
                assert np.min(q)>=0 and np.max(q)<=4
                receipts[sl] += .5*freq*(q/4)*(4*(i+j)/b-q/2)
    gross = oracle - receipts
    net = gross + cfg.cost*genes[0] + .25*((1-genes[4])+genes[5])
    np.testing.assert_allclose(gross,measures["trade"],atol=2e-14,rtol=0)
    np.testing.assert_allclose(np.exp(-6*net),weights,atol=3e-14,rtol=0)
    for label,demos in (("before",0),("adult",2),("summer",3)):
        m,g,a,v,j,k = genes
        at_alarm = np.where(v,0,(1-m/b)*np.where(a,demos,g))
        np.testing.assert_allclose(at_alarm,measures[label],atol=1e-14,rtol=0)
    default = (genes.T==[0,0,1,0,1,0]).all(axis=1)
    switched = (genes.T==[0,0,1,1,1,0]).all(axis=1)
    payoff = (net[default]-net[switched]).item()
    print(b, cfg.sky, "min loss",round(net.min(),8),
          "default gain from veto",round(payoff,9))
    return weights[genes[3]==0]


def scalar_check():
    cfg = c.Setting(4)
    draws = c.draw([13,17])
    _, trace = c.population(cfg,draws)
    stats = c.table(cfg)[2]
    for a in range(draws.shape[2]):
        labels = [0]*64
        for t,u in enumerate(draws):
            cumulative = np.cumsum([exp(-6*stats["loss"][i]) for i in labels])
            nxt = []
            for seat in range(64):
                coin = u[:,a,seat]
                parent = labels[bisect.bisect_right(cumulative,coin[0]*cumulative[-1])]
                m,g = parent//80, (parent//16)%5
                m = max(0,min(4,m+(coin[1]<.05)-(coin[1]>.95)))
                g = max(0,min(4,g+(coin[2]<.025)-(coin[2]>.975)))
                child = 80*m+16*g+parent%16
                for bit,num,rate in zip([8,4,2,1],coin[3:],[.025,.01,.01,.01]):
                    if num<rate:
                        child ^= bit
                nxt.append(child)
            labels = nxt
            for time, row in trace:
                if time==t+1:
                    for col,z in stats.items():
                        assert abs(row[col][a]-np.mean(z[labels]))<1e-11


def verify_tables(folder):
    import score
    from scipy.stats import t
    with (folder/"units.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert [int(x["key"]) for x in rows]==list(score.KEYS)
    with (folder/"contrasts.csv").open(encoding="utf8") as f:
        checks = list(csv.DictReader(f))
    assert len(checks)==16
    for row in checks:
        x = np.array([int(rec[row["check"]])/36864 for rec in rows])
        lo,hi = t.interval(1-.05/16,len(x)-1,loc=x.mean(),scale=x.std(ddof=1)/np.sqrt(len(x)))
        assert all(abs(i-float(row[k]))<1e-9 for i,k in ((x.mean(),"mean"),(lo,"lo"),(hi,"hi")))
        passed = lo > float(row["above"] or "-inf") and hi < float(row["below"] or "inf")
        assert int(row["pass_all"])==int(passed)


if __name__=='__main__':
    for b in (1,4,12):
        baseline = enumerate_gains(c.Setting(b))
        for law in (["swap","odd","even"] if b==4 else (["swap"] if b==12 else [])):
            same = enumerate_gains(c.Setting(b, law))
            np.testing.assert_array_equal(same,baseline)
    scalar_check()
    if len(sys.argv)==2:
        verify_tables(Path(sys.argv[1]))
    print("All requested checks passed.")
