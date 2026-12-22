"""Three-service menus. Rational checks for market equilibria and all appointment subgames.

Run python three.py with assertions enabled. See three.md. No random inputs.
"""
from fractions import Fraction as F
from itertools import product
from math import exp, isqrt, sqrt


D = 10**12
U = range(3)
ZERO = (0,)*10
START = ((1, 1), (1, 1))
MENUS = ((-27, 0, 7), (-32, 0, 20))


def exponential(z):
    # Partial sum, geometric upper bound on tail. Invert for z < 0.
    if z < 0:
        a, b = exponential(-z)
        return 1/b, 1/a
    assert z < 7
    total = term = F(1)
    for n in range(1, 48):
        term *= z/n
        total += term
    return total, total+term*(z/48)/(1-z/49)


def ask(v, t, g, upper):
    # q solving q-v=t(g+v*q-q^2/2) at a fixed probability.
    # Round the square root in the opposite direction.
    r = 2*g+v*v
    s = F(isqrt((1+t*t*r)*D*D//1)+int(not upper), D)
    q = v+t*r/(1+s)
    assert 0 < q < 1
    return q


def center(a, b):
    # Float work proposes an interval. The proof below does not depend on accuracy.
    def response(v, t):
        r = .8+v*v
        return v+t*r/(1+sqrt(1+t*t*r))
    lo, hi = 0., 1.
    for _ in range(52):
        p = (lo+hi)/2
        q = response(float(a), 6*(1-p))
        r = response(float(b), 6*p)
        if p < 1/(1+exp(6*(r-q))):
            lo = p
        else:
            hi = p
    return F(round(p*D), D)


def cell(a, b, size):
    # size=0 nominal. For size>0, perturb g, beta and each cash and aid entry.
    e = F(size, 10**8)
    g, G = F(2, 5)-e, F(2, 5)+e
    k, K = 6-10*e, 6+10*e
    p = center(a, b)
    width = 8*e+F(10, D)
    l, h = p-width, p+width
    assert 0 < l < h < 1
    # The logistic right side decreases with the proposed market share.
    for x, upper in ((l, False), (h, True)):
        q = ask(a, (K if upper else k)*(1-x), G if upper else g, upper)
        r = ask(b, (k if upper else K)*x, g if upper else G, not upper)
        z = (max if upper else min)(k*(q-r), K*(q-r))
        u = exponential(z)[int(upper)]
        assert (x > (1-x)*u) if upper else (x < (1-x)*u)
    low = ask(a, k*(1-h), g, False)
    high = ask(a, K*(1-l), G, True)
    assert 0 < low < high and 2*g > high*high
    # Perturb the expected cash and assistance independently after clearing.
    return (l*(g-high**2/2)-10*e, h*(G-low**2/2)+10*e), (l*low-10*e, h*high+10*e)


def bounds(menu, size=0):
    weights = [F(x, 100) for x in menu]
    cells = [cell(a, b, size) for a, b in product(weights, repeat=2)]
    # Money and assistance in a cell are stationary across dates.
    def band(a, b):
        return int(a*D//1), -int(-b*D//1)
    fee, shock = F(1, 40000), F(size, 10**8)
    tab = []
    for v in weights:
        row = [band(a+min(v*c, v*d), b+max(v*c, v*d)) for (a,b),(c,d) in cells]
        tab.append(row + [band(-fee-shock, -fee+shock)])
    return tab, cells


def gap(u, v, values):
    # Lower bound on score(u)-score(v), cancelling shared contributions.
    return sum((m-n)*(a if m>n else b) for m,n,(a,b) in zip(u,v,values))


def total(u, values):
    return sum(m*(a+b) for m,(a,b) in zip(u,values))/(2*D)


def moves(s, rule, temporary):
    # (reviewer, durable service, actual service), fee in units of .000025.
    v, a = s
    if rule in ('smart','choice'):
        for i in U:
            yield (i,i,i), 20*(v!=i)
            if rule=='choice' and i!=v:
                yield (v,v,i), temporary
    else:
        for i,j,k in product(U, repeat=3):
            if rule=='locked' and i!=1:
                continue
            yield (i,j,k), 10*((i!=v)+(j!=a))+temporary*(k!=j)


def updated(vec, i, j, fee):
    v = list(vec)
    v[3*i+j] += 1
    v[9] += fee
    return tuple(v)


def diff(u, v):
    return tuple(i-j for i,j in zip(u,v))


def solve(tab, rule, temporary, days):
    # State = own pair, rival pair, from the decision maker's seat.
    pairs = list(product(U,repeat=2)) if rule=='split' else (
        [(1,i) for i in U] if rule=='locked' else [(i,i) for i in U])
    states = list(product(pairs,repeat=2))
    options = {s: list(moves(s,rule,temporary)) for s in pairs}
    history = [{st:(ZERO,ZERO) for st in states}]
    best = [{}]
    reports = []
    least = 10*D
    for h in range(1, days+1):
        nxt, policy = {}, {}
        root = {}
        for s,t in states:
            v, b = s[0], t[1]
            choices = {}
            for act,cost in options[s]:
                # Last-day tied temporary and durable postings have identical
                # payoff vectors. Count once, keeping the temporary label.
                i,j,k = act
                if h==1 and rule=='choice' and temporary==20 and i!=v:
                    continue
                other, own = history[-1][t,(i,j)]
                choices[act] = (updated(own,k,b,cost), updated(other,b,k,0))
            # Floating midpoints only propose the maximizing action.
            win = max(choices,key=lambda u: total(choices[u][0],tab[v]))
            for a in choices:
                if a==win:
                    continue
                lead = gap(choices[win][0],choices[a][0],tab[v])
                assert lead>0, (rule,h,s,t,win,a,lead/D)
                least = min(least, lead)
            nxt[s,t] = choices[win]
            policy[s,t] = win
            if (s,t)==START:
                root = {a: total(c[0],tab[v]) for a,c in choices.items()}
        history.append(nxt)
        best.append(policy)
        reports.append(root)
    return history,best,reports,least/D


def periodic(tab, rule, temporary, history, best, m, p):
    # Inductive witness: after m rounds, adding p rounds changes each
    # payoff vector by a state-dependent count vector, affine in block count.
    delta = {st:tuple(diff(a,b) for a,b in zip(history[m+p][st],history[m][st]))
             for st in history[m]}
    slopes = delta
    for h in range(m+1,m+p+1):
        new = {}
        for (s,t),act in best[h].items():
            a,b = slopes[t,act[:2]]
            for alt,_ in moves(s,rule,temporary):
                f = slopes[t,alt[:2]][1]
                if gap(b,f,tab[s[0]])<0:
                    return False
            new[s,t] = b,a
        slopes = new
    return slopes==delta

# Format: menu -> (rule, temporary fee units, base horizon, period).
# Period zero denotes a direct finite check only.
WITNESSES = [
    [('smart',0,3,0),('choice',20,3,0),('choice',8,3,0),('split',8,3,1),
     ('split',5,3,1),('locked',8,3,2)],
    [('smart',0,3,2),('choice',20,5,2),('choice',8,5,2),('split',8,6,4),
     ('split',5,6,4),('locked',8,3,2)],
]

def intervals(cells):
    # Menu I. Final player begins with neutral durable service. Guaranteed
    # to pay .0002 for a temporary L or H, nothing to keep neutral service.
    fee = F(1,5000)
    def cash(i,j):
        return cells[3*i+j][0]
    def aid(i,j):
        return cells[3*i+j][1]
    def cutoff(i,j,k,fee_adjust):
        # Tie between i and k at rival service j, with aid_i < aid_k.
        assert aid(k,j)[0] > aid(i,j)[1]
        candidates = [(u-v+fee_adjust)/(y-x)
                      for u,v,x,y in product(cash(i,j),cash(k,j),aid(i,j),aid(k,j))]
        return min(candidates),max(candidates)
    lo = [cutoff(0,j,1,-fee) for j in U]
    hi = [cutoff(1,j,2,fee) for j in U]
    for j in U:
        assert lo[j][1] < hi[j][0]
        if j:
            assert lo[j-1][1] < lo[j][0] and hi[j-1][1] < hi[j][0]
    assert lo[2][1] < hi[0][0]
    # Against neutral service, select today's L even if it requires a
    # temporary override. The unique overall maximum is R[M,L].
    assert cash(0,1)[0]-fee > max(cash(j,1)[1] for j in (1,2))
    assert cash(1,0)[0] > max(cash(i,j)[1] for i,j in product(U,repeat=2)
                              if (i,j)!=(1,0))
    # Rival compares durable L with durable M or H. If A posts L after
    # the alternative, the rival deviates. If A posts M or H, it stays.
    switch = F(1,4000)
    for j,extra in ((1,fee),(2,fee+switch)):
        assert cash(j,0)[0]-extra > cash(0,1)[1]-switch
        for k in (1,2):
            assert cash(j,k)[1]-extra < cash(0,1)[0]-switch
    for name, cuts in (('L/M',lo),('M/H',hi)):
        assert all(b-a < F(1,10**8) for a,b in cuts)
        print(name, 'cutoffs by rival service', [round(float((a+b)/2),8) for a,b in cuts])


def tag(u):
    return ''.join('LMH'[i] for i in u)


def show(best, reports, horizon):
    state = START
    path = []
    for policy in best[horizon:0:-1]:
        act = policy[state]
        path.append(tag(act))
        state = state[1],act[:2]
    root = reports[horizon-1]
    by_review = [max((v for k,v in root.items() if k[0]==i), default=None) for i in U]
    print(' H', horizon, 'path', '/'.join(path), 'cash by best L/M/H review',
          ['-' if v is None else round(v,7) for v in by_review])
    if len(root)<=5:
        print('   cash by offer', {tag(k):round(v,7) for k,v in root.items()})


def main():
    for index,(menu,spec) in enumerate(zip(MENUS,WITNESSES)):
        print('Weights in cents',menu)
        tab,cells = bounds(menu)
        wide,_ = bounds(menu,30)
        for i in U:
            print('  cash and aid', [(round(float(sum(x)/2),8),round(float(sum(y)/2),8))
                                       for x,y in cells[i*3:i*3+3]])
        if index==0:
            intervals(cells)
        for rule,t,m,p in spec:
            n = max(m+p,3 if index==0 else 6)
            hist,best,rep,least = solve(tab,rule,t,n)
            robust,plan,_,lower = solve(wide,rule,t,n)
            assert best==plan
            if p:
                assert periodic(tab,rule,t,hist,best,m,p)
                assert periodic(wide,rule,t,robust,plan,m,p)
            print(rule, 'temporary units',t,'base and period',m,p,
                  'minimum gaps',least,lower)
            print(' from zero', ' '.join(tag(x[START]) for x in best[1:]))
            show(best,rep,3 if index==0 else 6)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    main()
