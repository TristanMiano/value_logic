"""Exact small checks on T338, T341-344. P5-C005. Codex (GPT-6)."""
from fractions import Fraction as Q
from itertools import product
from math import comb, log2, sqrt


def mean(xs):
    return sum(xs, Q(0))/len(xs)


def signs(n):
    return list(product((-1, 1), repeat=n))


def economic():
    # Source rows [first, second, both]. Explicit feasible anonymous opponent.
    d, cost = Q(1, 5), Q(1, 500)
    rows = []
    for pair in [(1, 0), (0, 1), (1, 1)]:
        observations = []
        for u, v in signs(2):
            x, y = u*pair[0], v*pair[1]
            p, z = Q(1, 2)+d*(x+y), Q(x+8*y, 10)
            observations.append((p, z))
        def law(t):
            cuts = [p-t*z for p, z in observations]
            assert min(cuts) >= 0 and max(cuts) <= 1
            gain = Q(3, 8)-cost*sum(pair)-mean(
                [p*(1-q)+q*q/2 for (p, _), q in zip(observations, cuts)])
            return gain, mean([z*q for (_, z), q in zip(observations, cuts)])
        r = law(Q(0))[1]
        h2 = mean([z*z for _, z in observations])
        hidden, zero = law(r/h2)
        assert zero == 0 and hidden < Q("0.0115") < law(Q(0))[0] and r > 0
        rows.append(law(Q("0.329057")))
    (p, x), (_, _), (r, y) = rows
    weight = -y/(x-y)
    assert 0 < weight < 1 and x*weight+y*(1-weight) == 0
    gain = p*weight+r*(1-weight)
    assert gain > Q(".01196025")
    print("anonymous exact witness", weight, float(gain))


def tests(m):
    names = signs(m)
    h = mean([abs(sum(row)) for row in names])/(2*m)
    assert h == Q(comb(m-1, (m-1)//2), 2**m)
    for name in names:
        # E[Z_i S|name] by enumerating the majority branch and the fair coin.
        votes = []
        for facts in names:
            raw = sum(a*b for a, b in zip(name, facts))
            votes.append(1 if raw > 0 else -1 if raw < 0 else 0)
        for i in range(m):
            assert mean([Q(f[i]*v, 2) for f, v in zip(names, votes)]) == name[i]*h
        # m+1 labels. Row is a law on indices 0 .. m-1 and one blank.
        weights = [Q(1+s, 2*m) for s in name]
        weights.append(1-sum(weights))
        assert min(weights) >= 0
        for i in range(m):
            prices = [2*m*int(i == j)-1 for j in range(m+1)]
            assert sum(w*u for w, u in zip(weights, prices)) == name[i]
            assert sum(w*u*u for w, u in zip(weights, prices)) <= 4*m-3
    # Optimal ordinary cutoff and tilted distortions. Check the reading
    # guarantee pointwise by integrating the best counter-policy at each
    # case, for the block tag, the short tag, and the full name.
    d, b, fee = Q(1, 10), Q(1, 5), Q(1, 100)
    H, T = b*b/2-fee, d/h
    for z in (Q(0), Q(1, 4), Q(1, 2), Q(9, 10), Q(1)):
        a = H+d*d*(1-z*z)/2
        full = 4*(d*h*(1-z))**2
        for name_bit in (-1, 1):
            for factor in (1, 4*m-3, m):
                # In units of T. Short tag at a negative sign has price -1.
                actual_second = 1 if factor == 4*m-3 and name_bit == -1 else factor
                scale = 4*d*d*(1-z)/(T*T*factor)
                best = []
                for u, s in signs(2):
                    p, mean_z = Q(1, 2)+b*u+d*s, h*name_bit*s
                    # Maximize profit - z*E[price*Z*(A-1/2)].
                    q = p-z*T*name_bit*mean_z
                    pi = Q(3, 8)-fee-p*(1-q)-q*q/2
                    assoc = mean_z*T*name_bit*(q-Q(1, 2))
                    best.append((pi, assoc))
                assert mean([v for v, _ in best]) == a
                association = mean([v for _, v in best])
                saved = 2*scale*association-scale**2*T**2*actual_second/4
                assert saved >= full/factor
    print(m, len(names), float(h), "ok")


if __name__ == "__main__":
    economic()
    for m in range(1, 9):
        tests(m)
    q = (1-1/sqrt(2))/2
    print("100 questions, half gain (floating)", 100*(1+q*log2(q)+(1-q)*log2(1-q)))
