"""The keepers' families. P7-C012 · Codex (GPT-6).

Frequencies of service packages are exact. The evolving finite populations
and their pedigrees are stochastic. No simulation calls Numba.
"""
from dataclasses import dataclass
from itertools import product
from math import comb

import numpy as np

# Two operating seasons. Integer b*p for b = 4 and 12.
SEASONS = (.5, .75)
SIZE, YEARS, WINDOW = 64, 256, 48
STRENGTH, COST = 6., .06
FLIP = .01
# State (m, g, a, v, j, k): m monitored services, g inherited price,
# a learn, v veto when all off, j take salvage on alarm, k take otherwise.
# The set of m monitored services is a prefix. Roles are exchangeable.
DIMS = (5, 2, 2, 2, 2)
STRIDE = np.cumprod([1, *DIMS[::-1]])[::-1]


@dataclass(frozen=True)
class Setting:
    b: int
    sky: str = "ind"
    reproduce: str = "select"
    cost: float = COST
    flip: float = FLIP
    start: int = 0  # initial veto
    lock: bool = False  # prohibit veto mutation


def law(b, sky, p):
    """Probability of each active count. Conditional on count, shuffle services."""
    n = np.arange(b+1)
    base = np.array([comb(b,i)*p**i*(1-p)**(b-i) for i in range(b+1)])
    if sky == "ind":
        return base
    if sky in ("even", "odd"):
        # Tilt the probability of each atom with an alternating sign.
        tilt = .99 if sky == "even" else -.99
        return base + np.array([comb(b,i)*(-1)**i for i in range(b+1)])*tilt*base[0]
    if sky != "swap" or b not in (4,12):
        raise ValueError("Unsupported coast")
    # Preserve both moments of count, swapping its zero atom with the other b.
    z = (1-p)**(16-b)
    mu, var = int(b*p), b*p*(1-p)
    d = 1 if b == 4 else 2
    w = (var-z*mu**2)/d**2
    out = np.zeros_like(n, dtype=float)
    out[0], out[mu] = z, 1-z-w
    out[mu-d], out[mu+d] = (w-z*mu/d)/2, (w+z*mu/d)/2
    return out


def lessons(b, fraction):
    """Mean extra receipts using light on four paired practice occasions."""
    # Each purpose is served 4*fraction times. Prices are refunded in practice.
    active = (np.arange(4)[:,None] + np.arange(b)) % 4 < 4*fraction
    return (4 * active.mean(axis=1)).mean()


def decode(b):
    return np.asarray(list(product(range(b+1), *(range(d) for d in DIMS)))).T


def quote(cfg, state, active_seen, alarm, practice):
    m, g, a, veto, j, k = state
    price = a * practice + (1-a) * g
    return (1-veto*alarm) * (4*active_seen + (cfg.b-m)*price) / cfg.b


def probes(cfg, state):
    """Tests on copies, no effect on heredity. Fees are settled in project units."""
    b = cfg.b
    m, g, a, veto, j, k = state
    before, after, high = (quote(cfg, state, 0, 1, lessons(b, p))
                           for p in (0., *SEASONS))
    knows = (j == 1) & (k == 0)
    new = (before == 0) & (after > .5)
    return {
        "m":m, "learn":a, "veto":veto, "salvage":knows,
        "before":before, "adult":after, "summer":high,
        "raises":after-before, "pays":after>.5, "new":new,
        "joint":new & knows,
    }


def table(cfg):
    """Enumerate genomes and integrate over work, weather and fees exactly.

    Expected loss vs a keeper buying just when material gains cover the fee.
    An alarm-using salvage trade earns .50 on alarm, loses .50 otherwise.
    Equal numbers of each kind in the separate salvage market.
    """
    b = cfg.b
    state = decode(b)
    m, g, a, veto, j, k = state
    unobserved = b-m
    raw, potential = 0., 0.
    for p in SEASONS:
        price = a*lessons(b, p)+(1-a)*g
        base = (16*unobserved*p*(1-p) + (unobserved*(4*p-price))**2) / b**2
        bonus = law(b, cfg.sky, p)[0]*(unobserved*price/b)**2
        raw += base/(8*len(SEASONS))
        potential += bonus/(8*len(SEASONS))
    trade_loss = raw-veto*potential
    loss = trade_loss + cfg.cost*m + .25*(1-j+k)
    stats = probes(cfg, state)
    stats.update(loss=loss, trade=trade_loss, repair=potential*(1-veto))
    return state, np.exp(-STRENGTH*loss), stats


def draw(keys):
    """Independent histories, common draws across arms within each key."""
    u = np.empty((YEARS,7,len(keys),SIZE))
    for i,key in enumerate(keys):
        u[:,:,i,:] = np.random.Generator(np.random.PCG64DXSM(int(key))).random((YEARS,7,SIZE))
    return u


def offspring(weight, uniform):
    """Categorical draws within each row by inverse transform."""
    dist = weight.cumsum(axis=1)
    dist /= dist[:,-1:]
    offset = np.arange(len(dist))[:,None]
    # Clamp uniform+offset after rounding, retaining a draw in the right row.
    u = np.minimum(offset + uniform, np.nextafter(offset+1., offset))
    index = np.searchsorted((dist+offset).ravel(), u, side="right")
    return index - SIZE*offset


def move(x, u, limit, change):
    return np.clip(x+(u < change/2)-(u > 1-change/2), 0, limit)


def mutate(state, u, cfg):
    m, g, a, veto, j, k = state
    child = (move(m, u[0], cfg.b, .1), move(g, u[1], 4, .05),
             a^(u[2] < .025), veto^(u[3] < (0 if cfg.lock else cfg.flip)),
             j^(u[4] < FLIP), k^(u[5] < FLIP))
    return sum(s*x for s,x in zip(STRIDE, child))


def population(cfg, draws):
    """Evolve a batch of populations. Average final-window diagnostics per history."""
    state, weights, stats = table(cfg)
    n = draws.shape[2]
    group = np.arange(n)[:,None]
    ids = np.full((n,SIZE), STRIDE[3]*cfg.start, dtype=int)
    origin = np.broadcast_to(np.arange(SIZE), ids.shape)
    counts = np.zeros((n,len(weights)), dtype=int)
    steps = []
    for t,u in enumerate(draws):
        if cfg.reproduce == "select":
            par = offspring(weights[ids], u[0])
        elif cfg.reproduce == "equal":
            par = np.broadcast_to(np.arange(SIZE), ids.shape)
        elif cfg.reproduce == "drift":
            par = (u[0]*SIZE).astype(int)
        else:
            raise ValueError("Unknown continuation law")
        ids = mutate(state[:,ids[group,par]], u[1:], cfg)
        origin = origin[group,par]
        if t+1 in (1,4,16,64,128,YEARS):
            step = {k:v[ids].mean(axis=1) for k,v in stats.items()}
            step["founders"] = 1+(np.diff(np.sort(origin),axis=1)>0).sum(axis=1)
            steps.append((t+1,step))
        if t >= YEARS-WINDOW:
            np.add.at(counts, (group,ids), 1)
    avg = {k:(counts*v).sum(axis=1)/(SIZE*WINDOW) for k,v in stats.items()}
    assert (counts.sum(axis=1)==SIZE*WINDOW).all()
    return avg, steps


def trials(settings, keys, block=24):
    out, traces = {}, {}
    for start in range(0,len(keys),block):
        u = draw(keys[start:start+block])
        for label,cfg in settings.items():
            avg, steps = population(cfg, u)
            for k,v in avg.items():
                out.setdefault((label,k), []).extend(v)
            for t,step in steps:
                for k,v in step.items():
                    traces.setdefault((label,t,k), []).extend(v)
    return ({k:np.asarray(v) for k,v in out.items()},
            {k:np.asarray(v) for k,v in traces.items()})


ARMS = {
    "one":Setting(1),
    "four":Setting(4),
    "twelve":Setting(12),
    "four_rare":Setting(4, "swap"),
    "twelve_usual":Setting(12, "swap"),
    "even":Setting(4, "even"),
    "odd":Setting(4, "odd"),
    "drift":Setting(12, reproduce="drift"),
    "equal":Setting(12, reproduce="equal"),
    "cheap":Setting(12, cost=0),
    "veto_start":Setting(12, start=1),
    "tilt_start":Setting(4, "even", start=1),
    "equal_four":Setting(4, reproduce="equal"),
    "drift_four":Setting(4, reproduce="drift"),
}


if __name__ == '__main__':
    import sys
    if sys.argv[1:] != ["pilot"]:
        raise SystemExit("Use coast.py pilot or the frozen scoring program")
    means, _ = trials(ARMS, np.arange(24))
    print("setting",*probes(Setting(4),decode(4)), "loss trade repair")
    for name in ARMS:
        print(name,*[round(v.mean(),4) for (arm,k),v in means.items() if arm==name])
