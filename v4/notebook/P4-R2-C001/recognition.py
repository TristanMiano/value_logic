"""Quantifiers of recognition: an isolated rate and a changing physical unit."""
from math import ceil, log, sqrt
import numpy as np
from scipy.special import logsumexp
from scipy.stats import binom


def isolated_equality(delta=.05, level=.05):
    for n in range(1,5000):
        k = int(binom.ppf(level/2,n,.5))
        if 2*binom.cdf(k-1,n,.5) > level:
            k -= 1
        coverage = 1-2*binom.cdf(k-1,n,.5)
        wrong = binom.sf(k-1,n,.5-delta)-binom.sf(n-k,n,.5-delta)
        if coverage >= 1-level and wrong <= level:
            print(f"isolated fair coin n={n} acceptance={k}..{n-k} "
                  f"power={coverage:.6f} boundary_false={wrong:.6f}")
            return
    raise ValueError("raise search range")


def radial(log_error, info):
    return np.sqrt((1+info)*(2*log_error + np.log1p(info)))/info


def bounds(ns, nb, xs, xb, h, level=.05):
    gap = xs/ns - h*xb/nb
    rectangle = gap-radial(log(2/level),ns)-h*radial(log(2/level),nb)
    c = 2*log(1/level)+np.log1p(ns)+np.log1p(nb)
    ellipse = gap-np.sqrt(c*((1+ns)/ns**2+h*h*(1+nb)/nb**2))
    return rectangle,ellipse


def rare_calibration():
    h = .26
    # Use large logarithmic exposures without exponentiating them. Evaluate
    # at their law-of-large-numbers centers; these are limiting comparisons.
    for log_n in (25,100,400,1600,6400,25600):
        nb = 16*log_n
        inv = np.exp(-float(log_n))
        c = 2*log(20)+log_n+np.log1p(nb)
        rect = .016 - sqrt((1+inv)*inv*(2*log(40)+log_n))-h*radial(log(40),nb)
        ell = .016 - sqrt(c*((1+inv)*inv+h*h*(1+nb)/nb**2))
        print(f"log_n={log_n} standards={nb} structured_lower={rect:.6f} joint_lower={ell:.6f}")


def compare(true_gap, ratio=12, samples=768, max_blocks=1000):
    # A block closes only after recording the ordinary trials AND standards.
    level = .05
    h, b = .26, .4
    s = h*b+true_gap
    vproxy = 1/ratio+h*h
    margins = np.array([.004,.008,.016,.032,.064])
    bets = margins/vproxy
    rng = np.random.default_rng(1776+round(1000*true_gap)+ratio)
    xs, xb = np.zeros(samples),np.zeros(samples)
    stops = np.zeros((4,samples),dtype=int)
    for block in range(1,max_blocks+1):
        n = 20*block
        xs += 2*rng.binomial(20*ratio,(1+s)/2,samples)-20*ratio
        xb += 2*rng.binomial(20,(1+b)/2,samples)-20
        rectangle,ellipse = bounds(n*ratio,n,xs,xb,h,level)
        score = xs/ratio-h*xb
        log_bets = bets[:,None]*score - n*vproxy*bets[:,None]**2/2
        decisions = np.array([rectangle>0,ellipse>0,log_bets[2]>log(1/level),
                              logsumexp(log_bets,axis=0)-log(len(bets))>log(1/level)])
        stops[(stops==0) & decisions] = n
    for name,dates in zip(("marginal","joint","target","mixture"),stops):
        # Include administrative censoring in the reported median.
        med = np.median(np.where(dates>0,dates,np.inf))
        print(f"gap={true_gap:.3f} ratio={ratio} {name} licensed={np.mean(dates>0):.4f} "
              f"median_standards={med:.0f} median_cost={med*(ratio+9):.0f}")


if __name__=="__main__":
    isolated_equality()
    rare_calibration()
    for gap, ratio in ((.016,1),(.016,12),(.016,36),(0.,12)):
        compare(gap,ratio)
