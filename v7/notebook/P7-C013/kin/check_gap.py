"""Exact arithmetic checks for the resolution bound. Codex (GPT-6)."""
from fractions import Fraction as F
from itertools import product, permutations

PRICE = F(1,20)


def appointment(rate, office):
    """Sponsor's score from an assignment, averaging roles on an erroneous guess."""
    value = F()
    for estimate in (0,1):
        for child,other in permutations((1,2,3),2):
            move = (estimate + (0,child,other)[office]) % 4
            chance = (1-rate) if estimate else rate
            value += (move==child)*chance/6
    return value


def world(p,h,sign):
    def score(exposure,letter,office):
        mid = F(16 if letter else 7,20)
        rate = mid - sign*(1 if letter else -1)*h/(1+p)
        assert F(1,4) <= rate <= 1
        bonus = PRICE * (letter and office==1)
        change = appointment(rate,office)-appointment(mid,office)
        premium = bonus-(1+p)*change/2
        return premium + exposure*appointment(rate,office)
    return score


def districts():
    """Enumerate three dictionary laws with one shared Bayes reader for each menu."""
    latin = ('0123','1230','2301','3012')
    private = ('0123','1023','2103','3120')
    uniform = tuple(''.join(v) for v in permutations('0123'))
    mixed = latin+private
    symbols = '0123'
    raw_guess = [max(symbols,key=lambda h: sum(d[m]==h for d in private))
                 for m in range(4)]
    for group, x, z in ((uniform,F(1,2),F(1,4)),(latin,F(1),F(1,4)),
                        (mixed,F(25,32),F(7,16))):
        raw = key = 0
        for m in range(4):
            votes = [sum(d[m]==h for d in group) for h in symbols]
            assert votes[int(raw_guess[m])] == max(votes)
            raw += max(votes)
            for j,u in product(range(4),symbols):
                reply = next(d[m] for d in latin if d[j]==u)
                column = [sum(d[m]==h and d[j]==u for d in group) for h in symbols]
                assert column[int(reply)]==max(column)
                key += max(column)
        assert raw==z*len(group)*4 and key==x*len(group)*16
    # Convex coefficients on uniform, Latin, mixed.
    for weights,x,z in (((F(3,20),F(1,20),F(4,5)),F(3,4),F(2,5)),
                        ((F(11,60),F(11,20),F(4,15)),F(17,20),F(3,10))):
        u,l,m = weights
        assert u+l+m==1
        assert u/2+l+m*F(25,32)==x and (u+l)/4+m*F(7,16)==z


def test(p,h):
    radius = h*(1-p)/(1+p)
    middle = world(p,h,0)
    options = list(product((p,(1+p)/2,F(1)),(True,False),range(3)))
    for sign in (-1,1):
        value = world(p,h,sign)
        displacements = [value(*a)-middle(*a) for a in options]
        assert min(displacements)==-radius/2 and max(displacements)==radius/2
        def buy(u):
            return value(u,True,1)-value(u,False,1)-PRICE
        assert buy(0)==sign*h
        assert (buy(p)-p*buy(1))/(1+p)==sign*radius
    for old,gain in product((h,-h,h*2), (F(-3,4),F(1,17),F(0),F(1))):
        def switch(u):
            return old+u*gain
        assert abs((switch(p)-p*switch(1))/(1+p))>=radius


if __name__=='__main__':
    districts()
    for p,h in product((F(k,16) for k in range(16)),(F(1,1000),PRICE)):
        test(p,h)
    for k in range(1,13):
        low = 1-F(1,2**k)
        assert (1-low)/(1+low)==F(1,2**(k+1)-1)
        test(low,PRICE)
    print("District realizations and 44 exact resolution checks over duties and appointments OK")
