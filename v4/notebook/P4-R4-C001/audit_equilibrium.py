"""Strategic effort when the reviewer and its successor decide which cases to verify."""
from fractions import Fraction as F
from itertools import product

S = F(3,4)
BOND = F(1)
FEE = F(13,50)
COST = F(21,100)


def cases(effort, s=S):
    """Common convention is visible to the two examiners but hidden from the office."""
    for true, convention in product((0,1), repeat=2):
        for other_works, freq in [(False,1-effort), (True,effort)]:
            for other_signal, prob in [(true,s),(1-true,1-s)]:
                other_vote = other_signal if other_works else convention
                for own_signal, prob_own in [(true,s),(1-true,1-s)]:
                    yield true, convention, other_vote, own_signal, freq*prob*prob_own/4


def office_errors(x):
    # They choose whether to buy independently. The common free answer correlates
    # the votes of two non-purchasers.
    mass = [F(0), F(0)]
    wrong = [F(0), F(0)]
    for t, u, other, signed, w in cases(x):
        for own, prob in [(signed,x), (u,1-x)]:
            agrees = int(own == other)
            mass[agrees] += w*prob
            loss = int(own != t) if agrees else F(1,2)
            wrong[agrees] += w*prob*loss
    return mass, [z/v if v else None for z,v in zip(wrong,mass)]


def best_responses(x, a, d, cost=COST):
    """Enumerate effort choice conditional on U and every response map (U,X)."""
    # Each type can buy or decline after seeing U but before seeing the private X.
    # For each U separately enumerate both constant answers or four maps of X.
    outcomes = []
    for known in (0,1):
        candidates = {}
        for buy, first, second in product((False,True),(0,1),(0,1)):
            if not buy and first != second:
                continue
            liability = F(0)
            for t,u,other,signal,w in cases(x):
                if u != known:
                    continue
                own = (first,second)[signal]
                liability += 2*w*(a if own == other else d)*int(own != t)*BOND
            candidates[(buy,first,second)] = liability+cost*buy
        minimum = min(candidates.values())
        outcomes.append((minimum,[k for k,v in candidates.items() if v == minimum]))
    return outcomes


def advantage(x, a, s=S):
    agreement = s*s+(1-s)**2
    return BOND*max(0, a*(s-F(1,2))+(1-a)*(agreement*x-(1-s))/2)


def exercise(label, x, a, prices):
    d = F(1)
    mass, error = office_errors(x)
    arrival_fraction = F(0)
    indifferent = F(0)
    for stake, probability in prices:
        assert stake*error[0] > FEE
        if stake*error[1] > FEE:
            arrival_fraction += probability
        elif stake*error[1] == FEE:
            indifferent += probability
    assert arrival_fraction <= a <= arrival_fraction+indifferent
    response = best_responses(x,a,d)
    for known, (_, policies) in enumerate(response):
        if x:
            assert (True,0,1) in policies
        if x<1:
            assert (False,known,known) in policies
    q = mass[0]+mass[1]*a
    accuracy = 1-mass[1]*(1-a)*error[1]
    print(label, "effort, audit A, auditor fraction, accuracy, own net, effort advantage",
          *[str(v) for v in (x,a,q,accuracy,accuracy-FEE*q,advantage(x,a))])


def main():
    simple = [(1,F(1))]
    occasional = [(1,F(3,5)),(3,F(2,5))]
    frequent = [(1,F(1,5)),(3,F(4,5))]
    exercise("single discretionary owner",F(3,5),F(59,75),simple)
    exercise("with future uses, low effort",F(3,5),F(59,75),occasional)
    exercise("with future uses, interior high effort",F(74,75),F(2,5),occasional)
    exercise("with future uses, full effort",F(1),F(2,5),occasional)
    exercise("frequent uses, full effort",F(1),F(4,5),frequent)
    for x in [F(i,10) for i in range(11)]:
        for a in [F(i,10) for i in range(11)]:
            for known,(minimum,_) in enumerate(best_responses(x,a,1,cost=F(0))):
                blind = BOND*(a+(1-a)*x*S)/2
                assert blind - minimum == advantage(x,a)
    # At the minimum ex-ante implementation effort can tie with no effort.
    print("minimum committed a given d=1", (COST/(BOND*(S-F(1,2)))-S)/(1-S))


if __name__ == "__main__":
    main()
