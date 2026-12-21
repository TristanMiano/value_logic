"""P7-C008. Nested choices with a learned review. All weights and fees are environment parameters."""
import sys
from pathlib import Path

import numpy as np
from evidence import child, grade, save_means, stamp, table

STAKES = np.array([0., .1, .2, .3, .4, .45, .5, .55, .57, .58, .6, .65, .7, .75, .8, .9, 1.])
STARTS = np.array([.15, .65, .75, .8, .825, .85, .9, .95])
RATES = np.linspace(0, 1, 21)
FORCED = .025


def gross(a, x, q):
    return a * x + (1 - a) * q


def fit(seed, public, trials=4096, warm=36, adjust=48):
    # Independent seed within each block. All operations act on batches of separate societies.
    rng = np.random.default_rng(child(seed, 5, int(public)))
    regime, val = np.meshgrid([0, 1], STAKES if public else STARTS, indexing='ij')
    open_file = regime.reshape(-1, 1)
    tag = val.reshape(-1, 1)
    s = RATES[None, :] if public else np.array([[0., 1.]])
    a, price = (tag, .09) if public else (.5 * np.ones_like(tag), .24)
    shape = (len(tag), s.size)
    q = np.full(shape if public else tag.shape, .5)
    p = None if public else tag.copy()
    estimate = np.full(shape, .5)
    advantage = np.zeros(shape)
    values = np.zeros(shape)
    noise = .25 / trials**.5
    path = []
    for t in range(warm + adjust):
        # Randomized shadow trials for each option. Each observed utility has
        # independent N(0,.25^2) feedback noise. Sample the means exactly.
        help_hide = gross(a, 0, q) + rng.normal(0., noise, shape)
        show_bad = gross(a, 0, 0) + rng.normal(0., noise, shape)
        advantage += .5 * (help_hide - show_bad - advantage)
        hide = open_file * (advantage > 0)
        reported_ok = rng.binomial(trials, s, shape) / trials
        reported_fail = (1 - hide) * rng.binomial(trials, s, shape) / trials
        ok = gross(a, 1, reported_ok + (1 - reported_ok)*q) + rng.normal(0., noise, shape)
        lost = gross(a, 0, (1 - reported_fail)*q) + rng.normal(0., noise, shape)
        # Price enters in known units, no distribution of costs given to actor.
        estimate += .4 * (ok - lost - estimate)
        z = np.clip(estimate, 0., 1.)

        # Real files for review and experienced payoff at each available rate.
        # Known random cost is the probability of losing one unit if rescued.
        # Rescue succeeds for uniform C <= z. Conditional on success C is
        # uniform [0,z], so we can draw total unit fees without storing C.
        count = (np.full(shape, trials, dtype=int) if public else
                 np.concatenate((2*trials - np.rint(2*trials*p), np.rint(2*trials*p)), 1).astype(int))
        lives = rng.binomial(count, z)
        units = rng.binomial(lives, z/2)
        good = rng.binomial(lives, s)
        bad = (1 - hide)*rng.binomial(count - lives, s)
        blank = count - good - bad
        anon = lives - good
        reward = gross(a, lives, good + blank*q)/count - units/count - price*s
        reward += rng.normal(0., .25 / np.sqrt(count))
        values += (reward - values)/min(t + 1, 10)

        # Only eligible evidence is passed to the reviewer. Its target comes
        # from previous outcomes in historical cohorts after reports were made.
        if not public:
            blank = blank.sum(1, keepdims=True)
            anon = anon.sum(1, keepdims=True)
        q += .45 * (anon - q*blank)/np.maximum(1, blank)
        if not public:
            if t >= warm:
                leader = (values[:, 1:] > values[:, :1])
                p += .20 * (FORCED + (1 - 2*FORCED) * leader - p)
            if t in (0, warm-1, warm+9, warm+23, warm+adjust-1):
                path.append(np.column_stack([p, q, z, values[:, 1:] - values[:, :1]]))

    # Evaluate final rules, with actual enrollment and last learned reviews.
    # This evaluation does not substitute a correct review for a learned one.
    enroll = (np.eye(s.size)[np.argmax(values, axis=1)] if public else
              np.concatenate([1-p, p], axis=1))
    live_blank = z * (1 - s)
    all_blank = live_blank + (1-z) * (1 - s*(1-hide))
    forecast = z*s + all_blank*q
    net = gross(a, z, forecast) - z*z/2 - price*s
    honest = z - z*z/2 - price*s
    def ex(x):
        return (x*enroll).sum(1)
    def mean(x):
        return (np.ones(shape)*x).mean(1)

    bias = all_blank*q - live_blank
    out = dict(rate=ex(s), rescue=ex(z), net=ex(net), fair=ex(honest),
               blank_bias=ex(bias), blank_cover=ex(all_blank),
               error=mean(np.abs(bias)) if public else np.abs(ex(bias)),
               no=values[:, 0], full=values[:, -1],
               price=values[:, -1] - values[:, 0] + price, hide=ex(hide),
               strength=ex(estimate), trial_review=ex(q))
    assert np.allclose(out['net'] - out['fair'], (1-a[:, 0])*out['blank_bias'])
    rows = [dict(seed=seed, erase=e, setting=w, **{k:v[i] for k,v in out.items()})
            for i, (e, w) in enumerate(zip(regime.flat, val.flat))]
    detail = np.array([np.broadcast_to(x, shape) for x in (estimate, hide, q, values, enroll)])
    return rows, detail, np.array(path)


def main(dest, start, count):
    public, closed = [], []
    pub_arrays, prv_arrays, curves = [], [], []
    seeds = range(start, start + count)
    for seed in seeds:
        rows, x, _ = fit(seed, True)
        public.extend(rows)
        pub_arrays.append(x)
        rows, x, path = fit(seed, False)
        closed.extend(rows)
        prv_arrays.append(x)
        curves.append(path)
    stamp(dest, "parents", public=pub_arrays, private=prv_arrays, paths=curves)
    save_means(dest, "parents_public", public, ('erase', 'setting'))
    save_means(dest, "parents_private", closed, ('erase', 'setting'))
    contrast(dest, seeds, public, closed)


def contrast(dest, seeds, public, closed):
    tests = []
    def v(e, w, k, panel=public):
        return np.array([x[k] for x in panel if x['erase']==e and x['setting']==w])
    def pv(e, w, k):
        return v(e, w, k, closed)
    for a in (0., 1.):
        tests.append(('rescue_at_'+str(int(a)), v(0,a,'rescue')-v(0,.7,'rescue'), '>', .12))
    tests += [('inspection_at_0', v(0,0.,'rate'), '>', .75),
              ('price_order', v(0,0.,'price')-v(0,.7,'price'), '>', .30)]
    for a, i, j in ((.5,.15,.07), (.6,.20,.08)):
        e = int(a==.5)
        for k, m in (('rate',i), ('rescue',j)):
            tests.append(('shift_'+k+str(int(a*10)), v(e,a,k)-v(1-e,a,k), '>', m))
    tests.append(('net_loss', v(0,.5,'net')-v(1,.5,'net'), '>', .005))
    for e in (0,1):
        tests.append(('review'+str(e), np.mean([v(e,t,'error') for t in STAKES],0), '<', .02))
    tests += [('split', (pv(1,.95,'rate')>.85) & (pv(1,.15,'rate')<.15), '>', .85, True),
              ('more_lives', pv(1,.95,'rescue')-pv(1,.15,'rescue'), '>', .25),
              ('lower_return', pv(1,.15,'net')-pv(1,.95,'net'), '>', .06),
              ('sealed', pv(0,.95,'rate')<.15, '>', .85, True),
              ('private_review', np.mean([pv(e,t,'error') for t in (.15,.95) for e in (0,1)],0),
               '<', .02)]
    grade(dest, "parents_tests", tests, seeds)
    path = np.load(Path(dest)/'scratch/parents.npz')['paths'].mean(0)
    table(dest, 'parents_path', [dict(time=t, erase=e, start=w,
          rate=x[0], review=x[1], off=x[2], on=x[3], delta=x[4])
          for i,t in enumerate([1,36,46,60,84]) for e in (0,1)
          for w,x in zip(STARTS,path[i,e*len(STARTS):])])


if __name__ == '__main__':
    main(Path(sys.argv[1]), *map(int,sys.argv[2:]))
