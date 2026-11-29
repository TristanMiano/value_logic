"""Ex-ante trade in a complete, state-independent-cost challenge to the inherited ruling."""
from fractions import Fraction as Q

from amendment import design


def truthful_menu_check():
    # Integrate out the other agent exactly, then try every rational report on a grid.
    for g in [Q(1), Q(1, 3), Q(1, 10)]:
        cutoff = g / 4
        values = [g*i/40 for i in range(41)]
        costs = sorted(set([Q(i, 40) for i in range(41)] + values))
        def buyer(w, report):
            q = max(Q(0), report - cutoff)
            paid = q * ((report + q/2)/3 + g/6)
            return w*q - paid
        def seller(c, report):
            q = max(Q(0), (g-report-cutoff)/g)
            received = q * ((report + (g+report+cutoff)/2)/3 + g/6)
            return received - c*q
        for support, utility in [(values, buyer), (costs, seller)]:
            for true in support:
                assert utility(true, true) == max(utility(true, r) for r in support)
                assert utility(true, true) >= 0
        for w in values:
            for c in costs:
                if w-c >= cutoff:
                    price = (w+c)/3 + g/6
                    assert c <= price <= w
        for t in [Q(0), Q(1,4), Q(1,2)]:
            q = g*(1-t)**2/2
            surplus = g*g*(1-t)**2*(1+2*t)/6
            virtual = 2*surplus - g*q
            assert virtual == g*g*(1-t)**2*(4*t-1)/6
        print("gain, efficient surplus, posted surplus, private optimum",
              g, g*g/6, g*g/8, 9*g*g/64)


def trade(g, rule):
    if rule in ("first best", "balanced"):
        t = 0. if rule == "first best" else .25
        purchase = g*(1-t)**2/2
        cost = g*g*(1-t)**3/6
        surplus = g*g*(1-t)**2*(1+2*t)/6
    else:
        price = g/2 if rule == "posted" else .05
        purchase = price * max(0., 1-price/g)
        cost = purchase*price/2
        surplus = purchase*g/2
    return purchase, cost, surplus


def repeated(rule, dates=(10, 1000, 100000)):
    e = .5
    fees = total = number = changes = inherited_loss = 0.
    for t in range(1, max(dates)+1):
        inherited_loss += e/2  # the new user's mean stake in the inherited word
        _, test = design(e, "tally")
        right = e * test.overturn_wrong
        wrong = (1-e) * test.overturn_right
        gain = right - wrong
        purchase, expense, surplus = trade(gain, rule)
        number += purchase
        fees += expense
        total += surplus
        changes += purchase * (right+wrong)
        e -= purchase * gain
        if t in dates:
            assert fees <= .5-e+1e-12
            print(rule, t, "error, orders, expense, incremental surplus, amendments, total loss",
                  *[round(x, 7) for x in (e, number, fees, total, changes, inherited_loss-total)])


if __name__ == "__main__":
    truthful_menu_check()
    for name in ("first best", "posted", "balanced", "fixed .05"):
        repeated(name)
