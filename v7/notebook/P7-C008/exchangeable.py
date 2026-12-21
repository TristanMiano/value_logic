"""P7-C008 study 8. Population update reduced by the still interchangeable jobs."""
from itertools import product

import numpy as np
from scipy.stats import binom

from evidence import child

STEPS = {0,1,2,4,8,16,24,32,64,128,256}


def law(m, n, seed=None, count=0):
    """Return counts and joint probabilities. Except for the singled-out job,
    randomize identities of the voters and clients uniformly. In census mode
    every count is represented, with no deletion of rare events.
    """
    if seed is None:
        a,u,b,v = np.indices((2,m,2,n)).reshape(4,-1)
        p = .25 * binom.pmf(np.arange(m),m-1,.5)[u] * binom.pmf(np.arange(n),n-1,.5)[v]
    else:
        rng = np.random.default_rng(child(seed, 924, m, n))
        a,u,b,v = (rng.binomial(k,.5,count) for k in (1,m-1,1,n-1))
        p = np.full(count, 1./count)
    assert abs(p.sum()-1) < 1e-10
    # Frequencies in each of the four orbits of ordered jobs.
    f = np.stack([a,u/(m-1)],1)
    g = np.stack([b,v/(n-1)],1)
    y = f[:, :, None] * g[:, None, :]
    mask = np.column_stack([np.ones(len(p)),g,y.reshape(-1,4)])
    mult = np.outer([1,m-1],[1,n-1])
    return p, mask, mult, a, b, u, v


def estimate(w, message, t):
    p,z,mult,*_ = w
    yes = (p*message) @ z
    # Direct complement sum to avoid cancellation for a tiny cell.
    no = (p*(1-message)) @ z
    book = []
    for s in (-t,t):
        both = []
        for mass in [no,yes]:
            den = (.5-.5*s)*mass[0] + s*mass[1:3]
            num = (.5+.5*s)*mass[3:].reshape(2,2)
            # Differences of sums on logically impossible cells can be noisy.
            if s == -1:
                num[:] = 0
            both.append(np.divide(num, den, out=np.full((2,2),.25+.25*s),
                                  where=den>1e-14))
        book.append(both)
    return np.array(book)


def move(book, w, mess, t, tol=1e-12):
    """Best reassignment with a numerical tie rule per whole sum, not average."""
    p,z,mult,*_ = w
    cols = np.zeros((2,7))
    for (lo,hi),s in zip(book, [-t,t]):
        for k,value in enumerate((lo,hi)):
            den = ((.25+.25*s)**2-value**2)*mult
            cols[k,0] += (.5-.5*s)*den.sum()
            cols[k,1:3] += s*den.sum(0)
            cols[k,3:] += ((value-(.25+.25*s))*mult*(1+s)).ravel()
    advance = z @ (cols[1]-cols[0])
    candidate = np.where(abs(advance)<=tol, mess, advance>0)
    gain = 16 / mult[0].sum() * (
        p @ (z @ cols[0] + mess*advance))
    return candidate, gain


def initial(w, kind):
    p,z,mult,a,b,u,v = w
    m, n = mult[:, 0].sum(), mult[0].sum()
    return dict(job=a*b, fact=a, interest=b, mix=(n*(a+u)+m*(b+v)>m*n)*1)[kind]


def path(w, t, kind, steps=256, tol=1e-12, trace=False):
    p,z,mult,a,b,u,v = w
    mess = initial(w,kind)
    prev = -np.inf
    rec = []
    settled = steps+1
    orig = initial(w,'job')
    climate = initial(w,'mix')
    for k in range(steps+1):
        if k <= settled:
            book = estimate(w, mess, t)
            nxt, gain = move(book,w,mess,t,tol)
            ch = p @ abs(nxt-mess)
            assert gain >= prev - 1e-7
            prev = gain
            if np.array_equal(nxt,mess):
                settled = k
        if k in STEPS or k == steps or trace:
            rec.append(dict(step=k, score=gain, move=ch, prob=p @ mess,
                            job=1-p @ abs(mess-orig), fact=1-p @ abs(mess-a),
                            value=1-p @ abs(mess-b), mix=1-p @ abs(mess-climate)))
        mess = nxt
    return rec, settled


def verify():
    for m, n, t in product([3,4],[3,4,5],[0., .33, .6, .9, 1.]):
        w = law(m,n)
        p,z,mult,a,b,u,v = w
        ix = np.array(list(product(range(2),repeat=m+n)))
        # Literal clients on all 2**(m+n) panels.
        aa,bb = ix[:,:m],ix[:,m:]
        need = aa[:,:,None]*bb[:,None,:]
        code = aa[:,0]*bb[:,0]
        for rec in path(w,t,'job',steps=12,tol=1e-10,trace=True)[0]:
            cost = np.zeros((2,len(ix)))
            for s in (-t,t):
                freq = .5+(bb-.5)*s
                prior = .25*(1+s)
                for k in (0,1):
                    wt = freq*(code[:,None]==k)
                    den = wt.sum(0)
                    mu = np.divide((need*wt[:,None]).sum(0),den,
                                   out=np.full((m,n),prior),where=den>0)
                    cost[k] += ((((prior-need)**2-(mu-need)**2)*freq[:,None]).sum((1,2)))
            actual = 16./n * cost[code,np.arange(len(ix))].mean()
            assert abs(actual-rec['score']) < 1e-7
            delta = cost[1]-cost[0]
            code = np.where(abs(delta)<=1e-10,code,delta>0)
    print('Passed 390 literal population-update comparisons')


if __name__ == '__main__':
    verify()
