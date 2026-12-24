"""Shared fields. P7-C014, Codex (GPT-6).
Run python field.py DEST [3] in this directory. Requirements in README.
"""
from pathlib import Path
import csv
import sys

import numba as nb
import numpy as np
from scipy.stats import t as student


def prize(p=.70, q=.55, linear=False):
    crops = [{3: 1.0}, {2: p, 5: 1-p}, {4: q, 1: 1-q}]
    def diff(a, b):
        return (a-b)/10 if linear else ((a>b) - (a<b)) / 2
    return np.array([[sum(ua * ub * diff(a,b) for a,ua in x.items() for b,ub in y.items())
                      for y in crops] for x in crops])


M = prize()
LINEAR = prize(linear=True)
IDX = np.arange(3)
NEXT = (IDX+1)%3
D = np.eye(3)[:,IDX] - np.eye(3)[:,NEXT]
J = np.array([[0,1,-1],[-1,0,1],[1,-1,0]], float)
SCHEDULE = (0, .25, .40, .55, .60, .70, .85, 1.)
STEPS = np.array([0,8,32,128,384,768])
N = 128
BLOCKS = 256
FIELDS = 'AB BC CA unrestricted cycle price_loss gain_over_center net_prize'.split()


def equilibrium(s, M=M):
    m = M[IDX,NEXT]
    return np.linalg.solve(np.eye(3)-(1-s)*sum(m)*J/3, m-(1-s)*np.mean(m))


def composition(b):
    return (1 + np.asarray(b) @ D.T) / 3


def prices(s, y, M=M):
    return s*M[IDX,NEXT] + (1-s) * D.T @ M @ y


def net(b, opp, s, M=M):
    """Net expected prize relative to 1/2. No architecture expense."""
    x, y = composition(b), composition(opp)
    return ((1-s)*(x @ M @ y) + s*((b-opp) @ M[IDX,NEXT])/3
            - (b*b).mean(axis=-1)/2)


def write(path, names, data):
    with path.open('w', newline='', encoding='utf8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(names)
        for row in data:
            w.writerow([f'{x:.8f}' if isinstance(x,(float,np.floating)) else x for x in row])


def contrasts(dest, names, series, margins):
    data = np.stack(series,axis=-1)
    n,k = data.shape
    write(dest/'blocks.csv', ['block',*names], ([i,*row] for i,row in enumerate(data)))
    means = data.mean(axis=0)
    half = student.ppf(1-.05/(2*k),n-1)*data.std(axis=0,ddof=1)/np.sqrt(n)
    low,high = means-half,means+half
    out = []
    for i,(direction,target) in enumerate(margins):
        hit = low[i]>target if direction=='>' else high[i]<target
        out.append([names[i],means[i],low[i],high[i],direction,target,int(hit)])
    write(dest/'tests.csv', 'claim mean low high direction margin clear'.split(),out)
    for row in out:
        print(row[0], *[round(y,6) for y in row[1:4]], row[4], row[5], row[6])


@nb.njit
def colony(seed, s, k, forced, neutral, founder, pay, census):
    """One independent population. Full rival law, random inheritance."""
    np.random.seed(seed)
    genes = np.empty((N,3))
    mode = np.full(N, forced)
    for i in range(N):
        genes[i,0] = genes[i,1] = .12*founder
        genes[i,2] = -.24*founder
    nxt = np.empty_like(genes)
    mode_next = np.empty_like(mode)
    b = np.empty_like(genes)
    weights = np.empty(N)
    report = np.zeros((len(census),8))
    m = np.array((pay[0,1],pay[1,2],pay[2,0]))
    mark = 0
    for generation in range(census[-1]+1):
        v0 = v1 = v2 = 0.
        for i in range(N):
            offset = 0. if mode[i] else (genes[i,0]+genes[i,1]+genes[i,2])/3
            b[i,0] = genes[i,0]-offset
            b[i,1] = genes[i,1]-offset
            b[i,2] = genes[i,2]-offset
            v0 += b[i,0]
            v1 += b[i,1]
            v2 += b[i,2]
        v0 /= N
        v1 /= N
        v2 /= N
        q0,q1,q2 = (1+v0-v2)/3, (1+v1-v0)/3, (1+v2-v1)/3
        r0,r1,r2 = m[0]*q1-m[2]*q2, m[1]*q2-m[0]*q0, m[2]*q0-m[1]*q1
        t0,t1,t2 = (s*m[0]+(1-s)*(r0-r1), s*m[1]+(1-s)*(r1-r2),
                    s*m[2]+(1-s)*(r2-r0))
        total = 0.
        for i in range(N):
            b0,b1,b2 = b[i,0],b[i,1],b[i,2]
            common = ((b0-v0)*m[0]+(b1-v1)*m[1]+(b2-v2)*m[2])/3
            other = ((1+b0-b2)*r0+(1+b1-b0)*r1+(1+b2-b1)*r2)/3
            fee = (b0*b0+b1*b1+b2*b2)/6
            reward = s*common+(1-s)*other-fee-k*mode[i]
            total += 1. if neutral else np.exp(90*reward)
            weights[i] = total
            if generation==census[mark]:
                report[mark,3] += mode[i]
                if min(b0,b1,b2)>0 or max(b0,b1,b2)<0:
                    report[mark,4] += 1
                loss = ((b0-t0)**2+(b1-t1)**2+(b2-t2)**2)/6
                report[mark,5] += loss
                mean = (b0+b1+b2)/3
                report[mark,6] += (mean*(t0+t1+t2))/3 - .5*mean**2
                report[mark,7] += .5+reward
        if generation==census[mark]:
            report[mark,0] = v0*N
            report[mark,1] = v1*N
            report[mark,2] = v2*N
            mark += 1
            if mark==len(census):
                break
        for i in range(N):
            parent = np.searchsorted(weights,np.random.random()*total,side='right')
            flip = np.random.random()<.01
            mode_next[i] = forced or (mode[parent]!=flip)
            for j in range(3):
                nxt[i,j] = min(.36,max(-.36,genes[parent,j]+.006*np.random.randn()))
        genes,nxt = nxt,genes
        mode,mode_next = mode_next,mode
    return report/N


@nb.njit(parallel=True)
def panel(seeds,s,k,forced,neutral,pay,census):
    result = np.empty((len(seeds),2,len(census),8))
    for i in nb.prange(len(seeds)):
        for f in range(2):
            result[i,f] = colony(seeds[i,f],s,k,forced,neutral,2*f-1,pay,census)
    return result


def run(dest, jobs):
    dest.mkdir(parents=True,exist_ok=True)
    nb.set_num_threads(jobs)
    # Share streams across habitats within each founder only.
    seeds = np.array([np.random.SeedSequence([140271,i]).generate_state(2)
                      for i in range(BLOCKS)])
    assert len(np.unique(seeds)) == seeds.size
    results = {}
    hist = []
    params = [('F',s,0,True,False,M) for s in SCHEDULE]
    params += [('V',s,.0025,False,False,M) for s in SCHEDULE]
    params += [('dear',1,.009,False,False,M),('free',1,0,False,False,M),
               ('add',1,.0025,False,False,LINEAR),('drift',1,.0025,False,True,M)]
    for label,s,k,forced,neutral,pay in params:
        out = panel(seeds,s,k,forced,neutral,pay,STEPS)
        results[label,s] = out[:,:,-1]
        for t,means in zip(STEPS,out.mean(axis=(0,1))):
            hist.append([label,s,k,t,*means])
        print(label,s,'share unrestricted',round(hist[-1][7],3),flush=True)
    write(dest/'trajectory.csv',['label','s','cost','generation',*FIELDS],hist)
    write(dest/'analytic.csv',['s','AB','BC','CA','access_premium'],
          ([s,*equilibrium(s),s*s*sum(M[IDX,NEXT])**2/18] for s in SCHEDULE))
    def rmse(delta):
        return np.sqrt(np.mean(delta**2,axis=-1))
    def distance(z):
        return rmse(z[:,1,:3]-z[:,0,:3])
    def col(label,s,i):
        return results[label,s][:,:,i].mean(axis=-1)
    def freq(s=1,label='V'):
        return col(label,s,3)
    forced = np.stack([results['F',s] for s in SCHEDULE])
    predicted = np.array([equilibrium(s) for s in SCHEDULE])
    errs = rmse(forced[:,:,:,:3]-predicted[:,None,None,:])
    s_hat = forced[:,:,:,:3].sum(axis=-1) / M[IDX,NEXT].sum()
    names = 'forecast founders exposure cycle gain switch near price additive drift'.split()
    series = [errs.mean(axis=(0,2)), distance_across(forced,distance),
              np.abs(s_hat-np.array(SCHEDULE)[:,None,None]).mean(axis=(0,2)),
              col('F',1,4)-col('F',0,4), col('F',1,6), freq(.85)-freq(.40),
              freq(.70)-freq(.55), freq()-freq(1,'dear'), freq()-freq(1,'add'),
              distance(results['drift',1])-distance(results['V',1])]
    contrasts(dest,names,series,[('<',.03),('<',.04),('<',.10),('>',.65),('>',.006),
                                 ('>',.65),('>',.30),('>',.75),('>',.75),('>',.18)])


def distance_across(panel_results, metric):
    return np.stack([metric(z) for z in panel_results]).mean(axis=0)


if __name__ == '__main__':
    run(Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv)>2 else 3)
