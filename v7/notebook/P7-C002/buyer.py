"""Learn which evidence contract to buy from only the deployed service."""
import numpy as np
from portfolio import BASE, LIST, EVIDENCE, NAMES, clients, prospective, fresh

K = len(NAMES)
ORIGIN = K-1
EXIT = NAMES.index("exit")
BINARY = EVIDENCE & (np.arange(K) != NAMES.index("solve"))


def schedule(rng, pairs, horizon, public=False):
    # Fresh schools and price schedules for each side. Allow an exact paired fork.
    shape = (horizon, pairs, 2)
    scale = rng.choice([.5, 1., 2.], size=shape+(1,))
    if public:
        scale = np.repeat(scale[:, :, :1], 2, 2)
    fees = np.broadcast_to(LIST, shape+(K,)).copy()*scale[..., :1]
    fees[..., ORIGIN] = .00005
    return fees


def scenarios(train, schools, rng, pairs, horizon, length=1, common=False, size=32):
    """Calibration, then IID private schools from a finite empirical market."""
    models = clients(train, length)
    shifts = (horizon, pairs, 2)
    source = rng.integers(len(schools), size=shifts)
    sponsor = rng.integers(2, size=shifts)
    if common:
        source[:, :, 1] = source[:, :, 0]
        sponsor[:, :, 1] = sponsor[:, :, 0]
    gross = np.empty(shifts+(K,))
    base = np.empty(shifts)
    activated = np.empty_like(gross, bool)
    for j in range(0, horizon, 16):
        sl = slice(j, j+16)
        index = source[sl], sponsor[sl], np.arange(2)
        x = schools[index].reshape(-1, 2, 5)
        block = fresh(models, x, sponsor[sl].reshape(-1, 2), rng, size)
        for arr, values in zip((gross, base, activated), block):
            arr[sl] = values.reshape(arr[sl].shape)
    return gross, base, activated, schedule(rng, pairs, horizon)


def get(a, j):
    return np.take_along_axis(a, j[..., None], axis=-1)[..., 0]


def best(a, open_origin, inquiry=True):
    options = a.copy()
    if not open_origin:
        options[..., ORIGIN] = -np.inf
    if not inquiry:
        options[..., BINARY] = -np.inf
    return np.argmax(options, axis=-1)


def run(scenarios, seed, *, arrival, control=.125, inquiry=True,
        bonus=.0075, prior=.002, equal=False, removal=10**9):
    """One update per buyer per school. Pay for declines after hearing answers."""
    gross, base, activated, prices = scenarios
    horizon, pairs, _, k = gross.shape
    assert k == K
    rng = np.random.default_rng([93871, seed])
    # On matched deployment the unmodified reference stream consumes capacity.
    # The price of the diagnosis is fixed even when tested on a smaller share.
    fee = prices.copy()
    if equal:
        fee[..., 5:7] = fee[..., 4:5]
    arms = (1-control)*gross-fee
    count = np.zeros(gross.shape[1:])
    history = rng.normal(0, prior, count.shape)
    if control == 0:
        # Absolute returns have a school-specific intercept. Common prior for all.
        history += np.array([.224, .173])[None, :, None]
    choices = np.empty(base.shape, int)
    forecast = np.empty(gross.shape)
    for i in range(horizon):
        q = history/(1+count)
        forecast[i] = q
        optimism = bonus*np.sqrt(np.log(i+2)/(1+count))
        arm = best(q+optimism-fee[i], arrival<=i<removal, inquiry)
        choices[i] = arm
        # Only chosen net earnings and the known bill, plus the reference
        # stream if bought. No unchosen outcomes are used to update.
        earned = get(arms[i], arm)+base[i]
        report = earned+get(fee[i], arm)
        if control:
            report -= base[i]
        obs = np.arange(K) == arm[..., None]
        count += obs
        history += obs*report[..., None]
    return dict(choice=choices, income=get(arms, choices), fee=get(fee, choices),
                chosen=get(activated, choices), beliefs=forecast, last=history/(1+count))


def pilot(tmp, pairs=96, horizon=2048):
    a = np.load(tmp/"development.npy")[1, :, :2]
    rng = np.random.default_rng(3580)
    deck = scenarios(a[:48], a[48:], rng, pairs, horizon)
    for f, b in ((.125,.0075), (.125,.004), (0.,.04), (0.,.015)):
        series = run(deck, 35, arrival=horizon//2, control=f, bonus=b)
        nop = run(deck, 35, arrival=horizon//2, control=f, bonus=b, inquiry=False)
        print("reference", f, b)
        for i, j in [(0, 16), (horizon//2-64,horizon//2), (horizon-64,horizon)]:
            z = series["choice"][i:j]
            pay = series["income"][i:j]
            print("end", j, "arm %", np.round(np.bincount(z.ravel(), minlength=K)*100/z.size, 1),
                  "pair %", np.round([BINARY[z].all(-1).mean()*100, (z==EXIT).all(-1).mean()*100], 1),
                  "net", np.round([pay.mean()*1000,(pay-nop["income"][i:j]).mean()*1000],2))
    print("check", np.max(np.abs(deck[0].mean((0,1))-
                       prospective(clients(a[:48]), a[48:]).mean((0,1)))))


if __name__ == "__main__":
    from pathlib import Path
    import sys
    pilot(Path(sys.argv[1]))
