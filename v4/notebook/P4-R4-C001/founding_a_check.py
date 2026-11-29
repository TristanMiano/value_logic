"""How strongly must current offices value a successor to found a joint test?"""
from changing_a_checker import advance, move, planner


def advantage(hazards, fee, d, horizon):
    # Compare starting the pair now with the baseline of never paying. From a
    # blank stationary prior a profitable plan can be moved forward one date.
    plan = planner(hazards,fee,discount=d)
    baseline = sum(.5*d**t for t in range(horizon-1))
    gains = []
    for action in ("reference","live"):
        value = -fee
        for y in (-1,1):
            w,b = move((0.,0.,0.),action,y)
            value += w*d*(plan(advance(b,hazards),horizon-1)[0]-baseline)
        gains.append(value)
    plan.cache_clear()
    return max(gains)


def critical(h, n, fee):
    lo,hi = 0.,1.
    assert advantage(h,fee,hi,n) > 0
    for _ in range(32):
        mid = (lo+hi)/2
        if advantage(h,fee,mid,n) > 0:
            hi = mid
        else:
            lo = mid
    return hi


if __name__ == "__main__":
    for hazards in ((0.,0.),(.02,.1),(.1,.02)):
        analytic = .02/(.125*(1-2*hazards[1])-.02)
        estimates = [critical(hazards,n,.02) for n in (2,4,6)]
        assert abs(estimates[0]-analytic)<1e-9
        print(hazards,"founding weight, horizons 2,4,6",*[round(d,7) for d in estimates])
        g = .125*(1-2*hazards[1])
        print("downstream fee option value at .02, U[0,.20], U[0,1]",
              g-.02,g*g/(2*.2),g*g/2)
