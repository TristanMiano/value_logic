"""C010. Paired teaching records with selective reciprocal review."""
import sys
from pathlib import Path
import numpy as np
from scipy.stats import binom

HOME = Path(__file__).resolve().parent
sys.path.append(str(HOME.parents[1] / 'P7-C005'))
from book import grade, table

KEYS = np.arange(160701, 161725)
DOSES = (0., .5, 2/3, 1.)
H = .4
P = .8
Q = 2*P-1


def founder(key, n, dose, arm, pro_A):
    r = np.random.default_rng([key, n, dose, arm, 0])
    wins = r.random(n) < (P if pro_A else 1-P)
    return 2*wins.mean()-1


def trial(key, n, dose, arm, x, review, length, lottery=None):
    """First the pulse, then length ordinary periods. x is the founder price."""
    out = [x]
    for j in range(1, length+2):
        r = np.random.default_rng([key, n, dose, arm, j])
        price, order, coin, first, replay, query, take = r.random((7, n))
        fee = H*(2*price-1)
        a_first = x > fee
        if j == 1:
            prob = DOSES[dose] if lottery is None else lottery
            a_first = np.where(order < prob, coin < .5, a_first)
        # A wins iff its class wins. A changes classes in the replay.
        main_A = a_first == (first < P)
        replay_A = (~a_first) == (replay < P)
        aud = (query < (1 - abs(x)/H)) & review
        wins_A = np.where(aud & (take < .5), replay_A, main_A)
        x = 2*wins_A.mean()-1
        out.append(x)
    return np.array(out)


def response(x, review, h=H, q=Q):
    u = np.clip(x/h, -1., 1.)
    return q*u*(abs(u) if review else 1.)


def transition(n, review, h=H, q=Q):
    k = np.arange(n+1)
    x = 2*k/n-1
    p = (1 + response(x, review, h, q))/2
    mat = binom.pmf(k, n, p[:, None])
    np.testing.assert_allclose(mat.sum(-1), 1., atol=1e-12, rtol=0.)
    np.testing.assert_allclose(mat@x, 2*p-1, atol=1e-12, rtol=0.)
    return x, mat


def moments(n):
    pairs = [transition(n, rev) for rev in (0, 1)]
    x = pairs[0][0]
    M = [z[1] for z in pairs]
    # Future neutral probability starting AFTER a half dose.
    neutral = np.stack([(abs(x)<.1)*1.]*2)
    for _ in range(32):
        neutral = np.stack([m@v for m, v in zip(M, neutral)])
    return x, M, neutral


def likelihood(n, price, j, rev, r):
    p = (1 + (1-r)*response(price, rev))/2
    return binom.logpmf(j, n, p)


def run(out):
    experiments, predictions, panel = [], [], {}
    for n in (64, 1024):
        x, M, neutral = moments(n)
        idx = np.arange(n+1)
        for k, dose in enumerate(DOSES):
            print(n, dose, flush=True)
            for review in (0, 1):
                # Arms 10,11 and 12,13 differ in learning rule and initial side.
                def path(key, side):
                    arm = 10+2*review+side
                    a = founder(key, n, k, arm, side==0)
                    return trial(key, n, k, arm, a, review, 32)
                a, b = [np.stack([path(key, side) for key in KEYS]) for side in (0,1)]
                for j in (0, 1, 2, 3, 5, 9, 17, 33):
                    z, w = a[:, j], b[:, j]
                    metrics = dict(allegiance=z>.4, opposite=z<-.4, neutral=abs(z)<.1,
                                   both=(z>.4)&(w<-.4), neither=(abs(z)<.1)&(abs(w)<.1),
                                   renew=z>.1, drop=z<=.1, reverse=z<-.1,
                                   price=z, absprice=abs(z), cost=z**2/4,
                                   disagreement=abs(z-w)/2)
                    experiments.append(dict(n=n, dose=dose, review=review, step=j-1,
                                            **{m:v.mean() for m,v in metrics.items()}))
                panel[n,k,review] = metrics
            # A different market, blind type. Two separate continuation arms.
            type_, ticket = np.stack([np.random.default_rng([key,n,k,20,0]).random(2)
                                      for key in KEYS]).T
            true = type_ < .5
            a = np.array([founder(key, n, k, 21, True) for key in KEYS])
            def cont(arm, steps, lottery=None):
                return np.stack([trial(key, n, k, arm, y, flag, steps, lottery)
                                 for key, y, flag in zip(KEYS,a,true)])
            start, b, c = cont(22, 1).T
            np.testing.assert_array_equal(start,a)
            # Update the prior using just b and c. Exact for saturated a.
            # Pulse distribution marginalized over independent founder prices.
            pri = binom.pmf(idx, n, P)
            estimates, half_forecast = [], []
            for rev in (0, 1):
                p = .5+.5*(1-dose)*response(x, rev)
                first = pri@binom.pmf(idx, n, p[:,None])
                log = np.log(first[((b+1)*n/2).astype(int)])
                estimates.append(log+likelihood(n, b, (c+1)*n/2, rev, 0.))
                pm = .5+.25*response(a, rev)
                half_forecast.append(binom.pmf(idx, n, pm[:,None])@neutral[rev])
            balance = estimates[1]-estimates[0]
            guess = np.where(abs(balance)<1.e-10, ticket < .5, balance>0)
            posterior = 1/(1+np.exp(-balance))
            # All guess rules calculated before fresh continuations.
            low, high = half_forecast
            f = low+(high-low)*posterior
            blind = .5*(low+high)
            best = np.where(true, high, low)
            last = cont(23, 32)[:, -1]
            half = cont(24, 32, .5)[:, -1]
            ok = guess == true
            hit = guess == (abs(last) < .10)
            copied = (abs(b) < .10) == (abs(last) < .10)
            yi = abs(half)<.10
            predictions.append(dict(n=n, dose=dose, correct=ok.mean(), constant=(~true).mean(),
                                    continuation=hit.mean(), pulse_copy=copied.mean(),
                                    keep_founder=((abs(a)<.10)==(abs(last)<.10)).mean(),
                                    neutral=(abs(last)<.10).mean(), priorhalf=blind.mean(),
                                    predictedhalf=f.mean(), measuredhalf=yi.mean(),
                                    half_brier=((f-yi)**2).mean(), half_blind=((blind-yi)**2).mean(),
                                    half_informed=((best-yi)**2).mean()))
            panel[n,k,2] = dict(correct=ok, hit=hit)
    table(out,'trials',experiments)
    table(out,'forecast',predictions)
    tests = []
    def ask(name, arr, target, exact=True, d='>'):
        tests.append((name,arr.astype(float),d,target,exact))
    def v(key, k=2, rev=1, n=1024):
        return panel[n,k,rev][key].astype(float)
    ask('opposing',v('both',0),.95)
    ask('neither',v('neither'),.84)
    ask('raw',v('both',2,0),.95)
    ask('drop',v('allegiance',1)-v('allegiance'),.65,False)
    ask('spread',v('neutral')-v('neutral',2,1,64),.75,False)
    ask('cost',v('cost',2,1,64)-v('cost'),.05,False)
    ask('distance',v('disagreement',2,0)-v('disagreement'),.45,False)
    ask('diagnose',v('correct',2,2),.95)
    ask('full',v('correct',3,2),.80,True,'<')
    ask('passive',v('correct',0,2),.58,True,'<')
    ask('transport',v('hit',2,2),.90)
    ask('small',v('correct',2,2,64),.76,True,'<')
    ask('reversal',v('opposite',2,1,64),.12)
    grade(out,'tests',tests,KEYS)


if __name__ == '__main__':
    run(Path(sys.argv[1]) if len(sys.argv)>1 else HOME)
