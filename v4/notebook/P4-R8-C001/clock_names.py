"""What changes when an office releases lab, equipment, or individual clock weights?"""
from collections import defaultdict
from dataclasses import dataclass

import numpy as np

from metrology_archive import ORIGINS
from metrology_clocks import extrapolation, lab_medians, quarter


@dataclass(frozen=True)
class Group:
    key: tuple
    n: int
    mass: float
    coarse: float
    member: float

    @property
    def gain(self):
        return self.coarse-self.member


def within(labels, w, loss):
    buckets = defaultdict(list)
    for i, label in enumerate(labels):
        buckets[label].append(i)
    groups = []
    for label, ids in buckets.items():
        mass = w[ids].sum()
        if mass:
            groups.append(Group(label, len(ids), mass, loss[ids].mean(),
                                np.average(loss[ids],weights=w[ids])))
    return groups


def evaluate(q, missing):
    w = q.weights/q.weights.sum()
    ok = q.observed
    err = q.targets[ok] - q.history[ok] @ extrapolation(q.dates, q.target_date)
    loss = np.full(len(w), float(missing))
    loss[ok] = np.minimum(np.abs(err-lab_medians(err,q.labs[ok])), 10)
    key = [k[:2] for k in q.keys]
    groups = within(key,w,loss)
    ledger = dict(uniform=loss.mean(), member=w@loss)
    for name, labels in [('lab',q.labs), ('hardware',[k[1] for k in key]), ('joint',key)]:
        ledger[name] = sum(g.mass*g.coarse for g in within(labels,w,loss))
    assert abs(sum(g.mass*g.member for g in groups)-ledger['member'])<1e-9
    return ledger,groups


def screen(training, later, fee):
    rows = [(date,g) for date,groups in enumerate(training) for g in groups if g.n>1]
    global_gain = np.average([g.gain for _,g in rows],weights=[g.mass for _,g in rows])
    past = defaultdict(list)
    for _,g in rows:
        past[g.key].append(g.gain)
    summary = defaultdict(list)
    for groups in later:
        totals = defaultdict(lambda: np.zeros(2))
        for g in groups:
            history = past[g.key]
            guess = (sum(history)+5*global_gain)/(len(history)+5)
            choices = {'no lookup':False, 'all eligible':True, 'global':global_gain>fee,
                       'group history':guess>fee, 'future oracle':g.gain>fee}
            for name,choice in choices.items():
                buy = choice and g.n>1
                totals[name] += g.mass*np.array([buy*(g.gain-fee),buy])
        for name,row in totals.items():
            summary[name].append(row)
    for name, values in summary.items():
        values=np.array(values)
        print("fee, lookup rule, mean net saved, mean bought, quarters above never",fee,name,
              *np.round(values.mean(axis=0),6),int(sum(values[:,0]>1e-12)))


def main():
    quarters = [quarter(i) for i in ORIGINS]
    for missing in (0,1,10,50):
        ledgers, groups = zip(*(evaluate(q,missing) for q in quarters))
        for stage,start in [('all',0),('later',12)]:
            part = ledgers[start:]
            vals = {k:np.array([row[k] for row in part]) for k in part[0]}
            lab_credit = .5*((vals['uniform']-vals['lab'])+(vals['hardware']-vals['joint']))
            hw_credit = .5*((vals['uniform']-vals['hardware'])+(vals['lab']-vals['joint']))
            residual = vals['joint']-vals['member']
            assert np.allclose(lab_credit+hw_credit+residual,vals['uniform']-vals['member'])
            print("penalty, cohort, loss by disclosure",missing,stage,
                  {k:round(v.mean(),5) for k,v in vals.items()})
            print("lab / hardware / individual gain, quarters with individual gain",
                  np.round([lab_credit.mean(),hw_credit.mean(),residual.mean()],5),sum(residual>1e-12))
        if missing == 10:
            for fee in (.05,.1,.25):
                screen(groups[:12],groups[12:],fee)


if __name__=='__main__':
    main()
