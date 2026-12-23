"""Independent auditor of previously scored route histories. Does not import port/tests."""
import csv
from pathlib import Path
from statistics import mean, stdev
import numpy as np
from scipy.stats import t

HERE = Path(__file__).resolve().parent
M = 24
BASE = (.10, .45)
WIDE = (.20, .90)
BANDS = (.50, .60)
N = 2048
D = 4096
SAMPLES = 40
FIRST = 1164510


def records(name):
    with (HERE.parent / (name + '.csv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def work(seed, n):
    """Direct pair averaging of remaining service premiums and lamp coefficient."""
    rng = np.random.default_rng([seed, 991])
    increments = rng.uniform(-.35, .35, (M, n))
    owing = 1 + increments - increments.mean(1, keepdims=True)
    order = rng.random((M, 1440 // n, n)).argsort(2)
    d = np.zeros(M)
    row = np.arange(M)
    for jobs in order.reshape(M, 1440).T:
        old = owing[row, jobs]
        owing[row, jobs], d = .8*old + .2*d, .2*old + .8*d
    return np.max(abs(d - n/(n+1)))


def shifts(seed, probs, count, key):
    rng = np.random.default_rng([seed, 528, key])
    needed = rng.uniform(size=(M, 2, count)) < np.array(probs)[None, :, None]
    u = rng.uniform(size=needed.shape)
    if probs == BANDS:
        fee = np.select([u <= .4, u <= .6], [1.25*u, 5*u-1.5], default=1.25*u+.75)
    else:
        fee = 2*u
    return needed, fee


def integrate(probs, x, only_needed=False):
    """Integrate fees directly within each density band, not by a polynomial formula."""
    z = np.zeros_like(x, dtype=float)
    for need in ([1] if only_needed else [0, 1]):
        chance = np.array(probs)[None, :] if need else 1-np.array(probs)[None, :]
        for j, density in enumerate((.8, .2, .2, .8) if probs == BANDS else (.5,)*4):
            l = max(need, j/2)
            width = np.maximum(0, np.minimum(need+x, (j+1)/2)-l)
            z += chance * density * width * (2*need - l - width/2)
    return z


def grid(seed, probs, count, key, histories):
    """Sort additional purchases, then look up sums at every candidate threshold."""
    needs, fees = shifts(seed, probs, count, key)
    levels = np.array([n/(n+1)*np.linspace(0., 1., 61) for n in histories])
    arrays = np.empty((M, 2, 3, len(levels), 61))
    for a, b in np.ndindex(M, 2):
        gap = fees[a, b]-needs[a, b]
        ids = np.flatnonzero((gap >= 0.) & (gap < 1.))
        ids = ids[np.argsort(gap[ids])]
        s = gap[ids]
        need = needs[a, b, ids]
        number = np.searchsorted(s, levels)
        def add(v):
            return np.r_[0., np.cumsum(v)][number]
        arrays[a, b] = np.array([add(need-s), number*levels[:, -1:]-add(s),
                                  add(need*(1-s))])/count
    return dict(zip(histories, arrays.transpose(3, 2, 0, 1, 4)))


def read(table, policy):
    return np.take_along_axis(table, policy[..., None], axis=-1).squeeze(-1)


def replay(n, probs, train, test, tunable):
    d = n/(n+1)
    levels = np.linspace(0., d, 61)
    salary, grade, _ = train
    work, marks, gated = test
    fee = .0005 if probs == BANDS else .001
    def best(values):
        return values.argmax(-1) if tunable else 60*(values[..., -1] > 0)
    new = best(salary)
    fixed = np.broadcast_to(best(salary.sum(1))[:, None], new.shape)
    legacy = best(grade)
    lift = grade[..., -1] - read(grade, new)
    veto = np.where(lift <= 0, new, 60)
    options = [np.full_like(new, 60), fixed, np.zeros_like(new), veto, new, legacy]
    costs = np.array([0., 0., 0., fee, 2*fee, fee])
    def book(data):
        return np.array([read(data, opt).mean(1) for opt in options]).T - costs
    y = book(work)
    choice = y.argmax(1)
    exact = np.array([integrate(probs, levels[opt]).mean(1) for opt in options]).T - costs
    holder = book(marks).argmax(1)
    bid = levels[np.asarray(options)[choice, np.arange(M)]]
    payback = lift > .0025
    gain = integrate(probs, levels[new])-integrate(probs, np.full(new.shape, d))
    bought = choice == 4
    gate = gated[..., -1].mean(1)
    gate_true = integrate(probs, np.full(new.shape, d), True).mean(1)
    return dict(
        learned=d, full=y[:, 0].mean(), private=(bid > .08).mean(), elect=bought.mean(),
        news_exact=np.mean(exact[:, 4]-exact[:, 1]+2*fee),
        binding=np.mean(bought & (holder != 4)),
        binding_good=np.mean(bought & (exact[:, 4] > exact[:, :4].max(1))),
        mandate=np.mean(y[:, 4]+fee-np.delete(y, 4, axis=1).max(1)),
        joint=np.mean(bought & (y[:, 4] > .003) & payback[:, 0] &
                      (gain[:, 0] > .0025) & (bid[:, 1] > .08)),
        reverse_high=np.mean(payback[:, 1]),
        gate_gain=np.mean(gate-y.max(1)), gate_costly=np.mean(gate > y.max(1)+.055),
        _against_all=np.mean(bought & (exact[:, 4] > np.delete(exact, 4, axis=1).max(1))),
        _gate=gate, _true=gate_true, _early=y, _exact=exact, _new=levels[new])


def appeal(seed, n, outcome, reliability):
    """Separate late decisions. Measure the real amendment on ordinary work days too."""
    d = n/(n+1)
    x = outcome['_new']
    q = np.asarray(BASE)[None, :]
    def judge(count, key):
        needs, cost = shifts(seed, BASE, count, key)
        error = np.random.default_rng([seed, 355, key]).random(cost.shape) >= reliability
        report = needs ^ error
        extra = (cost < needs+d) & ~(cost < needs+x[..., None])
        delta = np.empty((M, 2, 2))
        owner = np.empty_like(delta)
        for bit in (0, 1):
            offered = extra & (report == bit)
            delta[:, :, bit] = ((2*needs-cost)*offered).mean(2)
            owner[:, :, bit] = ((needs+d-cost)*offered).mean(2)
        return delta, owner
    train, original = judge(N, 119)
    assess, _ = judge(D, 231)
    def review(votes):
        realized = (assess*(votes > 0)).sum(2).mean(1)
        # Integrate added sales at margins of the two working rules.
        selected = np.zeros_like(x)
        real = np.zeros_like(x)
        for need in (0, 1):
            priority = np.where(need, q, 1-q)
            grant = ((votes[:, :, need] > 0)*reliability +
                     (votes[:, :, 1-need] > 0)*(1-reliability))
            selected += priority * grant
            real += priority * grant * (d-x)/2 * (need-(x+d)/2)
        return realized, real.mean(1), selected.mean(1)
    old, old_true, _ = review(original)
    new, new_true, rate = review(train)
    paid = outcome['_early']
    real = outcome['_exact']
    market = np.column_stack((paid[:, :3], paid[:, 4]+.001+old, paid[:, 4], paid[:, 4]+new-.005))
    population = np.column_stack((real[:, :3], real[:, 4]+.001+old_true, real[:, 4], real[:, 4]+new_true-.005))
    chosen = market.argmax(1)
    ask = chosen == 5
    eligible = (train[:, :, 0] <= 0) & (train[:, :, 1] > 0) & (x+.10 < d)
    also_charge_old = market.copy()
    also_charge_old[:, 3] -= .006
    sym = also_charge_old.argmax(1)
    return dict(ask=ask.mean(), better=np.mean(ask & (new_true > .005)),
                exercised=np.mean(ask[:, None] & eligible), credit_gap=(new_true-old_true).mean(),
                _day_rate=np.mean(rate * ask), _change=np.sum(chosen != sym),
                _market=market, _population=population)


def panel(seed, probs, ns, left=N, right=D):
    school = grid(seed, probs, left, 13, ns)
    purchase = grid(seed, probs, right, 57, ns)
    return {('T' if tune else 'B')+str(n):
            replay(n, probs, school[n], purchase[n], tune)
            for tune in (False, True) for n in ns}


def batch(seed):
    base = panel(seed, BASE, [1, 4, 12])
    wide = panel(seed, WIDE, [1, 12])
    brief = panel(seed, BASE, [12], 32, 64)
    many = panel(seed, BANDS, [2, 4, 6], 16384, 16384)
    few = panel(seed, BANDS, [2, 4], 256, 256)
    a, b = base['B1'], base['B12']
    small, large = base['T1'], base['T12']
    responses = {n: appeal(seed, 12, large, n/100) for n in (50, 75, 90, 100)}
    narrow = appeal(seed, 1, small, .90)
    final = responses[100]
    contrasts = dict(
        broad_price=b['learned']-a['learned'], wants_full=a['full'], wants_none=-b['full'],
        whole_flip=a['private']-b['private'], right_vanishes=a['elect']-b['elect'],
        opposite_history=wide['B12']['news_exact']-wide['B1']['news_exact'],
        tuning=large['private']-b['private'],
        tuning_plateau=.001-abs(large['news_exact']-small['news_exact']),
        reversal=large['reverse_high']-small['reverse_high'], agency=large['joint'],
        new_appraiser=large['binding'], advantage=large['binding_good'],
        price_of_commitment=large['mandate'], application=large['gate_gain'],
        no_gate_purchase=1-large['gate_costly'],
        experience=large['binding_good']-brief['T12']['binding_good'],
        premature=brief['B12']['elect']-b['elect'], evidence=final['ask']-responses[50]['ask'],
        helpful_undo=final['better'], targeted=final['exercised'], different_grades=final['credit_gap'],
        notice=responses[90]['ask']-responses[75]['ask'],
        less_complete=responses[90]['ask']-narrow['ask'],
        bands_drop=many['T2']['news_exact']-many['T4']['news_exact'],
        bands_revival=many['T6']['news_exact']-many['T4']['news_exact'],
        bands_trap=few['T4']['elect']-many['T4']['elect'],
        bands_correction=many['T2']['binding_good']-few['T2']['binding_good'])
    # Compare with all offers, even those omitted from the assessment of the favorable result.
    learned = large['_gate']
    truth = large['_true']
    early = large['_early'].max(1)
    mature = np.maximum(early, final['_market'].max(1))
    best = np.maximum(large['_exact'].max(1), final['_population'].max(1))
    # Compare against all six initial rules and all six final alternatives.
    assert (large['_exact'].argmax(1) == 4).all()
    assert (final['_market'].argmax(1) == 5).all()
    assert (final['_population'].argmax(1) == 5).all()
    checks = dict(early=early.mean(), early_true=large['_exact'].max(1).mean(),
                  gate=learned.mean(), gate_true=truth.mean(), both=mature.mean(), both_true=best.mean(),
                  late_share=final['_day_rate'], extra_cost_changes=sum(x['_change'] for x in responses.values()),
                  buy_early=np.mean(learned > early+.03), buy_both=np.mean(learned > mature+.03),
                  buy_both_true=np.mean(truth > best+.03),
                  buy_early_true=np.mean(truth > large['_exact'].max(1)+.03),
                  gate_even_if_binding=np.mean(learned > early+.001),
                  updated=np.mean(learned > mature+.055), against_all=large['_against_all'],
                  largest=(learned-mature).max(), smallest=(learned-mature).min())
    return contrasts, checks


def main():
    for n in (1, 2, 3, 4, 6, 12):
        assert max(work(seed, n) for seed in range(FIRST, FIRST+SAMPLES)) < 1e-11
    saved = records('blocks')
    assert [int(x['seed']) for x in saved] == list(range(FIRST, FIRST+SAMPLES))
    contrasts, checks = zip(*(batch(seed) for seed in range(FIRST, FIRST+SAMPLES)))
    worst = {}
    for key in contrasts[0]:
        errors = [abs(x[key]-float(ref[key])) for x, ref in zip(contrasts, saved)]
        worst[key] = max(errors)
    print('Worst block difference:', max(worst.values()))
    cutoff = t.isf(.025/len(contrasts[0]), SAMPLES-1)
    assert len(contrasts[0]) == len(records('tests')) == 27
    for row in records('tests'):
        key = row['test']
        values = [float(block[key]) for block in contrasts]
        center = mean(values)
        width = stdev(values)*cutoff/np.sqrt(SAMPLES)
        assert abs(center-float(row['value'])) < 1e-9, key
        assert abs(center-width-float(row['low'])) < 1e-9, key
        assert abs(center+width-float(row['high'])) < 1e-9, key
        assert (center-width > float(row['required'])) == int(row['passed']), key
    print('All 27 centers, intervals, and margin decisions matched.')
    print('metric, mean, smallest batch statistic, largest batch statistic')
    for key in checks[0]:
        values = [x[key] for x in checks]
        print(key, np.mean(values), np.min(values), np.max(values))
    assert max(worst.values()) < 1e-9
    print('Exact simultaneous lower bound for a uniform success in 960 histories:',
          (.025/27)**(1/(M*SAMPLES)))


if __name__ == '__main__':
    main()
