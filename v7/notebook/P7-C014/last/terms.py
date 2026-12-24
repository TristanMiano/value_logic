"""Evaluate the priced authority to set and to replace a musical ideal. P7-C014."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

from ears import LOUD, SEED, decode

D = .75
THETA = .8
GAIN = np.array([.5, (1 + np.sqrt(2))/2])
DATES = 64
SCHOOLS = ['brief','long','wide']


def moments(channel, prices, gain=GAIN):
    """For each agent, joint mass over observed bit (rows) and reality (columns)."""
    joint = .5 * np.stack([1-channel,channel],axis=1)
    prob = joint.sum(axis=2)
    # Unused conditional rows get the prior. Their weight remains zero.
    cond = np.divide(joint, prob[:,:,None], out=np.full_like(joint,.5),
                     where=prob[:,:,None]>0.)
    A = cond @ (2-THETA+THETA*gain**2)
    B = cond @ (2-THETA+THETA*gain)
    return prob, A, B, cond @ prices


def term(stats, next_M, next_N):
    prob,A,B,k = stats
    den = A + D*next_M[:,None]
    num = B + D*next_N[:,None]
    q = (num+k) / (den+k)
    M = np.sum(prob*(den*q**2+k*(q-1)**2),axis=1)
    N = np.sum(prob*num*q,axis=1)
    assert np.allclose(M-N, np.sum(prob*k*(1-q),axis=1), atol=1e-11, rtol=0)
    return M,N,q


def career(channel, prices, dates=DATES, gain=GAIN):
    stats = moments(channel,prices,gain)
    prob = stats[0]
    M,N = np.zeros((2,len(channel)))
    C = 0.
    q = np.empty((len(channel),dates,2))
    gap = np.ones((len(channel),dates+1))
    for j in reversed(range(dates)):
        if j == 0:
            future = M,N
        M,N,q[:,j,:] = term(stats,M,N)
        C = D*C+2.
        gap[:,j] = gap[:,j+1] * np.sum(prob*q[:,j,:],axis=1)
    assert (q>0).all()
    return q,gap,(M-2*N+C)/16,future,C


def paths(bits, channel, q, gap, side, signals, random, sign):
    # 256 careers, paired dates and underlying contexts across all arms.
    arm = bits[signals]
    alt = (random < channel[LOUD[signals].astype(int)]).astype(int)
    idx = np.arange(DATES)
    multipliers = q[idx,arm]
    trajectory = np.cumprod(multipliers, axis=1)
    last = trajectory[:,-1]
    control = np.prod(q[idx,alt],axis=1)
    # Initial +/-1 each. Price for own-source tie x0+1 vs x0-1 equals x0*(factor-1)/4.
    pay = sign*(last-1)/4 > .01
    before = np.column_stack((np.ones(len(last)), trajectory[:,:-1]))
    fixed = before * gap[None,:-1]
    # A fixed historian anticipating the final holder's ideal has centered increments.
    first_half = trajectory[:,31]
    return dict(sim=last.mean(), matched=control.mean(), pay=pay.mean(),
                price=side*(last.mean()-1)/4, opposite=np.mean(last<=0),
                half=first_half.mean(), half_forecast=(first_half*gap[32]).mean(),
                forecast_start=gap[0], peak_actual=before.max(), peak_fixed=fixed.max())


def units(file):
    df = pd.read_csv(file).sort_values(['district','side'])
    groups = [df[(df.width==2) & (df.steps==192)], df[df.steps==4608], df[df.width==48]]
    channels = [g[['dark','light']].to_numpy() for g in groups]
    bits = [np.stack([decode(r) for r in g.signal]) for g in groups]
    n = len(groups[0])
    assert n == 256
    for region, prices, sign in [('cheap_low',np.array([.2,32.]),1),
                                 ('cheap_high',np.array([32.,.2]),-1)]:
        cases = [career(channel, prices) for channel in channels]
        # Same earlier sensing procedure for all successors, replace just the first.
        future = cases[0][3]
        C = cases[0][4]
        free = career(channels[-1],prices,gain=np.ones(2))
        assert np.allclose(free[0],1) and np.allclose(free[2],0)
        for a, (mode,g,channel,case) in enumerate(zip(SCHOOLS,groups,channels,cases)):
            q,gap,loss,_,_ = case
            m,n0,_ = term(moments(channel, prices), *future)
            first = (m-2*n0+C)/16
            for i in range(n):
                j,which = divmod(i,2)
                side = 1-2*which
                rng = np.random.default_rng([SEED,j,110])
                signals = rng.integers(1024,size=(256,DATES))
                noise = np.random.default_rng([SEED,j,which,111]).random(signals.shape)
                stats = paths(bits[a][i], channel[i], q[i], gap[i], side, signals, noise, sign)
                assert not stats['opposite']
                yield dict(district=j, side=side, region=region, mode=mode,
                           held=g['test'].iloc[i], cost=loss[i], first=first[i],
                           keep=cases[0][2][i]-loss[i], now=cases[0][2][i]-first[i],
                           purchase=int(cases[0][2][i]-first[i]>.00005),
                           ability=abs(channel[i,1]-channel[i,0]),
                           gap=gap[i,0], **stats)


def compare(file):
    df = pd.read_csv(file)
    results = []

    def check(name,values,threshold,inside=False):
        val = np.asarray(values)
        assert len(val)==128
        m = val.mean()
        se = 0. if np.ptp(val) == 0 else val.std(ddof=1)/np.sqrt(len(val))
        width = t.ppf(1-.05/40,127)*se
        test = abs(m)+width < threshold if inside else m-width > threshold
        results.append(dict(name=name, result=m, se=se, lo=m-width, hi=m+width,
                            margin=threshold, rule='inside' if inside else 'greater',
                            clear='constant' if not se else 'yes' if test else 'no'))

    for key,sgn in [('cheap_low',1),('cheap_high',-1)]:
        r = df[df.region==key].groupby(['district','mode']).mean(numeric_only=True)
        brief,long,wide = [r.xs(name,level='mode') for name in SCHOOLS]
        if sgn==1:
            for label,small in [('brief',brief),('long',long)]:
                check('held advantage '+label,wide.held-small.held,.15)
        check(key+' vs brief',sgn*(wide.gap-brief.gap),.1 if sgn==1 else .08)
        check(key+' vs long',sgn*(wide.gap-long.gap),.05 if sgn==1 else .04)
        check(key+' vs blind',sgn*(wide.gap-1),.12 if sgn==1 else .09)
        check(key+' channel',wide.sim-wide.matched,.01,True)
        check(key+' lifetime',wide.keep,.00015)
        check(key+' immediate',wide.purchase,.75)
        check(key+' former tie',wide.pay,.6)
    assert len(results)<=20
    print(pd.DataFrame(results).to_string(index=False,float_format=lambda x:f"{x:.6f}"))
    print(df.groupby(['region','mode'])[['held','ability','gap','sim','matched','pay','keep','now','purchase','half','half_forecast']].mean().to_string())
    return pd.DataFrame(results)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("ears", type=Path)
    parser.add_argument("dest", type=Path)
    args = parser.parse_args()
    args.dest.mkdir(exist_ok=True)
    careers = args.dest/'careers.csv'
    pd.DataFrame(units(args.ears)).to_csv(careers,index=False,lineterminator='\n')
    compare(careers).to_csv(args.dest/'tests.csv',index=False,lineterminator='\n')
