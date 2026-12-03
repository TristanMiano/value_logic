"""Replay dated weight judgments against future cross-laboratory clock-rate differences."""

from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib

import numpy as np

from metrology_archive import ORIGINS, clock_file, name


def lab_medians(values, labels):
    labs = np.unique(labels)
    levels = np.array([np.median(values[labels == lab], axis=0) for lab in labs])
    return np.array([np.median(levels[labs != lab], axis=0) for lab in labs])[np.searchsorted(labs, labels)]


def extrapolation(times, target):
    centered = times - np.mean(times)
    return 1/len(times) + (target-np.mean(times))*centered / (centered @ centered)


@dataclass
class PublishedQuarter:
    dates: np.ndarray
    target_date: int
    listed: int
    keys: list
    history: np.ndarray
    weights: np.ndarray
    targets: np.ndarray

    @property
    def observed(self):
        return np.isfinite(self.targets) & (self.targets != 0)

    @property
    def labs(self):
        return np.array([k[0] for k in self.keys])


def quarter(origin):
    dates, old = clock_file(name('rates',origin))
    weight_dates, votes = clock_file(name('weights',origin))
    target_dates, subsequent = clock_file(name('rates',origin+2))
    assert np.array_equal(dates,weight_dates) and dates[-1] < target_dates[-2]
    keys = sorted(k for k, series in old.items() if k in votes
                  and np.isfinite(votes[k][-1]) and np.isfinite(series).all()
                  and np.all(series != 0))
    return PublishedQuarter(dates, target_dates[-1], len(old), keys,
                            np.array([old[k] for k in keys]),
                            np.array([votes[k][-1] for k in keys]),
                            np.array([subsequent[k][-1] if k in subsequent else np.nan for k in keys]))


def study():
    reports = defaultdict(list)
    hardware = defaultdict(list)
    records = Counter()
    fingerprint = hashlib.sha256()
    for origin in ORIGINS:
        q = quarter(origin)
        dates, all_keys, y, w = q.dates, q.keys, q.history, q.weights
        labels, target, active = q.labs, q.targets, q.observed
        records.update(dict(origins=1, offered=q.listed, eligible=len(all_keys), observed=int(active.sum())))
        records['labs across origins'] += len(set(labels))
        for k, row, vote, future in zip(all_keys, y, w, target):
            fingerprint.update(f'{origin} {k} {row.tolist()} {vote} {future}\n'.encode())

        # Select by scatter around each historical linear rate, measured after
        # subtracting the other laboratories' past medians. Uses no future readings.
        relative = y - lab_medians(y, labels)
        line = np.vstack([extrapolation(dates,date_) for date_ in dates])
        residual = relative - relative @ line.T
        scatter = np.median(np.abs(residual),axis=1)
        simple = scatter <= np.quantile(scatter,.25)
        strategies = {'equal':np.ones(len(w)), 'published':w, 'positive':w>0,
                      'quiet quarter':simple, 'maximum weight':w == w.max()}
        for key,v in strategies.items():
            reports[key,'missing'].append(np.average(~active, weights=v))
        for predictor, coeff in [('last',np.eye(6)[-1]),('linear',extrapolation(dates,q.target_date))]:
            error = target[active] - y[active] @ coeff
            loss = np.abs(error - lab_medians(error, labels[active]))
            # A common, arbitrarily changing rate across the records cancels exactly.
            extra = np.array([1.,-3.,.4,7.,.8,-2.])
            shifted = (target[active]+8) - (y[active]+extra) @ coeff
            assert np.allclose(loss, np.abs(shifted-lab_medians(shifted,labels[active])),atol=1e-9)
            for key,v in strategies.items():
                reports[key,predictor].append(np.average(loss,weights=v[active]))
                reports[key,predictor+' capped'].append(np.average(np.minimum(loss,10),weights=v[active]))
            models = np.array([k[1] for k, ok in zip(all_keys, active) if ok])
            if predictor == 'linear':
                for model in np.unique(models):
                    use = models == model
                    if use.sum() >= 10 and w[active][use].sum() > 0:
                        hardware[int(model)].append([loss[use].mean(),np.average(loss[use],weights=w[active][use])])
    print('clock cohort',dict(records),'historical semantic digest',fingerprint.hexdigest())
    for key in ('equal','positive','quiet quarter','maximum weight','published'):
        stats = []
        for measure in ('missing','last','linear','linear capped'):
            values = np.array(reports[key,measure])
            stats.append((measure,round(values.mean(),5),round(np.median(values),5)))
        print(key,stats)
    ref = np.array(reports['equal','linear'])
    public = np.array(reports['published','linear'])
    simple = np.array(reports['quiet quarter','linear'])
    print('quarters beating equal / quiet-quarter', (public<ref).sum(),(public<simple).sum())
    for model, pairs in sorted(hardware.items()):
        if len(pairs)>=12:
            print('same BIPM hardware code',model,'quarters',len(pairs),'equal / published',np.round(np.mean(pairs,axis=0),4))
    return fingerprint.hexdigest()


if __name__=='__main__':
    study()
