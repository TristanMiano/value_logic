"""Directly evaluate schools who learn to set their own language. Run python school.py DEST."""
from pathlib import Path
from itertools import combinations_with_replacement
import sys
import numpy as np
from scipy.stats import t

import solve

J = 384
K = 32
M = 4
C = .25/K
SIZES = np.arange(1,K+1)
SPLITS = sorted(a for k in range(1,M+1)
                for a in combinations_with_replacement(range(1,K+1),k) if sum(a)==K)
SPLITS.sort(key=len)
SIZE = np.array([s+(0,)*(M-len(s)) for s in SPLITS])
CAP = np.cumsum(SIZE,axis=1)
POS = np.stack([(SIZES[None,:]>r[:,None]).sum(0) for r in CAP])
TABLE = np.take_along_axis(SIZE,POS,axis=1)
OPT = [(2,2,2,26),(1,1,1,29)]
N = [16,128,4096]
TH = [1.,.1]
NAMES = ('ordered forecast optimal pairs singles residual size blind blind_loss blind_book '
         'coverage free_cells truth cash mandatory free_record free_all '
         'given_gain pre_probability actual_skip custom custom_cover balanced').split()
AGREE = 'same_type same_people both neither exactly_one same_partition'.split()


def records(n=J,seed=140105):
    out = []
    for j in range(2*n):
        g = np.random.default_rng([seed,j])
        x = g.integers(0,K,N[-1])
        y = g.uniform(-1,1,(2,N[-1]))
        tie = g.permutation(K)
        out.append((x,y,tie))
    return [np.stack(v) for v in zip(*out)]


def utility(bid,x):
    return bid*(x-bid/2)


def stats(a,b,truea,trueb,flat):
    # shape schools x 1, return terms per m
    p = SIZES/K
    blind = ((a*(K-1)+b)/K).clip(0.,1.)
    live = a.clip(0.,1.)
    group = a+(b-a)/SIZES
    matched = group.clip(0.,1.)
    av = (a*(K-1)+b)/K
    z = ((1-p)*utility(live,a)+p*utility(matched,group)-utility(blind,av))
    z = np.maximum(0.,z)
    pay = np.minimum(.5,np.maximum(z,C))
    freq = (z>C+1e-14).astype(float) if flat else (pay-C)/(.5-C)
    price = C if flat else (pay+C)/2
    assume = np.maximum(0.,freq*(z-price))
    neutral = utility(blind,.5)
    actual = ((1-p)*utility(live,truea)+p*utility(matched,truea+(trueb-truea)/SIZES)
              -neutral)
    gain = freq*(actual-price)
    return assume,gain,freq,matched,actual,blind


def select(count,tie,benefits):
    # Choose sizes in sorted probability order, treating roundoff ties as equal.
    ids = np.arange(len(count))[:,None]
    order = np.argsort(-count*(K+1)+tie,axis=1)
    weights = count[ids,order].astype(float)
    weights /= weights.sum(1,keepdims=True)
    cumulative = np.c_[np.zeros(len(ids)),weights.cumsum(1)]
    best = np.empty(len(ids),dtype=int)
    for i in range(0,len(ids),256):
        mass = np.diff(cumulative[i:i+256,np.c_[np.zeros(len(CAP),int),CAP]],axis=-1)
        worth = np.sum(mass*benefits[i:i+256,SIZE-1],axis=2)
        best[i:i+256] = np.argmax(worth.round(13),axis=1)
    idx = np.argsort(order,axis=1)
    return best,TABLE[best][ids,idx],POS[best][ids,idx],count/count.sum(1,keepdims=True)


def market(flat,theta,data,num):
    x,y,tie = data
    count = np.stack([np.bincount(h,minlength=K) for h in x[:,:num]])
    truea,trueb = .5+1.5*theta/(K-1),.5-1.5*theta
    a,b = np.mean(y[:,:,:num],axis=2).T
    a = (truea+a)[:,None]
    b = (trueb+b)[:,None]
    oracle = OPT[0 if flat else 1]
    full = solve.gains(K)
    z = sum(m*solve.pay(full[m],C,flat) for m in oracle)/K
    D = z*.60
    assume,gain,freq,match,day,blind = stats(a,b,truea,trueb,flat)
    best,sizes,labels,mass = select(count,tie,assume)
    ids = np.arange(len(best))[:,None]
    gather = lambda u:u[ids,sizes-1]
    forecast = (mass*gather(assume)).sum(1)
    take = forecast>D
    truth = gather(gain).mean(1)
    cash = take*(truth-D)
    raw = (blind>.20)
    paid = gather(freq)>0
    skip = gather(match)<=.20
    cover = take[:,None]&paid&skip&raw
    custom = (assume[:,0]>D)
    custom_cover = custom&(freq[:,0]>0)&(match[:,0]<=.20)&raw[:,0]
    balanced = ((assume[:,K//M-1]>D)*(gain[:,K//M-1]-D))
    # cash is relative to the *estimated* blind bid. The fully informed
    # upper bound applies after crediting any error in that baseline.
    assert np.all(cash-.5*(blind[:,0]-.5)**2<=z-D+1e-8)
    obs = [take,forecast,best==SPLITS.index(oracle),
           (SIZE[best]==2).sum(1),(SIZE[best]==1).sum(1),
           SIZE[best].max(1),(SIZE[best]>0).sum(1),
           blind[:,0],.5*(blind[:,0]-.5)**2,raw[:,0],cover.mean(1),skip.mean(1),
           truth,cash,truth-D,np.where(forecast>1e-14,truth,0.),gather(day).mean(1),
           (gather(day).mean(1)-D),take*gather(freq).mean(1),
           take*(skip*gather(freq)).mean(1),
           custom*(gain[:,0]-D),custom_cover,balanced]
    assert len(obs)==len(NAMES)
    u = np.stack(obs,axis=1)
    n = len(best)//2
    left,right = cover[::2],cover[1::2]
    other = [(best[::2]==best[1::2]),(left==right).all(1),
             (left&right).mean(1),(~(left|right)).mean(1),(left!=right).mean(1)]
    mat = labels[:,:,None]==labels[:,None,:]
    other.append((mat[::2]==mat[1::2]).all((1,2)))
    both = np.stack(other,axis=1)
    return np.concatenate([u.reshape(n,2,-1).mean(1),both],axis=1),z,D


def forecasts(vals):
    def g(name,num=4096,flat=True,theta=1.):
        return vals[flat,theta,num][:,(NAMES+AGREE).index(name)]
    return [
        ('constant type',g('optimal'),.70),
        ('uniform type',g('optimal',flat=False),.72),
        ('same type',g('same_type'),.60),
        ('both constant',-g('both'),-.06),
        ('both uniform',-g('both',flat=False),-.025),
        ('difference',g('coverage')-g('coverage',flat=False),.06),
        ('experience',g('cash')-g('cash',16),.0004),
        ('net',g('cash',flat=False),0.),
        ('register',.5*(g('ordered')+g('ordered',flat=False)),.85),
        ('adapt',g('custom')-g('cash'),.005),
        ('false',g('ordered',16,theta=.1)-g('ordered',theta=.1),.10),
        ('custom',np.minimum(*[g('custom_cover',flat=f)-g('coverage',flat=f)
                               for f in (True,False)]),.70)]


def main(dest):
    dest.mkdir(parents=True,exist_ok=True)
    data = records()
    rows = []
    vals = {}
    for flat in True,False:
        for theta in TH:
            for num in N:
                x,z,d = market(flat,theta,data,num)
                vals[flat,theta,num] = x
                rows.append(['constant' if flat else 'uniform',theta,num,z,d,*x.mean(0)])
    solve.csvfile(dest/'schools.csv',
                  'law theta records benchmark charge '+' '.join(NAMES+AGREE),rows)
    tests = forecasts(vals)
    rows = []
    for name,a,threshold in tests:
        mu = a.mean()
        rad = t.isf(.025/len(tests),J-1)*a.std(ddof=1)/np.sqrt(J)
        ok = mu-rad>threshold
        rows.append([name,mu,mu-rad,mu+rad,threshold,int(ok)])
        print(name,*[round(z,7) for z in [mu,mu-rad,mu+rad]],int(ok))
    solve.csvfile(dest/'cases.csv','district '+' '.join(n.replace(' ','_') for n,*_ in tests),
                  [[i,*[v[i] for _,v,_ in tests]] for i in range(J)])
    solve.csvfile(dest/'criteria.csv','contrast mean lower upper threshold pass',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
