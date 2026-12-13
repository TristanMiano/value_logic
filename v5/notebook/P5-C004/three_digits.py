"""Enumerate binary correction rules and two-way consultation exactly (T234)."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def questions():
    return ['0'+''.join(s) for s in product('01', repeat=7)]


def contribution(s):
    rows = []
    for j in range(3):
        k = 8 >> j
        z = []
        for l in range(0, 8, k):
            x = s[l:l+k]
            weights = list(map(int, x))
            m = sum(weights)
            q = sum(w*(2*i+1-k) for i, w in enumerate(weights))
            gain = F(4*q*q, m*(k-m)) if 0 < m < k else F(0)
            # Check by subtracting posterior squared loss, with actual risks.
            start = [F(2*(l+i)+1, 16) for i in range(k)]
            def residual(v):
                return sum((y-sum(v)/len(v))**2 for y in v)
            after = sum(residual([a for a, b in zip(start, weights) if b==c]) for c in (0,1))
            assert gain == 1024*(residual(start)-after)/k
            z.append(gain)
        rows.append(z)
    return rows


def combine(A, B):
    return [[max(u, v) for u, v in zip(x, y)] for x, y in zip(A, B)]


def score(A):
    return tuple(sum(row)/len(row) for row in A)


def paid(x, weights=(1,4,16)):
    return sum(a*b for a,b in zip(x, weights))


def report():
    data = {s: contribution(s) for s in questions()}
    table = {s: score(x) for s,x in data.items()}
    R = set(table.values())
    pareto = {v for v in R if not any(u!=v and all(a>=b for a,b in zip(u,v)) for u in R)}
    for v in sorted(pareto, reverse=True):
        print(' '.join(map(str,v)), ' '.join(s for s,x in table.items() if x==v))
    assert len(pareto) == 7
    print('monotone', max(paid(x) for s,x in table.items() if s==''.join(sorted(s))))
    print('best', max((paid(x), s) for s,x in table.items()))
    best, x, y = max((paid(score(combine(data[x], data[y]))), x, y)
                     for x,y in combinations_with_replacement(data, 2))
    print('best with one bit back', best, x, y)
    assert paid(score(combine(data['00010111'], data['01000001']))) == best == 161
    full = next(iter(data.values()))
    for other in data.values():
        full = combine(full,other)
    assert paid(score(full)) == 192
    assert paid(score(combine(combine(data['00001111'], data['00110011']),
                              data['01010101']))) == 192
    # Two experiments with equal residual and corrected error.
    for a in (F(2,25), (F(22,7)-F(6,25))/34):
        weights = [a,F(3,7)-5*a,F(4,7)+4*a]
        assert min(weights) > 0 and sum(weights) == 1
        assert paid([84,20,4],weights)==F(76,7)
        peak = max(paid(v,weights) for v in R)
        assert peak == F(44,7)-F(6,25)
        print('identical losses', ' '.join(map(str,weights)),
              [s for s,x in table.items() if paid(x,weights)==peak])


if __name__ == '__main__':
    report()
