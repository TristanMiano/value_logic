"""Feasibility of offering early news under win-contingent posted costs."""

from argparse import ArgumentParser
from pathlib import Path

import numpy as np
import pandas as pd

from posted_prices import trial_table


PRICES = np.array([0., 1., 3., 5.])
UNIT_COST = .20
STANDBY = .40


def panel(data):
    q = data.pivot_table(index="person",columns="price",values="info")
    r = data.pivot_table(index="person",columns="price",values="charge").reindex_like(q)
    assert q.notna().all().all() and r.notna().all().all() and list(q.columns)==list(PRICES)
    return q.to_numpy(), r.to_numpy()


def best(q):
    return np.argmax(q*(PRICES/2-UNIT_COST),axis=-1)


def evaluate(demand, receipts, policy):
    idx = np.broadcast_to(policy, len(demand))
    chosen = demand[np.arange(len(demand)),idx]
    actual = receipts[np.arange(len(demand)),idx]
    revenue = PRICES[idx]*chosen/2
    net_before_overhead = revenue - UNIT_COST*chosen
    return pd.DataFrame(dict(take=chosen, price=PRICES[idx], expected=revenue,
                             received=actual, available=net_before_overhead,
                             net=net_before_overhead-STANDBY, cash=actual-UNIT_COST*chosen-STANDBY))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("directory",type=Path)
    root = parser.parse_args().directory
    cohorts = [trial_table(root/n)[0] for n in ("exp1","exp2")]
    for i, data in enumerate(cohorts):
        training, _ = panel(data[data.block<=3])
        test, fees = panel(data[data.block>3])
        other = cohorts[1-i]
        outside, _ = panel(other[other.block<=3])
        transfer = best(outside.mean(axis=0))
        personal = best(training)
        assert len(training) == len(test) == 40
        print("cohort", i+1)
        scores = {}
        for name, pick in (("free",0),("one",1),("three",2),("five",3),("transfer",transfer),
                           ("personal",personal),("hindsight_common",best(test.mean(axis=0)))) :
            tab = evaluate(test, fees, pick)
            scores[name] = tab
            print(name, tab.mean().round(4).to_dict(), "positive/negative individual gross margins",
                  (tab.net>0).sum(), (tab.net<0).sum())
        print("personal prices (counts)", [int(np.sum(personal==j)) for j in range(4)])
        gain=scores["personal"].available-scores["transfer"].available
        print("personal expected margin gain, leave-one-out low/high",
              round(gain.mean(),4),round((gain.sum()-gain.max())/39,4),round((gain.sum()-gain.min())/39,4))
        c=scores["transfer"].available
        print("transfer margin available after largest contributor removed",
              round((c.sum()-c.max())/39,4))
        # A separate allocation: close personal access when early receipts
        # at the common fee fail to cover a per-eligible-offer operating cost.
        keep = training[:,transfer]*(PRICES[transfer]/2-UNIT_COST) >= STANDBY
        denied = scores["transfer"].loc[~keep]
        fixed_gain = -denied.available.sum()/len(test)
        avoidable_gain = fixed_gain + STANDBY*(~keep).mean()
        print("denied, later demand and any fee paid among denied",
              len(denied), int((denied["take"]>0).sum()), int((denied.received>0).sum()))
        print("coverage screen, lost uptake per eligible, break-even avoidable cost per denied",
              round(denied["take"].sum()/len(test),4), round(denied.available.mean(),4))
        print("expected gain from screening (shared overhead / avoidable personal cost)",
              round(fixed_gain,4), round(avoidable_gain,4))
