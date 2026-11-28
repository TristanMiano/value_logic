"""Held-out decisions when the definition of a reported daily temperature changes."""

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.optimize import isotonic_regression

from station_data import MANIFEST, YEARS, digest_station


@dataclass(frozen=True)
class Day:
    station: str
    date: int
    middle: int
    average: int

    @property
    def season(self):
        return ((self.date // 100) % 100) % 12 // 3


def load_panel(directory):
    """Temperatures are published to 0.1 C. Preserve ties at the published threshold."""
    rows = []
    missing = Counter()
    available = Counter()
    for station, expected in (line.split() for line in MANIFEST.read_text().splitlines()):
        if digest_station(directory, station)[1] != expected:
            raise ValueError(f"Wrong source bytes for {station}")
        for year in YEARS:
            seen = set()
            name = f"CRND0103-{year}-{station}.txt"
            for line in (directory / name).read_text().splitlines():
                fields = line.split()
                date = int(fields[1])
                if date // 10000 != year or date in seen:
                    raise ValueError(f"Unexpected station date {station} {date}")
                seen.add(date)
                mid, avg = (int(round(10 * float(fields[i]))) for i in (7, 8))
                split = "calibration" if year < 2020 else "test"
                available[split] += 1
                if min(mid, avg) < -9000:
                    missing[split] += 1
                else:
                    rows.append(Day(station, date, mid, avg))
    return rows, available, missing


def fit_models(training, threshold):
    groups = defaultdict(list)
    for row in training:
        groups[row.station, row.season].append(row)
    models = {}
    for key, records in groups.items():
        residuals = sorted(r.middle-r.average for r in records)
        by_reading = defaultdict(list)
        for r in records:
            by_reading[r.average].append(r.middle > threshold)
        grid = np.array(sorted(by_reading))
        sizes = np.array([len(by_reading[i]) for i in grid])
        rates = np.array([sum(by_reading[i]) for i in grid]) / sizes
        fitted = isotonic_regression(rates, weights=sizes).x
        models[key] = residuals, grid, fitted
    return models


def one_threshold(rows, threshold):
    before = [r for r in rows if r.date < 20200000]
    after = [r for r in rows if r.date >= 20200000]
    models = fit_models(before, threshold)
    score = defaultdict(lambda: [0., 0., 0])
    failures = Counter()
    station_errors = Counter()
    station_count = Counter()
    fee = .025
    for r in after:
        truth = int(r.middle > threshold)
        direct = int(r.average > threshold)
        residuals, grid, fitted = models[r.station, r.season]
        lookup = np.searchsorted(residuals, threshold-r.average, side="right")
        residual_forecast = 1-lookup/len(residuals)
        iso = float(np.interp(r.average, grid, fitted))
        if truth != direct:
            failures["old only" if truth else "new only"] += 1
        station_count[r.station] += 1
        station_errors[r.station] += truth != direct
        for policy, q, lookup in (
                ("direct", direct, False), ("residual", residual_forecast, False),
                ("isotonic", iso, False), ("audit within 1 C", direct, abs(r.average-threshold) <= 10),
                ("residual + paid audit", residual_forecast, residual_forecast*(1-residual_forecast)/2 > fee),
                ("isotonic + paid audit", iso, iso*(1-iso)/2 > fee), ("read every old field", 0, True)):
            forecast = truth if lookup else q
            score[policy][0] += (forecast-truth)**2/2 + fee*lookup
            score[policy][1] += ((forecast > .5) != truth)
            score[policy][2] += lookup
    print("Threshold C / tested days / old-only / new-only:", threshold/10, len(after),
          failures["old only"], failures["new only"])
    print("Policy / units forgone per 1000 offered trades incl fees / binary errors % / old reads %")
    for name, (loss, mistakes, audits) in score.items():
        print(name, *(round(value/len(after), 5) for value in (1000*loss, 100*mistakes, 100*audits)))
    rates = sorted((station_errors[s]/n, s) for s, n in station_count.items())
    print("Direct disagreement range, stations:", rates[0], rates[-1])
    return score


def bundled_thresholds(rows, thresholds):
    """One paid old reading can settle all threshold contracts on that date."""
    before = [r for r in rows if r.date < 20200000]
    after = [r for r in rows if r.date >= 20200000]
    groups = defaultdict(list)
    for r in before:
        groups[r.station, r.season].append(r.middle-r.average)
    residuals = {key: np.sort(values) for key, values in groups.items()}
    fee = .025
    score = defaultdict(lambda: [0., 0])
    joint_only = 0
    thresholds = np.array(thresholds)
    for r in after:
        source = residuals[r.station,r.season]
        p = 1-np.searchsorted(source,thresholds-r.average,side="right")/len(source)
        truth = (r.middle>thresholds).astype(float)
        cost_without = np.sum((p-truth)**2)/2
        private_gains = p*(1-p)/2
        single = private_gains>fee
        combined = sum(private_gains)>fee
        joint_only += combined and not single.any()
        policies = (
            ("residual, no lookup",cost_without,0),
            ("separately billed",np.sum(((p-truth)**2/2)[~single]),int(single.sum())),
            ("share any individual purchase",0 if single.any() else cost_without,int(single.any())),
            ("joint purchase",0 if combined else cost_without,int(combined)),
            ("within 1 C of any, residual otherwise",
             0 if np.min(np.abs(r.average-thresholds))<=10 else cost_without,
             int(np.min(np.abs(r.average-thresholds))<=10)),
            ("always read once",0.,1),
        )
        for name, loss, reads in policies:
            score[name][0] += loss+reads*fee
            score[name][1] += reads
    print("Joint contract thresholds (C)",(thresholds/10).tolist(),"pool-only purchases",joint_only)
    print("Policy / units forgone per 1000 three-offer days / billed reads per 100 days")
    for name, (loss, reads) in score.items():
        print(name,round(1000*loss/len(after),5),round(100*reads/len(after),5))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    rows, available, missing = load_panel(args.directory)
    print("Panel rows", dict(available), "missing one or both reported summaries", dict(missing))
    for threshold in (0, 100, 180):
        one_threshold(rows, threshold)
    for thresholds in ((0,100,180),(95,100,105)):
        bundled_thresholds(rows,thresholds)


if __name__ == "__main__":
    main()
