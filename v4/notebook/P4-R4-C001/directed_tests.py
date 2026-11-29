"""Select inspections for a live renewal certificate under two stated payoffs."""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache
from itertools import product

TESTS = {
    "pass-sensitive": (Q(1,2), Q(1,20)),
    "failure-sensitive": (Q(19,20), Q(1,2)),
    "balanced": (Q(3,4), Q(1,4)),
}
THRESHOLD = Q(4,5)


@dataclass(frozen=True)
class Plan:
    move: str
    admission: Q
    good_admission: Q
    reads: Q

    def success_value(self):
        return self.good_admission - THRESHOLD*self.admission

    def net(self, who, fee):
        gross = self.success_value() if who == "customer" else self.admission
        return gross - fee*self.reads


def after(p, good, bad):
    prob = p*good + (1-p)*bad
    return prob, p*good/prob


def solve(who, prior, horizon, fee, agenda=None):
    """A fixed agenda still allows stopping; unrestricted schedules choose the next test."""
    return best_plan(prior, horizon, lambda plan: plan.net(who, fee), agenda)


def best_plan(prior, horizon, objective, agenda=None):
    """Solve the common finite experiment menu for a linear payoff, optionally with a tie rule."""
    @cache
    def visit(p, left):
        alternatives = [Plan("pass",Q(0),Q(0),Q(0))]
        if p >= THRESHOLD:
            alternatives.append(Plan("renew",Q(1),p,Q(0)))
        if left:
            names = TESTS if agenda is None else (agenda[horizon-left],)
            for name in names:
                good,bad = TESTS[name]
                positive, p1 = after(p,good,bad)
                negative, p0 = after(p,1-good,1-bad)
                a,b = visit(p1,left-1),visit(p0,left-1)
                alternatives.append(Plan(name,positive*a.admission+negative*b.admission,
                                         positive*a.good_admission+negative*b.good_admission,
                                         1+positive*a.reads+negative*b.reads))
        return max(alternatives,key=objective)
    return visit(prior,horizon)


def describe(plan,who,fee):
    return (plan.move, *(round(float(v),6) for v in
            (plan.admission,plan.good_admission,plan.reads,plan.success_value(),plan.net(who,fee))))


def main():
    for fee in (Q(1,100),Q(1,50),Q(1,25)):
        for who in ("customer","issuer"):
            for h in (1,2,3,4):
                p = Q(1,2)
                adaptive = solve(who,p,h,fee)
                competitors = [(solve(who,p,h,fee,s),s) for s in product(TESTS,repeat=h)]
                fixed, schedule = max(competitors,key=lambda e:e[0].net(who,fee))
                assert adaptive.net(who,fee) >= fixed.net(who,fee)
                print("fee, objective, cap",fee,who,h,describe(adaptive,who,fee),
                      "best fixed", schedule,round(float(fixed.net(who,fee)),6))
    for p in [Q(1,2), Q(4,5), Q(5,6), Q(10,11), Q(19,20)]:
        print("remaining two, fee .01, prior",p,*(describe(solve(w,p,2,Q(1,100)),w,Q(1,100))
                                                   for w in ("customer","issuer")))


if __name__ == "__main__":
    main()
