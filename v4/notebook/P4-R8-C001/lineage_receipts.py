"""Price inherited information and learn whether successive workshops keep their chart."""

from dataclasses import dataclass

import numpy as np

from funding_a_test import TestMarket
from rule_accounts import NATIVE, appointments, outside


@dataclass
class Signed:
    even: np.ndarray
    odd: np.ndarray
    lamp: np.ndarray
    score: np.ndarray
    observed: np.ndarray


def signed(market, side, seed):
    levels = np.arange(len(outside(9)))
    # Coupled physical worlds differ only in which side of the outside machine is used.
    same = appointments(len(side), seed, NATIVE, "aligned", levels)
    flip = appointments(len(side), seed, NATIVE, "reversed", levels)
    assert all(np.array_equal(getattr(same, col), getattr(flip, col))
               for col in ("u", "x", "board", "sale", "saved"))
    seen = same.saved & same.sale
    y = np.where(side > 0, same.lamp, flip.lamp)
    key = (same.u, same.x, np.maximum(same.board, 0))
    e, v = market.e[key], market.v[key]
    score = np.where(seen, v * (y-e)/(e*(1-e)), 0)
    assert np.max(np.abs(score)) <= 1+1e-12
    return Signed(e, v, y, score, seen)


def paired(market, rho, n, seed):
    rng = np.random.default_rng(seed)
    parent = rng.choice([-1, 1], size=n)
    relation = np.where(rng.random(n) < (1+rho)/2, 1, -1)
    return signed(market, parent, seed+1), signed(market, parent*relation, seed+2)


def fit(score):
    lo, hi = -1., 1.
    for _ in range(55):
        r = (lo+hi)/2
        if np.sum(score/(1+r*score)) > 0:
            lo = r
        else:
            hi = r
    return (lo+hi)/2


def constants(market):
    info = np.sum(market.mass * market.v**2/(market.e*(1-market.e)), axis=2).mean()
    second = np.sum(market.mass * market.v**2, axis=2).mean()
    base = np.sum(market.mass * (market.e**2+(1-market.e)**2)/4, axis=2).mean()
    return float(info), float(second*info), float(base)


def check_income(parent, child, rho, guess):
    seen = parent.observed & child.observed
    d = guess * child.odd[seen] * parent.score[seen]
    actual = d*(child.lamp[seen]-child.even[seen]-d/2)
    expected = d*(rho*child.odd[seen]*parent.score[seen]-d/2)
    return float(expected.mean()), float(actual.mean())


def main():
    market = TestMarket()
    info, k, base = constants(market)
    print("mean parent information, downstream coefficient K, ordinary income", info, k, base)
    for rho in (-1, -.6, 0, .6, 1):
        par, kid = paired(market, rho, 400_000, 319)
        seen = par.observed & kid.observed
        score = par.score[seen]*kid.score[seen]
        model = fit(score)
        erased = fit(np.roll(par.score[seen], 1)*kid.score[seen])
        moment = score.mean()/info**2
        a,b = paired(market, rho, 400_000, 7113)
        forecast = np.array([check_income(a,b,rho,g) for g in (0,1,model,rho)])
        log_e = np.logaddexp(np.log1p(.6*score).sum(), np.log1p(-.6*score).sum())-np.log(2)
        print("rho, matched, paired fit, shuffled fit, moment, log e",
              rho, len(score), round(model,5), round(erased,5), round(moment,5), round(log_e,2))
        print("held expected edges (ignore, copy, learned, oracle)", forecast[:,0].round(7).tolist(),
              "realized learned", round(forecast[2,1],7))
    for a in (.5,1):
        pilot = k*a**4*info**2/2
        print("uncertain transmission magnitude, calibration value per successor with both receipts",
              a, pilot, "per offered training pair", pilot/16)


if __name__ == "__main__":
    main()
