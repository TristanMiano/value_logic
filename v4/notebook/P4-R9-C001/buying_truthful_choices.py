"""Exact continuous posted-price incentives with optional public selection."""

from fractions import Fraction as F


def cost_of_bid(premium, bid, atom, bound=F(1)):
    uniform_loss = (bid-premium)**2/(4*bound)
    wrong_at_zero = (bid > 0) != (premium > 0)
    return (1-atom)*uniform_loss + atom*abs(premium)*wrong_at_zero


def best_bid(premium, atom, reward_for, observes, public_rate, prize, implementation=F(1)):
    bids = [F(i, 100) for i in range(-100, 101)]

    def value(bid):
        if observes == "report":
            eligible = bid >= F(1, 100) if reward_for == "A" else bid <= F(-1, 100)
        elif observes == "purchase":
            chance_a = (1-atom)*(1+bid)/2 + atom*(bid > 0)
            eligible = chance_a if reward_for == "A" else 1-chance_a
        else:
            raise ValueError(observes)
        # A purchase can only supply evidence on an implemented trial.
        chance_seen = public_rate * (implementation if observes == "purchase" else 1)
        return -implementation * cost_of_bid(premium, bid, atom) + chance_seen*prize*eligible

    values = [value(b) for b in bids]
    peak = max(values)
    return [b for b, v in zip(bids, values) if v == peak]


if __name__ == "__main__":
    m, rho, prize = F(12,100), F(4,100), F(1,4)
    threshold = (rho*prize-m*m/4)/(m-m*m/4)
    print("minimum tie-price probability for strict certificate", threshold, float(threshold))
    for atom in (F(0), F(6,100)):
        for observes in ("report", "purchase"):
            for goal in ("A", "B"):
                noisy = [best_bid(sign*m, atom, goal, observes, rho, prize) for sign in (-1,1)]
                clean = [best_bid(sign*m, atom, goal, observes, F(0), prize) for sign in (-1,1)]
                assert clean == [[-m], [m]]
                if atom == F(6,100) or observes == "purchase":
                    assert all(b < 0 for b in noisy[0]) and all(b > 0 for b in noisy[1])
                print("zero-price mass, access, rewarded sign, best bids", float(atom), observes, goal,
                      [[float(b) for b in group] for group in noisy])
    for implemented in (F(1), F(1,4), F(1,16)):
        best = best_bid(-m, F(6,100), "A", "report", rho, prize, implemented)
        print("implementation probability, best bid for A-sign report bonus", implemented, best)
