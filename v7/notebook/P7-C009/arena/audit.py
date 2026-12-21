"""Exact finite checks and forward empirical validation independent of training summaries."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import sqrt
from functools import lru_cache
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))
from common import table
from cardgame import forward, best, tree, JUDGES, SCHOOLS, LAWS, success


def count(t, z, h):
    total, active = 0, 1
    for day in range(h):
        if (t>>day)&1:
            active *= 1+((z>>day)&1)
        else:
            total += active
    return total+active


def dynamics(t, z, h, n):
    """Exact leaf counts and second moments, including odd splits."""
    groups = [n]
    for day in range(h):
        changed = []
        for m in groups:
            if m == 1:
                changed.append(m)
            elif not ((t>>day)&1):
                changed.extend((1,m-1))
            elif (z>>day)&1:
                changed.extend((m//2,m-m//2))
            else:
                changed.append(m)
        groups = changed
    assert sum(groups) == n
    return len(groups), sum(x*x for x in groups)


def calendars(h):
    # Arbitrary integer weights to avoid any numerical rounding in the inverse.
    weights = [1+i%7+(i*i%31) for i in range(2**h)]
    bids, solved = {}, {}
    for t in range(2**h):
        N = 2**h+1
        counts = [dynamics(t,z,h,N)[0] for z in range(2**h)]
        assert counts == [count(t,z,h) for z in range(2**h)]
        bids[t] = sum(w*m for w,m in zip(weights,counts))
        last = t.bit_length()
        older = sum(solved[t%(2**k)] for k in range(last) if not ((t>>k)&1))
        solved[t] = Q(bids[t]-older,1+h-last)
    for k in range(h):
        for m in range(2**h):
            if m&(1<<k):
                solved[m] -= solved[m^(1<<k)]
    for k in range(h):
        for m in range(2**h):
            if not m&(1<<k):
                solved[m] -= solved[m^(1<<k)]
    assert list(solved.values()) == weights


def weather(t,a,b):
    """Exact joint law of correctness and exclusion for every fixed calendar."""
    mass = defaultdict(Q)
    for z in range(16):
        if z.bit_count() != 2:
            continue
        p = Q(1,2)+(1-2*(z&1))*(b if t%16==15 else a)
        for j,weight in enumerate(((1-p)/6,p/6)):
            leaves, squares = dynamics(t,z+16*j,5,128)
            assert leaves==count(t,z+16*j,5)
            mass[leaves,squares] += weight
    assert sum(mass.values())==1
    mean = sum(m*Q(l,128) for (l,s),m in mass.items())
    # When a uniform independent rival is ruled out, the second moment gives
    # its probability. P(correct AND excluded) = (leaves-1)/128 exactly.
    assert all(128-s/128 >= l-1 for l,s in mass)
    return {k:v for k,v in mass.items() if v},mean


def compare_laws():
    slopes = []
    for t in range(32):
        for a in (Q(-1,2),Q(-1,3),Q(0),Q(1,2)):
            law, mean = weather(t,a,a)
            for b in (Q(-1,2),Q(-1,5),Q(0),Q(1,2)):
                assert weather(t,a,b)==(law,mean)
            if t==14:
                assert mean==Q(7,128)
            if t==30:
                assert mean==(Q(11,2)+a)/128
        plus,minus = [weather(t,a,a)[1] for a in (Q(1,2),Q(-1,2))]
        slopes.append(128*(plus-minus))
    assert max(map(abs,slopes))==slopes[30]==1
    assert slopes.count(1)==1


def forced_guess():
    # All binary assignments with two equally likely sides of four cards each,
    # then all three-way assignments with three cards per side.
    count = 0
    for n, labels in ((4,2),(3,3)):
        for a in product(range(labels), repeat=2*n):
            p = Q(max(a.count(k) for k in range(labels)),2*n)
            q = Q(sum(max(side.count(k) for k in range(labels))
                      for side in (a[:n],a[n:])),2*n)
            assert 0 <= 2*p-q <= 1 and (2*p-q+q)/2 == p
            count += 1
    return count


def limits():
    # At price .01. Both roles can reach the threshold with equality.
    goal = Q(39,400)
    coef, adverse = Q(7,40), Q(67,40)
    err = Q(31,740)
    assert err == (coef-goal)/(coef+adverse)
    for i,j in product(range(129), repeat=2):
        a,b = Q(i,128),Q(j,128)
        if min(coef*(1-b)-adverse*a, coef*(1-a)-adverse*b)>=goal:
            assert (a+b)/2<=err
    t = goal/coef
    assert (1-t)/2==Q(31,140)


def forward_games(out, n=65536):
    rows = []
    g = np.random.default_rng(974132)
    for r in (.58,.87):
        for rule in JUDGES:
            value = tree(rule,r,r)[1]
            cards = g.integers(128,size=(n,2))
            weather = g.random((n,5))
            got = np.mean([forward(g,rule,r,r,x,y,z) for (x,y),z in zip(cards,weather)],0)
            assert np.all(abs(got-value)<6*np.sqrt(value*(1-value)/n))
            rows.append(dict(group='judge',r=r,rule=rule,n=n,p=value[0],p_hat=got[0],
                             q=value[1],q_hat=got[1]))
        # The number of candidates stays large enough for the horizon proof.
        for h in range(1,6):
            assert abs(tree('K1',r,r,h)[1][0]-(h+1)/128)<1e-12
            assert abs(tree('E1',r,r,h)[1][0]-(1+r)**h/128)<1e-12
            assert abs(best(128,h,r,0)[1]-2*(1+r)**(h-1)/128)<1e-12
            assert abs(best(128,h,r,1)[1]-(1-(1-r/2)**h))<1e-12
    for r in (.13,.42,.58,.87):
        cards = g.integers(128,size=(n,2))
        clear = g.random(n)<r
        side = cards[:,0]<64
        claim = np.where(clear, side, g.integers(2,size=n))
        guess = (np.where(clear,~side,0)*64+g.integers(np.where(clear,64,128)))
        event = np.stack([guess==cards[:,0], clear&(side!=(cards[:,1]<64)), claim==side,clear],1)
        target = success(r)
        test = event.mean(0)
        assert np.all(abs(test-target)<6*np.sqrt(target*(1-target)/n))
        for name, a,b in zip(SCHOOLS[1:],target,test):
            rows.append(dict(group='lesson', r=r,rule=name,n=n,p=a,p_hat=b,q='',q_hat=''))
    for e in (-.46,-.2,0.,.2,.46):
        early = g.random((n,4))
        active = (np.argsort(np.argsort(early,axis=1),axis=1)<2)
        first = active[:,0]
        last = g.random(n) > .5+(2*first-1)*e
        # All G except possibly at the end, so the candidate set after four
        # turns is exactly the quarter that contains the counterfeit.
        item = g.integers(128,size=n)
        assert (active.sum(1)==2).all()
        before = item%32
        individual = (before==0)|(before==1)
        group = (before==0)|(last&(before==16))
        marked = first&group
        assert abs(marked.mean()-(1.5-e)/64)<.004
        for sign in (-1,1):
            veto = (2*first-1)==sign
            win = np.where(veto,individual,group)
            gain = win.astype(float)-group.astype(float)-veto/64
            target = sign*e/64
            assert abs(gain.mean()-target)<6*gain.std(ddof=1)/sqrt(n)
            rows.append(dict(group='trigger',r=e,rule=sign,n=n,p=target,p_hat=gain.mean(),
                             q=(1.5-e)/64,q_hat=marked.mean()))
    table(out,'forward',rows)


if __name__ == '__main__':
    for h in range(1,8):
        calendars(h)
    compare_laws()
    limits()
    print('fixed checks passed, labels', forced_guess(), flush=True)
    forward_games(Path(sys.argv[1]))
    print('forward checks passed')
