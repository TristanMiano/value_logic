"""Endorsement, sampling and commissioning on three different physical goods."""

from fractions import Fraction as F
from itertools import permutations, product

from patterns import orbit, signature
from worst_viewer import WORDS


TASTE = F(20,100)
TRIAL = F(4,100)
PROJECT = F(24,100)
FEE = F(8,100)
OLD = F(5,100)


def decide(old, draft, premium, commission, authority=OLD):
    options = {("keep", old): F(0), ("sample", old): TRIAL}
    for j in range(3):
        if j == old:
            continue
        completed = PROJECT if j == draft else F(0)
        options["edit", j] = TRIAL + completed - authority - FEE + premium[j]
        options["commission", j] = TRIAL + completed - commission + premium[j]
    selected = [key for key, v in options.items() if v == max(options.values())]
    return selected, options


def buy(current, charges):
    payoffs = [TASTE*(j == current)-charges[j] for j in range(3)]
    return [j for j, v in enumerate(payoffs) if v == max(payoffs)]


def chain(start, rounds, favor_a=F(1,2), opportunity=F(1)):
    state = [F(i == start) for i in range(3)]
    for _ in range(rounds):
        next_state = [x*(1-opportunity) for x in state]
        for old, mass in enumerate(state):
            others = [j for j in range(3) if j != old]
            probs = (F(1,2), F(1,2)) if old == 0 else (favor_a, 1-favor_a)
            for new, p in zip(others, probs):
                next_state[new] += mass*opportunity*p
        state = next_state
    return state


if __name__ == "__main__":
    assert len({signature(w,3) for w in WORDS}) == 1
    assert len({min(orbit(w)) for w in WORDS}) == 3
    count = 0
    for old, draft in permutations(range(3),2):
        for premium in product((F(-5,100), F(5,100)), repeat=3):
            selected, _ = decide(old, draft, premium, F(20,100))
            assert selected == [("edit", draft)]
            assert buy(draft, [-x for x in premium]) == [draft]
            selected, _ = decide(old, draft, premium, F(6,100))
            assert selected == [("commission", draft)]
            count += 1
    print("distinct old/draft and corner price tests", count)
    for quote in (F(20,100),F(6,100)):
        selected, opts = decide(0, 1, (0,0,0), quote)
        print("commission", quote, "chosen", selected,
              "values", {str(k):float(v) for k,v in opts.items()})
    for p in (F(1,2),F(4,5),F(1)):
        print("draft policy p, stationary A share", p, p/(1+p))
    for chance in (F(1),F(1,2)):
        for t in (1,2,3,10):
            observed = chain(0,t,opportunity=chance)[0]
            expected = F(1,3) + F(2,3)*(1-F(3,2)*chance)**t
            assert observed == expected
            print("opportunity, periods, own old sign", chance, t, round(float(observed),5))
