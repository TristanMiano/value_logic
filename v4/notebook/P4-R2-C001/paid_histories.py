"""Seeded histories for the paid-observation game. Accounts update on their public evidence."""

import argparse
import numpy as np
from scipy.special import expit

from paid_channels import FEE, HIGH, LOW, MODES


POLICIES = ("never", "free") + MODES


def run(dates, repeats, decay, alpha, seed):
    rng = np.random.default_rng(seed)
    shape = (len(POLICIES), repeats)
    odds = np.zeros(shape)
    first_license = np.zeros(shape, dtype=int)
    purchases = np.zeros(shape, dtype=int)
    costs = np.zeros(shape)
    truth = np.arange(repeats) % 2
    width = float(HIGH-LOW)
    outcome_mean = float(LOW)+width*truth
    for t in range(1, dates+1):
        d = .8*t**(-decay)
        log_step = np.log1p(d)-np.log1p(-d)
        p = expit(odds)
        signal_mean = (1-d)/2+d*p
        p_plus = expit(odds+log_step)
        p_minus = expit(odds-log_step)
        mu = float(LOW)+width*p
        mu_plus, mu_minus = float(LOW)+width*p_plus, float(LOW)+width*p_minus
        gross = (mu_plus-mu_minus)**2 * signal_mean*(1-signal_mean)/2
        chance = np.minimum(1., (gross/float(FEE))**alpha)
        stake = (1-rng.random(repeats))**(-1/alpha)
        buy = gross*stake > float(FEE)
        buy[0] = False
        buy[1] = True
        buy = np.asarray(buy)
        positive = rng.random(repeats) < ((1-d)/2+d*truth)
        price = rng.random(repeats)
        private = np.where(buy, np.where(positive, mu_plus, mu_minus), mu)
        act = private > price
        probe_step = np.where(positive, log_step, -log_step)
        # Every mode trades at a real price. Only the listed information is public.
        odds[1] += probe_step
        odds[2] += buy[2]*probe_step
        revealing = buy[3] & (mu_minus[3] < price) & (price < mu_plus[3])
        odds[3] += revealing*probe_step
        for i, visible_purchase in ((4, True), (5, False)):
            at_one = mu_minus[i]+(mu_plus[i]-mu_minus[i])*(1+d)/2
            at_zero = mu_minus[i]+(mu_plus[i]-mu_minus[i])*(1-d)/2
            if not visible_purchase:
                at_one = mu[i]+chance[i]*(at_one-mu[i])
                at_zero = mu[i]+chance[i]*(at_zero-mu[i])
            increment = np.where(act[i], np.log(at_one/at_zero),
                                 np.log1p(-at_one)-np.log1p(-at_zero))
            odds[i] += increment*(buy[i] if visible_purchase else 1)
        reached = (first_license == 0) & (np.abs(odds) >= np.log(20))
        first_license[reached] = np.sign(odds[reached]).astype(int)
        purchases += buy
        fees = float(FEE)*buy.astype(float)
        fees[1] = 0  # free benchmark
        # Conditional opportunity loss averaged over a fresh price at the same private forecast.
        costs += fees + stake*(private-outcome_mean)**2/2

    mass = expit(odds*(2*truth-1))
    print("Dates, histories, sensor decay, stake tail:", dates, repeats, decay, alpha)
    print("Public record | mean truth weight | first correct, wrong, silent | reads/history | loss per 1000")
    for i, name in enumerate(POLICIES):
        correct = np.count_nonzero(first_license[i] == 2*truth-1)
        wrong = np.count_nonzero(first_license[i] == -(2*truth-1))
        silent = repeats-correct-wrong
        print(name, round(mass[i].mean(), 5), (correct, wrong, silent),
              round(purchases[i].mean(), 2), round(1000*costs[i].mean()/dates, 4))
    assert np.all(odds[0] == 0) and np.all(purchases[1] == dates)
    return mass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dates", type=int, default=20000)
    parser.add_argument("--histories", type=int, default=256)
    parser.add_argument("--decay", type=float, default=.15)
    parser.add_argument("--alpha", type=float, default=2.)
    args = parser.parse_args()
    run(args.dates, args.histories, args.decay, args.alpha, 271127)
