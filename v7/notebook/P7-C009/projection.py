"""Exact small checks of P7-C009 transport, forecasts and targeted pricing."""
from sympy import Rational as Q, Matrix as M, eye, diag, zeros, ones
from itertools import product
from random import Random


def interpolation():
    # Breakpoints include all changes of sign in the expression for the optimum.
    cut = Q(6, 55)
    assert Q(3, 10)-Q(7, 4)*cut == cut == Q(6, 25)-Q(6, 5)*cut
    assert Q(6, 25)-Q(6, 5)*Q(1, 5) == 0
    area = ((cut+Q(3, 10))*cut+(Q(1, 5)-cut)*cut)/2
    assert area/Q(2, 5)/4 == Q(3, 176)
    for i in range(81):
        d = Q(i, 200)
        h, l = Q(2, 5)-d, Q(4, 3)*(Q(4, 5)-d)
        g = max(0, h-d)
        u = min(d, Q(3, 5)*g)
        assert 0 <= h+u <= Q(2, 5) and 0 <= h+l-g <= d+l
        bound = max(u, (3*g-u)/4)
        for j in range(81):
            v = Q(j, 200)-h
            assert max(abs(v), (3*g-v)/4) >= bound
    return 81**2


def chain():
    count = 0
    for m in range(1, 5):
        for parts in product((1, 2, 3), repeat=m+1):
            b = [(-1)**k*Q(k+1, k) for k in range(1, m+1)]
            g = eye(m+1)
            for i in range(1, m+1):
                g[i, i-1] = -b[i-1]
            prior = g.inv()
            cov = prior*prior.T
            posterior_variance = Q(0)
            noise = [0]
            for i in range(1, m+1):
                gain = Q(parts[i], sum(parts[:i+1]))
                prediction = 1+b[i-1]**2*posterior_variance
                noise.append(prediction*(1/gain-1))
                posterior_variance = (1-gain)*prediction
            price = (cov+diag(*noise)).inv()*cov[:, m]
            for j in range(m+1):
                target = Q(parts[j], sum(parts))
                for k in range(j, m):
                    target *= b[k]
                assert target == price[j]
            count += 1
    return count


def appointment():
    count = 0
    for t, b, fx, fy, a in product((0, Q(1, 3)), (Q(-1, 2), Q(2, 3)),
                                    (0, 1, 10), (0, 1, 10), (0, 1)):
        # Three correlated appointment attributes, plus delivery and victory.
        m = M([1, 2, -3])/4
        c = eye(3)+ones(3, 3)
        q = diag(c, 1, 2)
        link = eye(5)
        link[3, :3], link[4, 3] = -m.T, -b
        causal = link.inv()
        cov = causal*q*causal.T
        alpha = M([a, -a, 2*a])
        price = (cov+diag(0, 0, 0, fx, fy)).inv()*cov*M([*alpha, t, 1])
        direct = (cov[3:, 3:]+diag(0, 7)).inv()*cov[3:, 3:]*M([t, 1])
        mu = Q(1, fx+1)
        pool = direct[0]+b*(direct[1]-price[4])
        assert price[3] == mu*pool
        assert price[:3, 0] == alpha+(1-mu)*pool*m
        count += 1
    return count


def refit():
    rng = Random(619)
    count = 0
    for n in range(1, 6):
        def z(m=n):
            return M(n, m, lambda i, j: rng.randint(-2, 2))
        for i in range(16):
            l, p, a = z(), z(), z(1)
            sig = l*l.T + eye(n)
            noise = p*p.T if i % 2 else diag(*(rng.randint(0, 2) for _ in range(n)))
            mat = sig+noise
            w = mat.inv()*sig*a
            expected = Q(1, 2)
            for proposal in (a, 2*a, z(1), zeros(n, 1)):
                v = noise*proposal
                new = (mat+expected*v*v.T).inv()*sig*a
                s = (expected*v.T*new)[0]
                if v.is_zero_matrix:
                    passed = w == proposal
                else:
                    passed = s > 0 and w-new == s*(proposal-w)
                assert bool(passed) == (a == proposal)
                assert w-new-s*(proposal-w) == s*mat.inv()*sig*(a-proposal)
                # Extra information that can suffice even when v was not supplied.
                assert (mat.inv()*(sig*a+noise*proposal) == proposal) == (a == proposal)
                # Same observed training law and all added prices with zero original noise.
                assert (mat+expected*v*v.T).inv()*mat*w == new
                if proposal != w:
                    f = mat*(proposal-w)
                    if f.dot(w) > 0:
                        d = f*f.T/f.dot(proposal)
                        assert (mat-d).is_positive_definite
                        assert (mat-d)*proposal == mat*w
                count += 1
            if w != zeros(n, 1):
                k = next(j for j in range(n) if w[j])
                columns = []
                for j in range(n):
                    e = eye(n)[:, j]
                    if not w[j]:
                        e += eye(n)[:, k]
                    alt = (mat+e*e.T).inv()*mat*w
                    columns.append(w-alt)
                    assert mat*(w-alt) == e*e.T*alt
                assert M.hstack(*columns).rank() == n
    return count


if __name__ == '__main__':
    print('interpolation', interpolation(), 'chains', chain(), 'appointment', appointment(),
          'targeted proposals', refit())
