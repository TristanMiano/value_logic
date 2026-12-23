"""Study and contrast definitions. No scores from new seeds without --fresh."""
from pathlib import Path
import argparse
import csv
import numpy as np
from scipy.stats import t, beta

from harbor import D, FILES, TEST, RATES, deploy, practice, docket, hire, surplus, train

DEST = Path(__file__).resolve().parent
FIRST, COUNT = 618700, 96
GRID = (0., .25, .5, .75, 1.)


def sample(rng):
    return rng.integers(2**62)


def season(a, seed):
    rng = np.random.default_rng(seed)
    crew = train(rng, a)
    assert np.all(np.diff(crew.odds) > 0)
    # Familiar contracts and new private decisions, no updating during test.
    oracle = [0., .5, .5**a, (2/3)*(.75**a)]
    opening = sample(rng)
    used = crew.work(crew.pay)
    wages = surplus(crew.prior, 1.5)
    buyer = hire(wages, 4)
    cheaper = hire(wages)
    early = deploy(np.random.default_rng(opening), a, used, 0, 0)
    direct = deploy(np.random.default_rng(opening), a, crew.direct, 0, 0)
    actual = surplus(early[:, :2], 1.5)
    gain = actual - actual[0]
    quote = wages[1:4] - wages[0] + .10
    first = dict(public=gain[1]+.10, sealed=gain[2]+.10, partial=gain[3]+.10,
                 peak_gain=gain[buyer], appointment=float(buyer != 0),
                 signal=float(buyer == {1: 2, 2: 3, 3: 1}[a]),
                 pledge=float(cheaper >= 4), saved=actual[cheaper]-actual[buyer],
                 refuse=float(quote.max() <= .40),
                 work_error=np.max(abs(early[:4, 2] - oracle)),
                 direct_error=np.max(abs(direct[:4, 2] - oracle)),
                 fit_error=np.max(abs(wages-actual)))
    # Same choice under much shorter earlier experience.
    thin = train(rng, a, n=64)
    thin_buyer = hire(surplus(thin.prior, 1.5), 4)
    thin_first = deploy(np.random.default_rng(opening), a, thin.work(thin.pay), 0, 0)
    thin_net = surplus(thin_first[:, :2], 1.5)
    exact = deploy(np.random.default_rng(opening), a, D*np.stack([RATES]*2), 0, 0)
    net_exact = surplus(exact[:, :2], 1.5)
    first.update(timing_loss=net_exact[buyer]-net_exact[thin_buyer],
                 windfall=thin_net[thin_buyer]-net_exact[thin_buyer],
                 worker_loss=exact[thin_buyer, 3]-thin_first[thin_buyer, 3],
                 remaining=net_exact[buyer]-actual[buyer],
                 thin_signal=float(thin_buyer == {1: 2, 2: 3, 3: 1}[a]),
                 thin_gain=thin_net[thin_buyer]-thin_net[0])
    # New offices. Trials at previous employers are the only observations of response.
    cells = []
    for missing in GRID:
        for waiver in GRID:
            room = docket(rng, missing, waiver, FILES)
            radio = docket(rng, missing, waiver, FILES)
            court = crew.work(room)
            scene = sample(rng)
            other_cut = practice(rng, missing, waiver)
            value = rng.uniform(1.25, 1.95)
            model = surplus(crew.forecast(radio), value)
            rival = surplus(crew.forecast(radio, rival=True), value)
            old = surplus(crew.prior, value)
            chosen, other, stale = map(hire, (model, rival, old))
            assert waiver or np.array_equal(model, rival)
            live = deploy(np.random.default_rng(scene), a, court, missing, waiver)
            coached = deploy(np.random.default_rng(scene), a, other_cut, missing, waiver)
            net = surplus(live[:, :2], value)
            alternate = surplus(coached[:, :2], value)
            row = dict(a=a, missing=missing, waiver=waiver, price=value,
                       old=float(chosen == 0), broad=float(1 <= chosen <= 3),
                       pledge=float(chosen >= 4), gain=net[chosen]-net[0],
                       broad_rival=float(1 <= other <= 3), pledge_rival=float(other >= 4),
                       loss=net.max()-net[chosen], rival_loss=net.max()-net[other],
                       stale_loss=net.max()-net[stale],
                       mae=np.mean(abs(model[1:4] - net[1:4])),
                       rival_mae=np.mean(abs(rival[1:4] - net[1:4])),
                       practice_loss=alternate.max()-alternate[chosen],
                       practice_rival_loss=alternate.max()-alternate[other],
                       practice_mae=np.mean(abs(model[1:4] - alternate[1:4])),
                       work=live[1, 2], report=live[1, 0], bill=live[1, 1],
                       public=net[1]-net[0], broad_best=net[1:4].max()-net[0],
                       pledge_best=net[4:].max()-net[0])
            cells.append(row)
    # Match expected light under accurate odds. Check the actual discrepancy below.
    x, y, z = rng.random((3, TEST))
    work = D*x**(1/a) < used[0, np.where(z < .5, 3, 0)]
    report = y < .1 + D*work
    vacant = docket(rng, 1, 1, FILES)
    effort = D*x**(1/a) < crew.work(vacant)[0, np.where(z < .45, 3, 0)]
    yes = y < .1 + D*effort
    assert not effort.any()  # zero sampled effect on light in both public cells
    matched = dict(report_gap=report.mean()-yes.mean(), bill_gap=(report & (z < .5)).mean()-(z < .45).mean())
    # No report is listed, no waiver is refused. Censor the worker's failed files only.
    w = docket(rng, 1, 1, FILES)
    public = docket(rng, 1, 1, FILES)
    hidden = w.copy()
    hidden[1] = 0.
    complete = crew.forecast(public)
    censored = crew.forecast(public, rival=True)
    baseline = hire(surplus(complete, 1.95))
    booked = hire(surplus(censored, 1.95))
    trial = sample(rng)
    clear = deploy(np.random.default_rng(trial), a, crew.work(w), 1, 1)
    blind = deploy(np.random.default_rng(trial), a, crew.work(hidden), 1, 1)
    earnings = surplus(blind[:, :2], 1.95)
    warning = dict(kept=float(baseline == 0), exploit=float(1 <= booked <= 3),
                   net=earnings[booked]-earnings[0],
                   loss_after=surplus(clear[:, :2], 1.95)[booked]-earnings[booked],
                   effort=blind[booked, 2]-clear[booked, 2], waste=clear[booked, 3]-blind[booked, 3],
                   worker=blind[booked, 3]-blind[0, 3])
    # The worker can instead register an exclusion BEFORE cost and signal.
    # Bids are binding and public to the other party. Registration reuses exactly
    # the well-known approval process, including all failures.
    full = hire(surplus(crew.prior, 1.95), 4)
    outside = hire(surplus(complete, 1.95), 4)
    # With no exclusion a worker can stay home, retaining the approval on failure.
    # Estimate entitlement without effort using independent decisions on both file types.
    free = crew.minimum(w)
    bid = crew.welfare[full] - free[outside]
    assured_bid = crew.welfare[full] - free[full]
    signed = deploy(np.random.default_rng(trial), a, used, 1, 0)
    terms = surplus(signed[:, :2], 1.95)
    live = surplus(clear[:, :2], 1.95)
    take = bid > .05
    warning.update(take=float(take), decline=float(assured_bid <= .05),
                   refuse_high=float(bid <= .32), purchased=float(take and full != 0),
                   private_bid=bid, assured_bid=assured_bid,
                   welfare=(signed[full, 3] - .05 - clear[outside, 3])*take,
                   founder=(terms[full] - live[outside])*take,
                   forfeit=clear[full, 3] - signed[full, 3],
                   lost_light=clear[full, 1] - signed[full, 1])
    return first, cells, matched, warning


def average(rows):
    return {k: np.mean([v[k] for v in rows]) for k in rows[0]}


def block(seed):
    rng = np.random.default_rng(seed)
    training, grid, controls, archive = zip(*(season(a, sample(rng)) for a in (1, 2, 3)))
    cells = [c for matrix in grid for c in matrix]
    results = dict(seed=seed)
    for a, row in enumerate(training, 1):
        results.update({k+str(a): v for k, v in row.items()})
    for prefix, group in [('base', training), ('field', cells), ('same', controls), ('blind', archive)]:
        results.update({prefix+'_'+k: v for k, v in average(group).items()})
    for title, miss, waive in [('new', 1., 0.), ('loose', 0., 1.), ('both', 1., 1.)]:
        low = average([c for c in cells if c['missing'] == miss and c['waiver'] == waive])
        results.update({title+'_'+k: v for k, v in low.items()})
    return results, cells


def contrasts(r):
    """Return (quantity, lower, upper) for means or (boolean, lower) for full-block rates."""
    return {
        'sealed minus public, linear': (r['sealed1']-r['public1'], .17, None),
        'partial minus sealed, quadratic': (r['partial2']-r['sealed2'], .012, None),
        'partial minus public, quadratic': (r['partial2']-r['public2'], .012, None),
        'public minus sealed, cubic': (r['public3']-r['sealed3'], .075, None),
        'effort error, main': (r['base_work_error'], None, .025),
        'effort error, direct': (r['base_direct_error'], None, .025),
        'full familiar choice sequence': (min(r['base_signal'], r['base_appointment'],
                                                r['base_pledge'], r['base_refuse']) == 1, .82),
        'net from appointment': (r['base_peak_gain'], .09, None),
        'gain from cheaper pledge': (r['base_saved'], .045, None),
        'timing accuracy over short practice': (r['base_signal']-r['base_thin_signal'], .25, None),
        'money over short practice': (r['base_peak_gain']-r['base_thin_gain'], -.035, .035),
        'timing benefit at true odds': (r['base_timing_loss'], .005, None),
        'founder gain from worker errors': (r['base_windfall'], .003, None),
        'broad when uncovered': (r['new_broad'] == 1, .55),
        'pledge if permissive, neither if both': (min(r['loose_pledge'], r['both_old']) == 1, .83),
        'forecast improvement': (r['field_rival_mae']-r['field_mae'], .15, None),
        'decision improvement': (r['field_rival_loss']-r['field_loss'], .06, None),
        'over familiar ranking': (r['field_stale_loss']-r['field_loss'], .012, None),
        'other worker decision gain': (r['field_practice_rival_loss']-r['field_practice_loss'], .06, None),
        'field loss': (r['field_loss'], None, .025),
        'matched report gap': (r['same_report_gap'], .38, None),
        'matched bill gap': (r['same_bill_gap'], -.008, .008),
        'adoption only with limited evidence': (min(r['blind_exploit'],r['blind_kept']) == 1, .83),
        'founder gain with limited evidence': (r['blind_net'], .13, None),
        'wasted effort at same appointment': (r['blind_waste'], .19, None),
        'worker gains relative to refusal': (r['blind_worker'], .20, None),
        'sign then decline under assurance': (min(r['blind_purchased'], r['blind_decline'],
                                                     r['blind_refuse_high']) == 1, .83),
        'worker benefit of signing': (r['blind_welfare'], .075, None),
        'founder benefit of signing': (r['blind_founder'], .24, None),
        'light lost holding review fixed': (r['blind_lost_light'], .09, None),
    }


def save(name, rows):
    with (DEST/name).open('w', encoding='utf8', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: (f'{x:.10g}' if isinstance(x, (int, float)) else x)
                             for k, x in row.items()})


def analyze(samples):
    panel = list(map(contrasts, samples))
    tests = []
    tail = .025 / len(panel[0])
    n = len(samples)
    for name, criterion in panel[0].items():
        x = np.array([p[name][0] for p in panel])
        m = x.mean()
        target = criterion[1]
        if len(criterion) == 2:
            wins = int(sum(x))
            lo = beta.ppf(tail, wins, n-wins+1) if wins else 0.
            hi = beta.isf(tail, wins+1, n-wins) if wins < n else 1.
            upper = None
            method = 'all three'
        else:
            e = t.isf(tail, n-1)*x.std(ddof=1)/np.sqrt(n)
            lo, hi = m-e, m+e
            upper = criterion[2]
            method = 'paired mean'
        passed = (target is None or lo > target) and (upper is None or hi < upper)
        tests.append(dict(test=name, statistic=method, mean=m, low=lo, high=hi,
                          above=target, below=upper, passed=int(passed)))
    return tests


def run(fresh):
    keys = range(FIRST, FIRST+COUNT) if fresh else range(1100, 1112)
    samples, cells = zip(*(block(k) for k in keys))
    tests = analyze(samples)
    for row in tests:
        print('{test:<41} {mean: .5f}  {low: .5f}, {high: .5f}  {passed}'.format(**row))
    if fresh:
        save('tests.csv', tests)
        save('blocks.csv', samples)
        save('registry.csv', [average(g) for g in zip(*cells)])
    else:
        for a in (1, 2, 3):
            out = [average(g) for g in zip(*cells) if g[0]['a'] == a]
            for c in out[::4]:
                print(a, *(f'{k}={c[k]:.3f}' for k in ('missing','waiver','broad','pledge','loss','rival_loss')))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--fresh', action='store_true')
    run(p.parse_args().fresh)
