"""C010. Demand for one review and for the right to review again."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import binom
from academy import HOME, H, Q, P, table, grade

KEYS = np.arange(162000, 162512)
HORIZON = 16
RATE = .9
TARIFF = .09
PLANS = ('none','single','renew','full','direct')
GRID = np.arange(17)/16
TRIALS = 2048


def rng(key,*sub):
    return np.random.default_rng([key,*sub])


def solve(n,q=Q):
    # Fold by symmetry and combine identical rows above the fee cutoff.
    x = np.arange(1+n//2)*2/n
    j = np.searchsorted(x,H)
    m = np.minimum(x[:j+1]/H,1.)
    p = .5+.5*q*m[:,None]*(1-GRID)
    v = binom.pmf(np.arange(n+1),n,p[...,None])
    v[:,:,n//2+1:] += v[:,:,:n//2][:,:,::-1]
    M = v[:,:,n//2:].copy()
    np.testing.assert_allclose(M.sum(-1),1.,atol=1.e-11,rtol=0.)
    mean = q*m[:,None]*(1-GRID)
    np.testing.assert_allclose(M@(x*x),mean**2+(1.-mean**2)/n,atol=1.e-11,rtol=0.)
    opt = np.zeros_like(x)
    policies = [np.zeros_like(x)]
    rows = []
    for t in range(1,HORIZON+1):
        costs = GRID*TARIFF+M@(x*x*.25+RATE*opt)
        choice = GRID[costs.argmin(-1)]
        idx = np.minimum(np.arange(len(x)),j)
        policies.append(choice[idx])
        opt = costs.min(-1)[idx]
        if t in (1,2,4,8,16):
            rows.append(dict(n=n, q=q, horizon=t, best=choice[-1],
                             optimal=opt[-1], fullnow=costs[-1,-1], skipnow=costs[-1,0]))
    return np.stack(policies),rows


def returns(key,n,policies,q):
    # Official founder, then paired private exposure and a market for review.
    old = 2*rng(key,n,0).binomial(n,P)/n-1
    size = TRIALS*2
    pos = np.full((4,size),old)
    gross = np.zeros(size)
    cost = np.zeros_like(pos)
    count = np.zeros_like(pos)
    first = None
    for t in range(HORIZON):
        play = rng(key,n,10,t)
        fee = play.uniform(-1.,1.,size=size)
        first_wins = play.random(size)<(1+q)*.5
        gross += RATE**t * first_wins
        a = np.zeros_like(pos)
        a[3] = 1.
        if t==0:
            a[1:3] = 1.
        else:
            idx = (np.abs(pos[2])*n/2).astype(int)
            a[2] = policies[HORIZON-t,idx]
        u = np.clip(pos/H,-1.,1.)
        prob = .5+q*(1-a)*u*.5
        pos = rng(key,n,20,t).binomial(n,prob)*2/n-1
        if t==0:
            pos[2] = pos[1]
            first=pos.copy()
        count += a
        pays = ((pos>fee)!=(fee<0))*abs(fee)
        cost += RATE**t*(a*TARIFF+pays)
    net = np.vstack([gross-cost,gross[None]])
    assert np.all(net[-1]>=net[:-1])
    return net,first,pos,count


def run(out):
    orders,prices,plans = [],[],[]
    groups = {}
    qs = [rng(k,1).uniform(.56,.64) for k in KEYS]
    for n in (64,1024):
        policies,rows = solve(n)
        plans.extend(rows)
        all_metrics = []
        stats = []
        for key,q in zip(KEYS,qs):
            if key%128==0:
                print(n,key,flush=True)
            pay,first,last,count = returns(key,n,policies,q)
            # Assess each simulated private order on an unused continuation.
            ev = pay[:,TRIALS:].mean(1)
            item = {}
            for i,name in enumerate(PLANS[:4]):
                item[name+'_first'] = (abs(first[i,TRIALS:])<.1).mean()
                item[name+'_last'] = (abs(last[i,TRIALS:])<.1).mean()
                item[name+'_price'] = last[i,TRIALS:].mean()
                item[name+'_abs'] = abs(last[i,TRIALS:]).mean()
                item[name+'_fee'] = (last[i,TRIALS:]>.10).mean()
                item[name+'_cost'] = ev[4]-ev[i]
                item[name+'_review'] = count[i,TRIALS:].mean()
            stats.append(item)
            for m in (128,TRIALS):
                v = pay[:,:m].mean(1)
                earned = (ev[1]-ev[0]-.29,ev[2]-ev[1]-.215)
                first_bid,renew_bid = v[1]-v[0],v[2]-v[1]
                first_buy,renew_buy = first_bid>.29,renew_bid>.215
                all_metrics.append(dict(practice=m,single=first_bid,renew=renew_bid,
                                        first_buy=first_buy,renew_buy=renew_buy,
                                        earn1=first_buy*earned[0],earn2=renew_buy*earned[1],
                                        all1=earned[0],all2=earned[1],
                                        vs_full=v[2]-v[3],vs_direct=v[4]-v[2],
                                        neutral=item['renew_last']-item['single_last']))
        for i,name in enumerate(PLANS[:4]):
            cols = [k for k in stats[0] if k.startswith(name+'_')]
            orders.append(dict(n=n,plan=name,
                               **{k[len(name)+1:]:np.mean([row[k] for row in stats])
                                  for k in cols}))
        for m in (128,TRIALS):
            part = [z for z in all_metrics if z['practice']==m]
            d = {k:np.array([p[k] for p in part],float) for k in part[0] if k!='practice'}
            prices.append(dict(n=n, practice=m, **{k:v.mean() for k,v in d.items()}))
            groups[n,m] = d
    table(out,'menus',prices)
    table(out,'renewal',orders)
    table(out,'policy',plans)
    small,big = (groups[n,TRIALS] for n in (64,1024))
    tests = []
    def ask(label,y,b,exact=False):
        tests.append((label,y,'>',b,exact))
    ask('initial_bid',big['single']-small['single'],.11)
    ask('renewal_bid',small['renew']-big['renew'],.035)
    ask('single',big['first_buy']-small['first_buy'],.55)
    ask('renewal',small['renew_buy']-big['renew_buy'],.24)
    both = (1.-small['first_buy'])*small['renew_buy']*big['first_buy']*(1.-big['renew_buy'])
    ask('both',both,.50,True)
    ask('full64',small['vs_full'],.30)
    ask('full1024',big['vs_full'],.40)
    ask('cheap',big['vs_direct'],.10)
    ask('last1024',big['neutral'],.55)
    ask('last64',small['neutral'],.25)
    grade(out,'renew_tests',tests,KEYS)


if __name__=='__main__':
    run(Path(sys.argv[1]) if len(sys.argv)>1 else HOME)
