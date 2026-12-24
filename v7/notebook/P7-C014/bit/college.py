"""P7-C014. Learn an amendment practice and vote on retaining the right."""
from pathlib import Path
import sys
import numpy as np
from numba import njit, prange, set_num_threads
from market import F, B, SIG, BET, A, W, C, ALPHA, DISC, FLIP, evaluate, save

L, E = .94, .10
Q = SIG * L / (SIG + C)
M = (L + A*A)*W*SIG/(A*(1-DISC)*BET)
VQ = Q*Q/(2*SIG)
DATES = [1, 128, 256, 512, 513, 520, 576, 640, 768]


@njit
def stream(s, p, yes, dues, seed, samples):
    """Same shocks in the two careers. Evaluate after future exits too."""
    np.random.seed(seed)
    total = 0.
    for _ in range(samples):
        i, j = s, 1-s  # post-choice, before errors
        x, y = 0., B
        in1, in2 = True, True
        gain = -2*B*B
        disc = DISC
        while np.random.random() < ALPHA:
            error = int(np.random.random() < E)
            i ^= error
            j ^= error
            in1 = in1 and yes[i]
            in2 = in2 and yes[j]
            t = np.random.random()
            a = int(t < (p[i] if in1 else Q))
            b = int(t < (p[j] if in2 else Q))
            gain += disc * ((x - M)**2 - (y - M)**2 + dues*F*(int(in1)-int(in2)))
            x += a*B
            y += b*B
            i ^= a
            j ^= b
            gain += disc * (x**2 - y**2 + (a-b)*(B*B+t*F))
            disc *= DISC
        total += gain + 2*disc*(x*x-y*y)/(1-DISC)
    return total/(samples*F)


@njit
def ballots(p, yes, dues):
    # Frozen future practice can continue only while all encountered votes pass.
    # Rows where it terminates have known continuations independent of this system.
    g0, g1 = E+(1-2*E)*p[0], E+(1-2*E)*p[1]
    a = 1-BET*(1-g0) if yes[0] else 1.
    b = -BET*g0 if yes[0] else 0.
    c = -BET*g1 if yes[1] else 0.
    d = 1-BET*(1-g1) if yes[1] else 1.
    det = a*d - b*c
    x = p[0] if yes[0] else Q/SIG
    y = p[1] if yes[1] else Q/SIG
    n0, n1 = (d*x-b*y)/det, (a*y-c*x)/det
    h0 = L-C*(E*n0+(1-E)*n1)
    h1 = L-C*(E*n1+(1-E)*n0)
    x = (h0-p[0]/2)*p[0]-dues if yes[0] else VQ
    y = (h1-p[1]/2)*p[1]-dues if yes[1] else VQ
    v0, v1 = (d*x-b*y)/det, (a*y-c*x)/det
    b0 = h0+BET*(1-2*E)*(v1-v0)
    b1 = h1+BET*(1-2*E)*(v0-v1)
    best0 = min(1., max(0., b0))
    best1 = min(1., max(0., b1))
    w0 = BET*((1-E)*v0+E*v1) + best0*(b0-best0/2)-dues-VQ
    w1 = BET*((1-E)*v1+E*v0) + best1*(b1-best1/2)-dues-VQ
    return w0, w1, b0, b1


@njit
def observed(p, seed, trials):
    np.random.seed(seed)
    count = 0
    for _ in range(trials):
        count += np.random.random() < p
    return count / trials


@njit(parallel=True)
def educate(seeds, trials, dues, shelter, signed, smooth):
    schools, epochs = seeds.shape[:2]
    path = np.empty((schools, epochs, 2))
    votes = np.empty_like(path)
    for k in prange(schools):
        estimate = np.full(2, .15)
        yes = np.ones(2, dtype=np.bool_)
        p, phat = np.empty(2), np.empty(2)
        for t in range(epochs):
            for i in range(2):
                if t == 512 or (t > 512 and smooth):
                    p[i] = path[k,t-128:t,i].mean()
                else:
                    p[i] = min(1., max(0., estimate[i]))
                phat[i] = observed(p[i], seeds[k, t, 2+i], trials)
            w0, w1, _, _ = ballots(phat, yes, dues)
            votes[k,t,0] = w0
            votes[k,t,1] = w1
            for i in range(2):
                bid = stream(i, p, yes, dues, seeds[k, t, i], 192)
                target = bid if signed else min(1., max(0., bid))
                estimate[i] += .12 * (target-estimate[i])
                path[k,t,i] = min(1., max(0., estimate[i]))
            yes[0] = (t < 512 and shelter) or w0 > 0
            yes[1] = (t < 512 and shelter) or w1 > 0
    return path, votes


def report(paths, votes, trials, name, dues):
    for k, (path, offers) in enumerate(zip(paths, votes)):
        public = (offers > 0).all(axis=1)
        totals = [public[:512].sum(), public[512:].sum(), np.count_nonzero(np.diff(public[512:]))]
        for t in DATES:
            p = path[max(0,t-128):t].mean(axis=0)
            v, _, _ = evaluate(p, L, E, FLIP)
            margin = min(v) - VQ - dues/SIG
            pay0, pay1 = offers[t-1]
            yield dict(condition=name, sample=trials, school=k, date=t, p0=p[0], p1=p[1],
                       yes0=int(pay0 > 0), yes1=int(pay1 > 0), unanimous_value=margin,
                       early_support=totals[0], late_support=totals[1], switches=totals[2])


def panel():
    seeds = np.random.default_rng(14737).integers(2**32, size=(128,768,4), dtype=np.uint32)
    for sample in [256,16384]:
        for name, shelter, signed, smooth, fee in [
                ('shelter', True, True, False, .003),
                ('open', False, True, False, .003),
                ('smooth', True, True, True, .003),
                ('actions', True, False, False, .003),
                ('expensive', True, True, False, .010)]:
            print(name, sample, flush=True)
            paths, votes = educate(seeds, sample, fee, shelter, signed, smooth)
            yield from report(paths, votes, sample, name, fee)


def summary(file):
    import pandas as pd
    d = pd.read_csv(file)
    d['pass'] = d.yes0*d.yes1
    d['justified'] = (d.unanimous_value > 0).astype(int)
    d['both'] = d['pass']*d.justified
    d['gap'] = (d.p0-d.p1).abs()
    for name, g in d.groupby(['sample', 'condition'], sort=False):
        final = g[g.date == 768]
        print(name, g.groupby('date')['pass'].sum().to_list(),
              g.groupby('date')['justified'].sum().to_list(),
              final.both.sum(), 'means', final[['gap', 'late_support', 'switches']].mean().round(4).to_list())


if __name__ == '__main__':
    set_num_threads(int(sys.argv[2]) if len(sys.argv) > 2 else 8)
    file = Path(sys.argv[1])
    save(file, panel())
    summary(file)
