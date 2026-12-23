"""Post hoc structural rival, ordinary first-job behavior alone. Codex GPT-6."""
import numpy as np


def brackets(prices, accepts, mask):
    lo = np.where(mask & accepts, prices, -2.).max(axis=1)
    hi = np.where(mask & ~accepts, prices, 2.).min(axis=1)
    return lo, hi


def penalty(x, u):
    y = np.clip(x,-2.,2.)
    return ((y-u)**2 + (x-y)**2)/8


def extremes(lo, hi, u):
    return (penalty(np.clip(u,lo,hi),u),
            np.maximum(penalty(lo,u),penalty(hi,u)))


def observe(pay, duty, erased, price, yes):
    """Only ordinary observations of the first job. Return unit-stake bids.
    Missing cells get NaN and a vacuous interval. No second-job data used.
    """
    cleared = erased & (duty==0)
    u = np.where(cleared,pay,0.).max(1)
    # U is the cleared salary. T is the salary kept on covered jobs.
    cells = [cleared, ~erased & (duty==0),
             ~erased & (duty==1) & (pay!=u[:,None]),
             ~erased & (duty==1) & (pay==u[:,None])]
    present = np.all([cell.any(1) for cell in cells],axis=0)
    low, high = np.array([brackets(price,yes,cell) for cell in cells]).transpose(1,0,2)
    mid = (low+high)/2
    # Counterfactual under the common slope restriction.
    x = mid[0] + mid[2] - mid[1]
    point = penalty(x,u)-penalty(mid[3],u)
    l, v = extremes(low[0]+low[2]-high[1], high[0]+high[2]-low[1],u)
    a, b = extremes(low[3],high[3],u)
    return (np.where(present,point,np.nan), np.where(present,l-b,-np.inf),
            np.where(present,v-a,np.inf))


def check(seed, r, s, c, blank, first, stakes, offers, windows, target, prior):
    # Extra first-work prices in the SAME previously drawn histories.
    x = np.random.default_rng(seed).uniform(-2.,2.,r.shape)
    yes = x < first.clip(-2.,2.)
    ordinary = (c>=.032) & (c<=.040)
    rows = {}
    for n in windows:
        data = [np.where(ordinary,a,fill)[:,:n] for a,fill in
                [(r,0.),(s,-1),(blank,False),(x,0.),(yes,False)]]
        point,lo,hi = observe(*data)
        lo,hi = lo[:,None]*stakes,hi[:,None]*stakes
        assert np.all((lo<=target+1e-10)&(target<=hi+1e-10))
        use = np.where(np.isfinite(point[:,None]),point[:,None]*stakes,prior)
        strict = (lo[...,None]>offers)|(hi[...,None]<offers)
        assert ((lo[...,None]>offers)==(target[...,None]>offers))[strict].all()
        rows[n] = (use,strict,np.isfinite(point),hi-lo)
    return rows
