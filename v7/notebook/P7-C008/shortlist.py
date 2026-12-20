"""P7-C008. Post-result menu and stability sensitivity. No confirmatory intervals."""
import csv
import sys
from pathlib import Path
import numpy as np

from evidence import table
from substitute import solve
from charter_school import group, laws, PAID, tv
from faculty import SCHOOLS


def balance(a, included):
    x = np.array([SCHOOLS[i].startswith('both_') for i in included])
    w = np.stack([x, ~x])
    k = laws(a[included])
    b = len(included)
    n = k.shape[1]
    z = k.T*(x*2.-1.)
    res = solve(np.r_[np.zeros(b), .5*np.ones(n)],
                (np.c_[w, np.zeros((2, n))], [1., 1.]),
                (np.c_[np.r_[z, -z], -np.tile(np.eye(n), (2, 1))], np.zeros(n*2)))
    d = np.zeros(len(a))
    d[included] = (x*2.-1.)*res.x[:b]
    assert abs(tv(d, laws(a))-res.fun) < 1.e-7
    return d


def main(out, first, last):
    with open(out/'tables/faculty_reliability.csv') as f:
        good = [SCHOOLS.index(row['test']) for row in csv.DictReader(f) if int(row['cleared'])]
    n = len(SCHOOLS)
    rules = dict(original=list(range(32)), stable_only=[j for j in good if j < 32],
                 extended=list(range(48)), stable_extended=good)
    rows, effects = [], []
    pivot = np.array([name.startswith('both_') for name in SCHOOLS])
    for trial in range(first, last):
        with np.load(out/'scratch'/f'school{trial}.npz') as z:
            raw = z['service'].astype(float).mean((0, 2))
            ex = z['alternate'].astype(float).mean((0, 2))
            extra = group(np.r_[z['baselines'], z['random'].mean(0, keepdims=True)])
        fine = np.concatenate([raw, ex], axis=0)
        h = group(fine)
        paid = h[..., PAID]
        val = paid.mean(-1)
        # Means have no claim to comparable disclosure rights, but can be stable.
        effects.append(dict(trial=trial,
                            singles=h[0, 16, 2]-h[0, 0, 2],
                            traditional=h[0, 16, 2]-h[0, 40, 2],
                            responsive=h[0, 16, 4]-h[0, 0, 4],
                            informed=h[0, 16, 2]-extra[1, 2],
                            extension=int(val[0].max() > extra[:, PAID].mean(-1).max()),
                            tactics=extra[1, PAID].mean(),
                            available=val[0, :32].max(), outside=val[0, 32:].max()))
        for label, menu in rules.items():
            sz = np.array(menu)
            for assess in ('balance', 'random', 'expert', 'wait'):
                if assess == 'balance':
                    outcome = val
                else:
                    outcome = h[:, :, ['random', 'partial', 'expert', 'public', 'wait'].index(assess)]
                def top(t):
                    return t[np.argmax(outcome[0, t])]
                pick = top(sz)
                treat = top(sz[pivot[sz]])
                alt = top(sz[~pivot[sz]])
                d = {}
                if assess == 'balance':
                    u = balance(paid[0], sz)
                    v = balance(fine[0], sz)
                    d.update(coarse=tv(u, laws(paid[0])), fine=tv(v, laws(fine[0])),
                             worst=max(tv(v, laws(w)) for w in fine))
                stats = dict(rule=label, test=assess, trial=trial,
                             selected=SCHOOLS[pick], both=int(pivot[pick]),
                             paid=outcome[0, pick], advantage=outcome[0, treat]-outcome[0, alt],
                             held=outcome[1, treat]-outcome[1, alt],
                             deeper=outcome[3, treat]-outcome[3, alt])
                for k in ('coarse', 'fine', 'worst'):
                    stats[k] = d.get(k, '')
                rows.append(stats)
    table(out, 'faculty_alt', effects)
    counts = []
    mean = []
    for key in rules:
        for exam in ('balance', 'random', 'expert', 'wait'):
            chosen = [r for r in rows if r['rule'] == key and r['test'] == exam]
            for school in sorted(set(s['selected'] for s in chosen)):
                counts.append(dict(rule=key, exam=exam, school=school,
                                   wins=sum(s['selected']==school for s in chosen)))
            mean.append(dict(rule=key, exam=exam, n=len(chosen),
                             **{k: np.mean([r[k] for r in chosen]) if chosen[0][k] != '' else ''
                                for k in list(rows[0])[4:]},
                             equal=sum(r['coarse'] < 1.e-7 for r in chosen) if exam == 'balance' else ''))
    table(out, 'faculty_menus', mean)
    table(out, 'faculty_choices', counts)


if __name__ == '__main__':
    d, a, b = sys.argv[1:]
    main(Path(d), int(a), int(b))
