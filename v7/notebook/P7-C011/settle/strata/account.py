"""Conditional means and exact accounting on siblings.py's existing populations."""
import sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import pandas as pd
from replay import FIELDS, ARMS, OFFICES, KEYS, HERE


def read(root, arm, office):
    raw = np.load(root/(arm+'_'+office+'.npy'))
    a = SimpleNamespace(**dict(zip(FIELDS, np.moveaxis(raw, -1, 0))))
    a.loss = a.live - a.lock
    a.h = (a.next_a + a.next_b)/2
    a.v = (a.next_grade_a + a.next_grade_b)/2
    a.p = (a.new_a + a.new_b)/2
    a.g = (a.grade_a + a.grade_b)/2
    a.s = (a.same_a + a.same_b)/2
    credit = (a.live-18).clip(min=0.)
    assert np.all(credit.sum(axis=(1, 2)) > 0.)
    a.w = credit/credit.sum(axis=(1, 2), keepdims=True)
    assert np.array_equal(a.paid == 0, a.loss == 0)
    assert np.max(abs(a.h[a.same_end > 0])) == 0.
    return a


def sum2(x):
    return x.sum(axis=(1, 2))


def ratio(v, p):
    if p.mean() == 0:
        return np.nan, np.nan
    val = v.mean()/p.mean()
    # Delta-method descriptive Monte Carlo error across independently drawn populations.
    return val, (v - val*p).std(ddof=1)/np.sqrt(len(p))/p.mean()


def summarize(labels, name, sets):
    # For two halves, average weighted numerators and denominators before taking ratios.
    den = sum(sum2(w) for w, _ in sets)/len(sets)
    out = dict(**labels, group=name, share=den.mean(), worlds=int((den > 0).sum()))
    for key in sets[0][1]:
        v = sum(sum2(w*fields[key]) for w, fields in sets)/len(sets)
        val, se = ratio(v, den)
        out[key] = val
        if key in ('child', 'repeat', 'same', 'child_office', 'repeat_office', 'review', 'timing', 'market', 'routes'):
            out[key + '_se'] = se
        if key == 'child':
            out['part'] = v.mean()
    return out


def explain(fee, parent, first, second, child, market):
    timing = first+second-2*child
    routes = parent+fee-first-second-child-market
    assert np.max(abs(parent+fee-3*child-timing-market-routes)) < 1e-10
    return dict(first=first, second=second, timing=timing, market=market, routes=routes)


def field(a):
    parts = explain(a.cost, a.p, (a.first_a+a.first_b)/2, (a.second_a+a.second_b)/2,
                    a.h, (a.market_a+a.market_b)/2)
    return dict(**parts, parent=a.loss, fee=a.cost, gross=a.loss+a.cost, paid=a.paid,
                unchanged=a.same_end, same=a.s, repeat=a.p, free=a.p+a.cost,
                review=a.office, menu=a.menu, repeat_office=a.g,
                child=a.h, child_office=a.v, repair=a.repairs)


def groups(a):
    x = a.loss
    return dict(all=np.ones_like(x), gain=x > 0, loss=x < 0, tie=x == 0,
                fee_only=(x < 0) & (x+a.cost >= -1e-10),
                gross_loss=(x+a.cost < -1e-10),
                endorsed_loss=(x < 0) & (a.office > 0),
                rejected_loss=(x < 0) & (a.office < 0))


def weights(a):
    return dict(credit=a.w, coin=np.broadcast_to(a.w.mean(axis=2, keepdims=True), a.w.shape),
                uniform=np.full_like(a.w, 1/a.w[0].size))


def check_half(labels, w, a):
    filters = {}
    for one, two in [('a', 'b'), ('b', 'a')]:
        attr = lambda prefix, half: getattr(a, prefix+'_'+half)
        # Only the other half contributes conditional outcomes to this fold.
        p = attr('new', one)
        u = attr('grade', one)
        h = attr('next', one)
        indices = dict(loss=a.loss < 0, repeat_loss=(a.loss < 0) & (p < 0.),
                       repeat_gain=(a.loss < 0) & (p > 0.),
                       child_gain=(a.loss < 0) & (h > 0.),
                       opposed=(a.loss < 0) & (p < 0.) & (h > 0.),
                       office_aligned=(a.loss < 0) & (p < 0.) & (h > 0.) & (u > 0.),
                       strong=(a.loss < 0) & (p < -.25) & (h > .15),
                       sacrifice=(a.loss < 0) & (p < -.25) & (h > .15) & (u > 0.),
                       gross=(a.loss < 0) & (p+a.cost < -.25) & (h > .15),
                       reverse=(a.loss > 0) & (p > .25) & (h < -.15))
        r, s, g = attr('new', two), attr('same', two), attr('grade', two)
        b, d = attr('next', two), attr('next_grade', two)
        parts = explain(a.cost, r, attr('first', two), attr('second', two), b, attr('market', two))
        y = dict(**parts, parent=a.loss, fee=a.cost, same=s, repeat=r, free=r+a.cost,
                 repeat_office=g, child=b, child_office=d,
                 recur=(r < 0), help=(b > 0), both=(r < 0) & (b > 0),
                 three=(r < 0) & (b > 0) & (g > 0))
        for k, v in indices.items():
            filters.setdefault(k, []).append((w*v, y))
    return [summarize(labels, k, v) for k, v in filters.items()]


def contrast(arm, name, a, b):
    # b and a start on identical slots with the same opportunities and random numbers.
    assert np.array_equal(a.lock, b.lock)
    records = sum2((a.w+b.w)*(a.h-b.h)/2)
    composition = sum2((a.w-b.w)*(a.h+b.h)/2)
    diff = sum2(a.w*a.h-b.w*b.h)
    assert np.max(abs(diff-records-composition)) < 1e-10
    d = dict(actual=diff, record=records, sorting=composition,
             at_a=sum2(a.w*(a.h-b.h)), at_b=sum2(b.w*(a.h-b.h)),
             equal=(a.h-b.h).mean(axis=(1, 2)))
    row = dict(arm=arm, comparison='vote-'+name)
    for key, v in d.items():
        row[key] = v.mean()
        row[key+'_se'] = v.std(ddof=1)/np.sqrt(len(v))
    return row


def run(root, out):
    frame, halves, comps, units = [], [], [], []
    for arm in ARMS:
        all_arms = {nm: read(root, arm, nm) for nm in OFFICES}
        for name, a in all_arms.items():
            if name != 'vote':
                comps.append(contrast(arm, name, all_arms['vote'], a))
            fields = field(a)
            subsets = groups(a)
            for rule, w in weights(a).items():
                labels = dict(arm=arm, office=name, rule=rule)
                splits = {k: summarize(labels, k, [(w*m, fields)]) for k, m in subsets.items()}
                for key in ('part', 'share'):
                    assert abs(splits['gain'][key]+splits['loss'][key]+splits['tie'][key]
                               - splits['all'][key]) < 1e-11
                    assert abs(splits['fee_only'][key]+splits['gross_loss'][key]
                               - splits['loss'][key]) < 1e-11
                frame.extend(splits.values())
                if rule != 'coin':
                    halves.extend(check_half(labels, w, a))
                if rule == 'credit':
                    d = w*(a.loss < 0)
                    unit = dict(share=sum2(d), part=sum2(d*a.h), parent=sum2(d*a.loss),
                                repeat=sum2(d*a.p), same=sum2(d*a.s),
                                retained=sum2(d*a.same_end))
                    units.extend(dict(key=k, arm=arm, office=name,
                                      **{field: u[i] for field, u in unit.items()})
                                 for i, k in enumerate(KEYS))
    out.mkdir(exist_ok=True, parents=True)
    for name, data in [('strata', frame), ('halves', halves),
                       ('policies', comps), ('units', units)]:
        pd.DataFrame(data).to_csv(out/(name+'.csv'), index=False, float_format='%.9g',
                                  lineterminator='\n')


if __name__ == '__main__':
    run(Path(sys.argv[1]), HERE/'tables')
