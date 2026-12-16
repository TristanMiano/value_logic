"""Give a passive reader an oracle as soon as it could observe a departure."""
import numpy as np
from school import baseline, gross, M, steady
from portfolio import BASE, LIST, file_rate, prospective, clients


def prefix(v):
    return np.r_[0., np.cumsum(v)]


def ceiling(z, floor, k, fee=BASE, count=True):
    """Maximum passive profit above local, in the augmented experiment.

    z includes equally likely types for a single goal. A reader sees an arbitrarily
    long retention-start history above floor. Then k iid full-price observations.
    Maximum of no change, a fresh price rule and (optional) an informed
    count-preserving reform. No further signal before precommitment.
    """
    l, _, _, v, _ = z.T
    order = np.argsort(l)
    n = len(v)
    a = l[order]
    old = baseline(z)[order]
    w, p, s = steady(z)
    value = v[order]
    oracle = np.maximum(gross(value, value)-old-fee, 0)
    # For a shared price rule only the conditional mean matters.
    size = np.arange(n+1)
    mu = prefix(value)/np.maximum(1, size)
    income = gross(mu,mu)*size-prefix(old)-fee*size
    reorder = prefix(s[order]-fee) if count else np.zeros_like(income)
    opaque = np.maximum.reduce((income, reorder, np.zeros_like(income)))
    if count:
        # Even a type-specific sorting license cannot beat the fully informed rule.
        assert np.all(s[order]-fee<=oracle+1.e-10)
    block = np.searchsorted(a, floor, side="right")
    # The opaque group contains cases whose l is no larger than the minimum
    # trial price, capped at the historical floor. Probability of at least i
    # opaque types equals Pr(min>=l_i), including ties. At zero trials keep all.
    tail = np.r_[1., (1-a[:block]/M)**k, 0.]
    mass = tail[:-1]-tail[1:]
    assert np.min(mass)>-1e-12 and abs(mass.sum()-1)<1.e-10
    bound = (opaque+oracle.sum()-prefix(oracle))/n
    assert np.all(np.diff(bound)<=1.e-10)
    return dict(limit=mass@bound[:block+1], oracle=oracle.mean(),
                dark=mass@size[:block+1]/n, skip=mass@(opaque[:block+1]==0),
                ideal_sort=mass@reorder[:block+1]/n,
                best_cut=mass@income[:block+1]/n)


def act_value(model, z, bit):
    _, no, yes = model.quotes[1]
    assert no<0 and yes>=0
    return (gross(yes,z[...,3])-baseline(z)-BASE)*bit


def experiment(old, test, floors=(0., .02, .04), lengths=(0,1,8,32,128)):
    models = clients(old)
    for i, model in enumerate(models):
        z = test[:, :, i].reshape(-1,5)
        q, _, _ = model.quotes[1]
        active = act_value(model, z, z[:,1]>q).mean()
        for f in floors:
            for k in lengths:
                lim = ceiling(z, f, k)
                yield dict(sign=i, floor=f, k=k, quote=q, after=.875*active-LIST[4],
                        margin=.875*(active-lim["limit"])-LIST[4],
                        cut=.875*(active-ceiling(z,f,k,count=False)["limit"])-LIST[4],
                        frozen=(z[:,0]<=f).mean(), **lim)

def positive_area(start, end, a, b):
    """Integrate max(a+b*c,0) piecewise. General b including zero."""
    y0, y1 = a+b*start, a+b*end
    x = np.maximum(y0,0.)
    y = np.maximum(y1,0.)
    triangle = .5*(end-start)*(x+y)
    # If signs differ only the positive portion of the interval is used.
    den = np.abs(y0)+np.abs(y1)
    part = np.divide(x+y, den, out=np.zeros_like(x+y), where=den>0)
    return triangle*part


def by_case(z, fee=BASE):
    """Average gain if current price, incoming practice and provisional action
    are public before deciding. Pay the fee only on changed offers.
    """
    if len(z)==0:
        return 0.
    _, p, _ = steady(z)
    profit = 0.
    for state, mass in enumerate([1-p,p]):
        order = np.argsort(z[:,state])
        value = z[order,3]
        cuts = np.r_[0.,z[order,state],M]
        before = prefix(mass[order])
        below = prefix(value*mass[order])
        for action, prob, weight in [(0,before,below),(1,before[-1]-before,below[-1]-below)]:
            sign = 1-2*action
            a = sign*weight-fee*prob
            profit += positive_area(cuts[:-1],cuts[1:],a,-sign*prob).sum()
    return profit/(M*len(z))


def known(z, fee=BASE):
    _, p, _ = steady(z)
    value = z[:, 3]
    result = np.zeros_like(p)
    for state, mass in enumerate([1-p,p]):
        cut = z[:, state]
        gain = positive_area(np.zeros_like(cut),cut,-value-fee,1.)
        gain += positive_area(cut,np.full_like(cut,M),value-fee,-1.)
        result += mass*gain/M
    return result


def case_experiment(old, test):
    for i, model in enumerate(clients(old)):
        q, _, _ = model.quotes[1]
        z = test[:, :, i].reshape(-1,5)
        yes = z[:,1]>q
        ideal = known(z)
        current = by_case(z)
        split = sum(d.mean()*by_case(z[d]) for d in (yes,~yes))
        for floor in (0.,.02,.04,.08,.15):
            d = z[:, 0]<=floor
            oracle = (ideal*~d).mean()+d.mean()*by_case(z[d])
            after = (ideal*~d).mean()+sum(a.mean()*by_case(z[a]) for a in (yes&d,~yes&d))
            yield dict(sign=i, floor=floor, no_history=current, plus_bit=split,
                       augmented=oracle, augmented_bit=after, informed=ideal.mean(),
                       with_fee=after-oracle-LIST[4])


if __name__=="__main__":
    from pathlib import Path
    import sys
    from school import save
    tmp, out = map(Path, sys.argv[1:])
    old = np.load(tmp/"development.npy")[1,:,:2]
    test = np.load(tmp/"buyers.npy")[0,192:,:2]
    save(out/"reach_early.csv", experiment(old, test, (0.,.01,.02,.03,.04,.05,.075,.10,.13),
                                         (0,1,2,3,4,5,6,7,8,16,32,128)))
    save(out/"reach_late.csv", case_experiment(old, test))
