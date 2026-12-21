"""Prespecified study 6 tests. The independent unit is a buyer world."""
import sys
from pathlib import Path
import numpy as np
from seller import select, work
from evidence import grade


def tests(q):
    o, b, u, a, f = (select(q, prep=p) for p in
                     ['ordinary', 'both', 'pooled', 'asymmetric', 'silent'])
    rare, few = select(q, s=.025), select(q, m=96)
    return [
        ('fit_seen', o['ordinary'], '<', .01),
        ('delay_recovers', o['waiter'], '<', .03),
        ('delay_better', o['forest'] - o['waiter'], '>', .05),
        ('delay_own', o['waiter_own'], '<', .04),
        ('equal_inputs', u['waiter'] - o['waiter'], '>', .13),
        ('early', few['waiter'] - o['waiter'], '>', .03),
        ('scarce', rare['waiter'] - o['waiter'], '>', .025),
        ('withdrawing_power', o['incumbent'] - f['incumbent'], '>', .035),
        ('external', o['waiter_swap'], '<', .015),
        ('internal', o['waiter_agent'], '>', .16),
        ('separation', o['trained'] - o['waiter_swap'], '>', .16),
        ('reversal', o['keep'], '<', -.04),
        ('speaker_repair', b['waiter_agent'], '<', .035),
        ('repair', b['trained'], '<', .01),
        ('release', b['waiter'] - b['fixed'], '>', .012),
        ('rival', a['waiter_swap'] - a['trained'], '>', .115),
        ('enough_data', b['change_offer'], '<', .04),
        ('little_data', o['change_offer'] - b['change_offer'], '>', .09),
    ]


if __name__ == '__main__':
    dest = Path(sys.argv[1])
    keys, kw = work(dest, *map(int, sys.argv[2:]))
    grade(dest, 'judge', tests(kw), keys)
