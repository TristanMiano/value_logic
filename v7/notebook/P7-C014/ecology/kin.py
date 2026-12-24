"""Forecast what still matters after the last rival. Codex (GPT-6), P7-C014."""
from pathlib import Path
import sys

import numba as nb
import numpy as np
import field as f


REPS = 256
N = f.N
RATES = np.array([0,.25,.60])
RELEASE = np.array([0,8,32,128,512])
NAMES = ('blind','copy','center','linear','known','cheaper','oracle')


def world(i):
    seed = np.random.SeedSequence([140276,i])
    rng = np.random.default_rng(seed)
    pay = f.prize(rng.uniform(.61,.73),rng.uniform(.52,.59))
    pi = rng.permutation(3)
    pay = pay[np.ix_(pi,pi)]
    s = rng.uniform(-.5,.8)
    shifts = 2*np.pi*np.arange(3)/3
    u = .075*np.cos(rng.uniform(0,2*np.pi)+shifts)
    v = .035*np.cos(rng.uniform(0,2*np.pi)+shifts)
    seeds = seed.spawn(1)[0].generate_state(7)
    return pay,s,u,v,seeds


def ideal(pay,s,u,v):
    m = pay[f.IDX,f.NEXT]
    gamma = (1-s)*m.mean()
    e = m-gamma+f.D.T@v
    d = f.D.T@u
    return np.stack([np.linalg.solve(np.eye(3)-(1-r)*gamma*f.J,r*d+(1-r)*e)
                     for r in RATES])


def forecast(b, gamma, solo):
    def reduced(i):
        r = RATES[i]
        x = (b[i]-(1-r)*b[0])/r
        y = ((1-r)/r)*(f.J@(b[i]-b[0]))
        return x,y
    c,d = reduced(1)
    a,q = reduced(2)
    den = (d-q)@(d-q)
    inferred = (c-a)@(d-q)/den if den>1e-24 else 0.
    est = np.clip(inferred,-.25,.25)
    def proj(y):
        return y-np.mean(y)
    preds = np.stack([proj(a-est*q),b[-1],proj(b[-1]),proj(a),
                      proj(a-gamma*q),np.zeros(3),solo])
    return np.clip(preds,-.50,.50),est,inferred


def direct(b, rivals,s,r,pay,u,v,a=None):
    """Literal expectation, including terms constant across genotypes."""
    if a is None:
        a = np.zeros(3)
    x,y = f.composition(b),f.composition(rivals)
    w = v-u
    vs = f.net(b,rivals,s,pay)+x@u+(x-y)@w+y@a
    clone = f.net(b,b,s,pay)+x@(u+a)
    return (1-r)*vs+r*clone


@nb.njit
def evolve(seed, m, s, u, v, r, start, steps, snapshots):
    np.random.seed(seed)
    genes = start.copy()
    nxt = np.empty_like(genes)
    weights = np.empty(N)
    obs = np.empty((len(snapshots),4))
    avg = np.zeros(3)
    # Sum all absolute, positional and prize effects before selection.
    # Drop only the opponent's additive term common to all log weights.
    personal = v*(1-r)+u*r
    mark = 0
    for t in range(steps+1):
        a,b,c,d = 0.,0.,0.,0.
        for i in range(N):
            x,y,z = genes[i]
            a += x
            b += y
            c += z
            d += x*x+y*y+z*z
        a,b,c = a/N,b/N,c/N
        if t>steps-256:
            avg[0] += a/256
            avg[1] += b/256
            avg[2] += c/256
        if t == snapshots[mark]:
            obs[mark,0],obs[mark,1],obs[mark,2] = a,b,c
            obs[mark,3] = (d/N-a*a-b*b-c*c)/3
            mark += 1
        if t==steps:
            break
        q0,q1,q2 = (1+a-c)/3,(1+b-a)/3,(1+c-b)/3
        r0,r1,r2 = m[0]*q1-m[2]*q2,m[1]*q2-m[0]*q0,m[2]*q0-m[1]*q1
        total = 0.
        for i in range(N):
            x,y,z = genes[i]
            p0,p1,p2 = (1+x-z)/3,(1+y-x)/3,(1+z-y)/3
            base = p0*personal[0]+p1*personal[1]+p2*personal[2]
            same = ((x-a)*m[0]+(y-b)*m[1]+(z-c)*m[2])/3
            independent = p0*r0+p1*r1+p2*r2
            fee = (x*x+y*y+z*z)/6
            score = base-fee+(1-r)*(s*same+(1-s)*independent)
            total += np.exp(90*score)
            weights[i] = total
        for i in range(N):
            j = np.searchsorted(weights,np.random.random()*total,side='right')
            for k in range(3):
                nxt[i,k] = min(.45,max(-.45,genes[j,k]+.006*np.random.randn()))
        genes,nxt = nxt,genes
    return genes,avg,obs


@nb.njit(parallel=True)
def simulate(ms,s,us,vs,seeds):
    reps = len(ms)
    prices = np.empty((reps,2,2,3,3))
    observed = np.empty((reps,2,len(RELEASE),4))
    for i in nb.prange(reps):
        zero = np.zeros((N,3))
        generation = np.array([768])
        common,avg,last = evolve(seeds[i,0],ms[i],s[i],us[i],vs[i],0.,
                                 zero,768,generation)
        for k in range(2):
            u = us[i]*(1-2*k)
            prices[i,k,0,0] = avg
            prices[i,k,1,0] = last[0,:3]
            for j in (1,2):
                _,av,seen = evolve(seeds[i,1+2*k+j-1],ms[i],s[i],u,vs[i],RATES[j],
                                   zero,768,generation)
                prices[i,k,0,j] = av
                prices[i,k,1,j] = seen[0,:3]
            # Without rivals the only benefit is u, minus the same surcharge.
            _,_,seen = evolve(seeds[i,5+k],ms[i],s[i],u,vs[i],1.,common,512,RELEASE)
            observed[i,k] = seen
    return prices,observed


def run(dest,jobs):
    dest.mkdir(parents=True,exist_ok=True)
    nb.set_num_threads(jobs)
    pay,s,us,vs,seeds = (np.stack(x) for x in zip(*(world(i) for i in range(REPS))))
    ms = pay[:,f.IDX,f.NEXT]
    assert len(np.unique(seeds))==seeds.size
    prices,observed = simulate(ms,s,us,vs,seeds)
    rows = []
    hist = []
    params = []
    for i in range(REPS):
        for j in (0,1):
            u = us[i]*(1-2*j)
            d = f.D.T@u
            gamma = (1-s[i])*np.mean(ms[i])
            norm = np.mean(d*d)
            stable = ideal(pay[i],s[i],u,vs[i])
            assert np.max(abs(stable))<.45
            exact = forecast(stable,gamma,d)[0][0]
            np.testing.assert_allclose(d,exact,atol=1.e-10)
            rel = observed[i,j,:,:3]
            gains = 1-np.mean((rel-d)**2,axis=1)/norm
            actual = gains-observed[i,j,:,3]/norm
            params.append([i,j,s[i],*ms[i],*d,*prices[i,j,0].ravel(),np.max(abs(stable))])
            for w in (0,1):
                preds,est,raw = forecast(prices[i,j,w],gamma,d)
                gain = 1-np.mean((preds-d)**2,axis=1)/norm
                err = np.sqrt(np.mean((preds[0]-rel)**2,axis=1))
                rows.append([*gain,abs(gamma-est),err[-1],abs(gamma-raw),est,gamma])
                if w==0:
                    hist.append(np.stack([gains,actual,err]))
    arr = np.array(rows).reshape(REPS,2,2,-1)
    Y = arr.mean(axis=1)
    Z = np.stack(hist).reshape(REPS,2,3,len(RELEASE)).mean(axis=1)
    gap = np.sqrt(np.mean((observed[:,0,:,:3]-observed[:,1,:,:3])**2,axis=-1))
    series = [Y[:,0,0],Y[:,0,0]-Y[:,0,1],Y[:,0,0]-Y[:,0,3],Y[:,0,4]-Y[:,0,0],
              Y[:,0,7],Y[:,0,0]-Y[:,1,0],Z[:,0,1],Z[:,0,3],Y[:,0,8],gap[:,-1]]
    names = 'blind naive linear known gamma window early late distance divergence'.split()
    margins = [('>',.95),('>',.12),('>',.003),('<',.01),('<',.1),('>',.01),
               ('<',.50),('>',.90),('<',.025),('>',.15)]
    f.contrasts(dest,names,series,margins)
    f.write(dest/'views.csv',['census',*NAMES,'err_gamma','error512','raw_err_gamma'],
            ([label,*row[:10]] for label,row in zip(['window','last'],Y.mean(axis=0))))
    f.write(dest/'release.csv','date mean_bid_gain mean_individual_gain error divergence'.split(),
            ([t,*Z.mean(axis=0)[:,k],gap[:,k].mean()] for k,t in enumerate(RELEASE)))
    f.write(dest/'world.csv',['block','side','s','AB','BC','CA','dAB','dBC','dCA',
            *[f'{n}{k}' for n in ('zero','low','high') for k in ('AB','BC','CA')],
            'ideal_max'],params)


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 3)
