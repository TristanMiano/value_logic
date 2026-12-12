"""School example in Thms. 71–72, independent primal and dual costs. P5-C002, Codex (GPT-6)."""
from decimal import Decimal as D, getcontext
from itertools import combinations


getcontext().prec = 90
Q = D(1)/4
TOL = D("1e-70")


def equal(x, y):
    assert abs(x-y) < TOL, (x,y)


def threshold(b):
    a, e, c = D(4)/625, D((b-10)**2)/625, D(100)/625
    dual_start = (4*c-2*a-2*e)/((4*c-a-e)**2/4-a*e) if a+e < 2*c else D(0)
    return (a+e)/8, dual_start, 1/e


def costs(b, lam):
    """One point with exact hypotheses checked numerically, using three active edges."""
    prices = [D(x)/25 for x in (0,b,2,10)]
    new = [D(x) for x in (0,0,1,1)]
    def old(i,j):
        return (prices[i]-prices[j])**2
    def length(i,j):
        return max(D(0),(new[i]-new[j])**2-lam*old(i,j)).sqrt()
    A, B, C = length(0,2), length(1,3), length(0,3)
    h = (2*C-A-B)/4
    u = A/2+h, B/2-h, A/2-h, B/2+h
    if h < -TOL or min(u) <= 0:
        return None
    assert all(u[i]+u[j]+TOL>=length(i,j) for i,j in combinations(range(4),2))
    mass = [D(0)]*4
    loss, gain = D(0), D(0)
    for i,j,z in ((0,2,Q*u[2]),(1,3,Q*u[1]),(0,3,2*Q*max(h,0))):
        if not z:
            continue
        x,y = z/u[i], z/u[j]
        mass[i] += x
        mass[j] += y
        loss += old(i,j)*x*y/(x+y)
        gain += (x-y)**2/(4*(x+y))
    for x in mass:
        equal(x,Q)
    upper = lam*loss + Q*sum(x*x for x in u)
    equal(upper,Q-gain)
    saving = threshold(b)[0]-loss
    equal(gain, lam*saving-h*h)
    hp = (old(0,2)/A+old(1,3)/B-2*old(0,3)/C)/8
    equal(saving,2*h*hp)
    return saving,gain


def solve(b,fraction):
    root,low,high = threshold(b)
    target = root*fraction
    # Restrict to the branch with strictly positive dual coordinates.
    got = None
    for _ in range(266):
        lam = (low+high)/2
        val = costs(b,lam)
        if val is not None:
            got = val
        if val is None or val[0] > target:
            high = lam
        else:
            low = lam
    equal(got[0],target)
    return got[1]/2


def main():
    for b in (23,24,25):
        base,lam,lim = threshold(b)
        print("b",b,"old loss threshold, initial shadow price",float(base/2),float(lam))
        sweep = [costs(b,lam+(lim-lam)*j/500) for j in range(1,500)]
        ok = [s for s in sweep if s is not None]
        assert all(a[0]<c[0] for a,c in zip(ok,ok[1:]))
        print(len(ok),"feasible dual points, max covered fraction",float(ok[-1][0]/base))
        for f in [".25",".1",".01",".001",".0001","1e-6","1e-10","1e-20"]:
            fraction = D(f)
            if fraction > ok[-1][0]/base:
                continue
            y = solve(b,fraction)
            slope = (y/solve(b,fraction/10)).log10()
            print(f, "gain %.9g  power over next decade %.6f"%(y,slope))
        expected = {23:1,24:4/3,25:2}[b]
        assert abs(float(slope)-expected)<1e-5


if __name__ == "__main__":
    main()
