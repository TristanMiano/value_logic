"""A reduction for the two-specialty market. P5-C005, Codex (GPT-6).

All printed optimization results are numerical. Grid value upper and lower
diagnostics are not interval certificates. Python 3.13 and NumPy.
"""
from math import log, sqrt, exp, log1p
import numpy as np


def kl(x):
    p = np.clip((1+x)/2, 0, 1)
    a, b = np.maximum(p, 1e-300), np.maximum(1-p, 1e-300)
    return log(2)+p*np.log(a)+(1-p)*np.log(b)


def frontier(s, value):
    stack = []
    for i in range(len(s)):
        while len(stack) > 1:
            a, b = stack[-2], stack[-1]
            if ((value[b]-value[a])*(s[i]-s[b])
                    > (value[i]-value[b])*(s[b]-s[a])):
                break
            stack.pop()
        stack.append(i)
    a, b = max(k for k in stack if s[k] <= .5), min(k for k in stack if s[k] >= .5)
    t = 0 if a == b else (.5-s[a])/(s[b]-s[a])
    def mix(col):
        return (1-t)*col[a]+t*col[b]
    return mix, (s[a], s[b])


def market(share, n=2048, iterations=350, w=1.75, M=8.0):
    # s = probability of agreement. Conditional on that fact, u and v
    # give posterior means of the dominant sign in the two classes.
    assert not n % 2
    d = abs(2*share-1)
    s = np.sin(np.arange(n+1)*np.pi/(2*n))**2
    s[n//2] = .5
    u = v = np.ones(n+1)
    def logits(a, b):
        common = 2*M*(s*a+d*(1-s)*b)
        return 2*w*s*a+common, d*common
    for _ in range(iterations):
        hi, hj = logits(u, v)
        u, v = np.tanh(hi), np.tanh(hj)
    i, j = logits(u, v)
    # Tangent bound in u**2, v**2. Upper branch decreases from (1,1).
    gap = (s*u*(hi-i)+(1-s)*v*(hj-j))/2
    assert np.min(gap) > -1e-10
    x = s*u
    y = (1-s)*v
    cost = kl(2*s-1)+s*kl(u)+(1-s)*kl(v)
    net = w*x*x+M*(x+d*y)**2-cost
    avg, segment = frontier(s, net)
    value = avg(net)
    upper, _ = frontier(s, net+gap)
    # Entropy secant error, maximum derivative equals chord slope.
    entropy = log(2)-kl(2*s-1)
    slope = np.diff(entropy)/np.diff(s)
    point = 1/(1+np.exp(slope))
    extra = np.max(np.logaddexp(0., -slope)+slope*s[:-1]-entropy[:-1])
    assert np.max(point-s[1:]) < 1e-7 and np.max(s[:-1]-point) < 1e-7
    # Entirety of the chosen posterior mean, given a signal label.
    # The two vote correlations also work without that signal.
    def read(t):
        return avg(t*t), avg(x*t), avg((x+d*y)*t)
    return (value, upper(net+gap)+extra-value, *segment, *read(x-y), *read(x+y))


def checks():
    w = 7/4
    base = w*(.9/2)**2-kl(.9)/2
    assert base > .106
    old = .105/(w-sqrt(2*w-w*w))
    error = sqrt((.001+log1p(exp(-8)))/4)
    forced = 1-sqrt((.001+2*log1p(exp(-8)))/2)
    assert old > .096 and old-error > .077
    assert forced > .971 and log1p(exp(-16)) < .001
    print("base, old correlation bound, new", base, old-error, forced)
    print("minor share, value, numerical gap, two agreement masses, "
          "minor explained, via rotation, via added task, major same three")
    for f in (0, .05, .08, .09, .10, .125, .15, .2, .25, .30,
              .32, .35, .375, .4, .45, .5):
        a = market(f)
        assert a[1] >= -1e-8
        print(f, *(round(float(z), 6) for z in a))


if __name__ == "__main__":
    assert __debug__
    checks()
