"""Prospective first market. Report populations, not orders, as independent units."""
from pathlib import Path
import sys

import numpy as np
from scipy.stats import t
from buyer import scenarios, run, best, BINARY, ORIGIN, LIST, EXIT, K, NAMES
from portfolio import prospective, clients
from school import save

START, AFTER, END = 1024, 2048, 2560
N = 192
WINDOWS = (("early", 0, 16), ("all1", 0, START), ("late", START-64, START),
           ("all2", START, AFTER), ("open", AFTER-64, AFTER),
           ("return", END-64, END), ("full", 0, END))
CASES = dict(full={}, restricted=dict(inquiry=False), no_lookup=dict(arrival=END),
    raw=dict(control=0.), tuned=dict(control=0., bonus=.015), large=dict(control=0., bonus=.04),
    cheap=dict(equal=True), long=dict(length=128))
CUTS = dict(take=(.42, .20), exit=(.30, .10), net=(.0007, .0002),
            leave=(.40, .15), back=(.40, .08), match=(.0005, .0001),
            new=(.0009, .0001), start=(.002, .0008))


def se(x):
    return x.std(ddof=1)/np.sqrt(len(x))


def stats(samples):
    for key, (forecast, bar) in CUTS.items():
        v = samples[key]
        assert v.shape == (256 if key in ("new", "start") else N,)
        mean = v.mean()
        width = se(v)*t.ppf(1-.025/len(CUTS), len(v)-1)
        yield dict(name=key, n=len(v), forecast=forecast, minimum=bar, value=mean,
                   lo=mean-width, hi=mean+width, passed=int(mean-width>bar),
                   favorable=np.count_nonzero(v>1.e-12))


def pair_buys(z):
    return BINARY[z].all(-1).mean(0)


def prices(equal=False):
    fees = np.array([.5, 1., 2.])[:, None]*LIST
    fees[:, ORIGIN] = .00005
    if equal:
        fees[:, 5:7] = fees[:, 4:5]
    return fees


def windows(s, case, fee, enabled):
    for label, a, b in WINDOWS:
        z = s["choice"][a:b]
        gained = s["income"][a:b]
        paired = pair_buys(z)
        trials = BINARY[z]
        entered = s["chosen"][a:b]
        # A trial followed by no change incurs the full quote bill.
        refuse = trials & ~entered
        prior = s["beliefs"][a:b]
        confidence_free = best(prior-fee[a:b], True, enabled)
        blocked = (np.arange(a,b)<START) | (np.arange(a,b)>=AFTER) | (case=="no_lookup")
        confidence_free[blocked] = best((prior-fee[a:b])[blocked], False, enabled)
        gates = BINARY[confidence_free]
        pair = gained.mean(0)
        avg = pair.mean(1)
        yield dict(case=case, window=label, observations=z.size, gain=avg.mean(), se=se(avg),
                   lower=np.quantile(pair, .1), losses=(pair<0).mean(),
                   both_profit=(pair>0).all(-1).mean(), paid=s["fee"][a:b].mean(),
                   decline=refuse.mean(), query=trials.mean(), both=paired.mean(),
                   same=((z[..., 0]==z[..., 1]) & trials[..., 0]).mean(),
                   exit_pair=(z==EXIT).all(-1).mean(), identity=(z==ORIGIN).all(-1).mean(),
                   renew=(trials[1:] & trials[:-1]).mean(), greedy=gates.mean(),
                   greedy_both=gates.all(-1).mean(),
                   **{name:(z==i).mean() for i, name in enumerate(NAMES)})


def deployed(qq, table, control=.125, allow=True, equal=False, lookup=False):
    # Q-values after learning. Select at each independent license price.
    # table: new ID, teacher, sign, arm. Average equipped buyers within a school.
    fee = prices(equal)
    choice = best(qq[:, :, None, :]-fee, lookup, allow)  # pair, sign, price
    unit = []
    for j in range(3):
        weight = (choice[..., j, None]==np.arange(K)).mean(0)
        val = (1-control)*table-fee[j]
        unit.append((weight*val).sum(-1))
    return choice, np.mean(unit, 0)


def evaluate(tmp, out):
    old = np.load(tmp/"development.npy")[1, :, :2]
    bank, test = np.split(np.load(tmp/"buyers.npy")[0, :, :2], [N])
    assert test.shape == (256, 2, 2, 5)
    rows, challenges, greedy, comparison = [], {}, {}, {}
    trial_table = prospective(clients(old), test)
    # Preserve paired random numbers across menus and the longer-file fork.
    def deck(length):
        return scenarios(old, bank, np.random.default_rng(410705), N, END, length)
    draws = deck(1)
    for case, options in CASES.items():
        setting = dict(arrival=START, removal=AFTER)
        setting.update(options)
        length = setting.pop("length", 1)
        if length != 1:
            draws = deck(length)
        s = run(draws, 617, **setting)
        enabled = setting.get("inquiry", True)
        fee = draws[-1].copy()
        if setting.get("equal"):
            fee[..., 5:7] = fee[..., 4:5]
        rows.extend(windows(s, case, fee, enabled))
        z = s["choice"]
        mean = s["income"][:START].mean((0, 2))
        if case=="full":
            base = mean
            late, opened = pair_buys(z[START-64:START]), pair_buys(z[AFTER-64:AFTER])
            challenges["take"] = late-pair_buys(z[:16])
            challenges["exit"] = (z[START-64:START]==EXIT).all(-1).mean(0)
            challenges["leave"] = late-opened
            challenges["back"] = pair_buys(z[-64:])-opened
            comparison["late"] = late
            comparison["income"] = mean
            comparison["opened"] = opened
            comparison["returning"] = pair_buys(z[-64:])
        if case=="restricted":
            challenges["net"] = base-mean
        if case=="tuned":
            challenges["match"] = base-mean
        table = trial_table if length==1 else prospective(clients(old, length), test)
        for label, draw, lookup in (("late", s["beliefs"][START], False),
                                    ("open", s["beliefs"][AFTER], case!="no_lookup"),
                                    ("return", s["last"], False)):
            z, val = deployed(draw, table, setting.get("control", .125), enabled,
                              setting.get("equal", False), lookup)
            greedy[case, label] = z, val
        del s
    ave = lambda g:g.mean((1, 2))
    challenges["new"] = ave(greedy["full","late"][1]-greedy["restricted","late"][1])
    challenges["start"] = .875*ave(trial_table[..., EXIT]-trial_table[..., 3])
    save(out/"buyer_windows.csv", rows)
    save(out/"buyer_tests.csv", stats(challenges))
    save(out/"buyer_pairs.csv", (dict(pair=i, **{k:x[i] for k,x in comparison.items()},
         **{k:x[i] for k,x in challenges.items() if len(x)==N}) for i in range(N)))
    save(out/"buyer_holdout.csv", (dict(school=i+12193,
         new=challenges["new"][i], start=challenges["start"][i],
         **{key:.875*trial_table[i, :, :, j].mean()-prices()[:, j].mean()
            for j,key in enumerate(NAMES)}) for i in range(len(test))))
    extra = []
    for (case, label), (z, v) in greedy.items():
        # Same list price within each comparison and independent price draws.
        targets = BINARY[z]
        extra.append(dict(case=case, window=label, net=v.mean(), se=se(ave(v)),
            loss=(v<0).mean(), query=targets.mean(), agree=targets.all(1).mean(),
            joint_independent=targets.mean(-1).prod(-1).mean(),
            **{name:(z==i).mean() for i, name in enumerate(NAMES)}))
    save(out/"buyer_deploy.csv", extra)


if __name__ == "__main__":
    evaluate(Path(sys.argv[1]), Path(sys.argv[2]))
