"""Exact certificate for observing any one chosen pairing with q=1/6."""
from fractions import Fraction as F

# Entries ordered as reverse, accept, check.
forecast = [F("-.317534874435"), F(1), F(".336594709551")]
h = F("1.041538887212")
orientations = [F(1), F(-1,2)]


def paired(a, score):
    rev, accept, check = score
    post = F(1,3)+F(3,8)*a
    return a*a-4*(rev*post+accept*(1-post)+check*check/4-post*(1-post))


def lower(a):
    # For fixed fraction of checks take the worse of the two pure answers.
    prob = F(1,3)+F(3,8)*a
    ret = [2*a*b-b*b for b in forecast]
    ans = []
    for i, cost in enumerate((prob,1-prob)):
        x = 2*cost+(ret[i]-ret[2])/(2*h)
        x = min(F(1),max(F(0),x))
        pair = paired(a, (1-x if i==0 else 0, 1-x if i==1 else 0, x))
        ans.append((1-x)*ret[i]+x*ret[2]-h*(pair-F(1,2)))
    return min(ans)


def bayes(law):
    score = 0
    for x,y in zip(*law):
        s,t = u*x,(1-u)*y
        if s+t:
            score += (s-t/2)**2/(s+t)
    return score


u = F(".49257524972")
r, hit, y = F(".055400652424"),F(".149988939138"),F(".388327429480")
opponent = [[r,hit,1-r-hit],[y,0,1-y]]
g = u*paired(orientations[0],opponent[0])+(1-u)*paired(orientations[1],opponent[1])
print("paid",float(g))
assert g>F(1,2)
l = min(lower(a) for a in orientations)
other = []
for z in [-F(1,8), F(1,24)]:
    check = [2*(F(1,3)+z*a) for a in orientations]
    assert max(check) < 1
    other.append(bayes([[1-x,0,x] for x in check]))
upper = bayes(opponent)
print("value",float(l),float(upper),"other cells",*map(float,other))
assert max(other)<F(".14")
assert F(".1760095029")<l<=upper<F(".1760095031")
