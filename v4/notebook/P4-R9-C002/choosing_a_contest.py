"""Use game scores to choose a contest, a training investment and an outside audit."""

from fractions import Fraction as F

from board_rules import identify, scoreboard, score_for_x


def comparisons(rule, d, e):
    a = scoreboard(rule, (rule, d), (rule, e))
    b = scoreboard(rule, (rule, e), (rule, d))
    return identify(a, b), (score_for_x(a) + 1 - score_for_x(b)) / 2


def main():
    rules = ("line", "avoid")
    entry = {r: comparisons(r, 2, 1) for r in rules}
    advanced = {r: comparisons(r, 9, 2)[0] for r in rules}

    def identification(r, p):
        return p * entry[r][0] + (1-p) * advanced[r]

    slope = entry["line"][0] - entry["avoid"][0]
    late_advantage = advanced["avoid"] - advanced["line"]
    threshold = late_advantage / (slope + late_advantage)
    print("standard becomes better at entry-job share", float(threshold))
    print("training gain from depth one to two", {r: float(entry[r][1] - F(1,2)) for r in rules})

    markets = (F(1,10), F(7,10))
    average = sum(markets) / 2
    baseline = max(identification(r, average) for r in rules)
    after = F(0)
    for entry_seen in (False, True):
        likelihood = [p if entry_seen else 1-p for p in markets]
        posterior_mean = sum(p*z for p,z in zip(markets, likelihood)) / sum(likelihood)
        chosen = max(rules, key=lambda r: identification(r, posterior_mean))
        print("previous entry job", entry_seen, "next entry chance", posterior_mean, chosen)
        after += sum(likelihood) / 2 * identification(chosen, posterior_mean)
    print("baseline, audited, gain", float(baseline), float(after), float(after-baseline))
    assert F(1,4) < threshold < F(2,5) and after > baseline

    accuracy = entry["line"][0]
    contest_cost, audit_cost, audit_rate = F(8, 100), F(4, 100), F(1, 4)
    threshold = contest_cost / (accuracy - F(1, 2))
    seller_gain = audit_rate * (accuracy - F(1, 2)) - contest_cost
    buyer_gain = accuracy - F(1, 2) - audit_rate * (accuracy + audit_cost)
    print("audit threshold and two private gains", float(threshold), float(seller_gain), float(buyer_gain))
    assert seller_gain > 0 and buyer_gain > 0


if __name__ == "__main__":
    main()
