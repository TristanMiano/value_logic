"""Household contracts and all pure writing and reading policies. Codex (GPT-6)."""
from dataclasses import dataclass
import itertools

import numpy as np


@dataclass(frozen=True)
class Law:
    jobs: int
    change: float
    split: bool = False
    fee: float = .10
    bonus: float = 0.
    selection: float = 8.


CASES = {
    'S': Law(1, 0.),
    'N': Law(3, 0.),
    'B': Law(1, .5),
    'D': Law(3, .5),
    'P': Law(1, 1.),
    'O': Law(3, 1.),
    'D_split': Law(3, .5, split=True),
    'D_bonus': Law(3, .5, bonus=.52),
    'N_cheap': Law(3, 0., fee=.01),
    'D_equal': Law(3, .5, selection=0.),
}


def writer_menu():
    """Fields inspected, stamp truth tables, uniform gate and output draw deck."""
    rules, deck = [], []
    for gate in range(4):
        # Inspect r for gate bit 0, z for gate bit 1.
        available = np.arange(4) & gate  # input index is r + 2*z
        keys = np.unique(available, return_inverse=True)[1]
        n = 1 << gate.bit_count()
        for code in range(1 << n):
            deck.extend([len(rules)] * (16 >> n))
            rules.append([gate, *((code >> keys) & 1)])
    return np.asarray(rules), np.array(deck)


MENU, DECK = writer_menu()
W = len(MENU)
assert MENU.shape == (26, 5) and len(DECK) == 64
GENOMES = np.arange(16 * W * W)
RULES = (GENOMES % W, (GENOMES // W) % W)
READ = GENOMES // W**2


def outcomes(law: Law):
    """Expected outcomes over contracts. Order of output keys also controls CSVs."""
    q = law.change
    rho = .5**law.jobs
    a, x, work, rel, both, role, check, costs = np.zeros((8, len(GENOMES)))
    positive = np.ones(len(GENOMES), dtype=bool)
    negative = positive.copy()
    for h, r in itertools.product(range(2), repeat=2):
        g = RULES[h ^ r]
        gate = MENU[g, 0]
        w, z = MENU[g, r+1], MENU[g, r+3]
        positive &= (w == h)
        negative &= (w != h)
        work += w/4
        rel += z/4
        both += w*z/4
        role += ((gate & 1) > 0)/4
        check += (gate > 1)/4
        bills = ((gate & 1) + (gate >> 1)) if law.split else (gate != 0)
        costs += bills*law.fee/4
        for s in range(2):
            correct = ((READ >> (2*s + w)) & 1) == (h ^ s)
            a += (q if s != r else 1-q)*correct/4
            x += correct/8
    net = .75*a - .32*((1-rho)*work+rho*rel) - costs + law.bonus*rho*rel
    return dict(A=a, X=x, F=(x == 1.), H=positive | negative, plus=positive,
                R=rel, W=work, paired=both, role=role, audit=check, fee=costs, net=net)
