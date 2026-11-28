"""Boundary-free recursive majority, fair pruned work, and a fixed-order evaluator."""
from fractions import Fraction as Q
from hashlib import blake2b
from itertools import product
from math import ceil, comb, floor
from statistics import mean

SCALE = 10**24


def down(v):
    return Q(floor(v*SCALE),SCALE)


def up(v):
    return Q(ceil(v*SCALE),SCALE)


def majority(p):
    return p*p*(3-2*p)


def cost_enclosure(r,s,tolerance=Q(1,10**8)):
    """Rational outward bounds on the whole infinite expected number of queried nodes."""
    low = (Q(0),Q(0))
    high = low
    zl,zh = Q(1),Q(1)
    sl,sh = Q(0),Q(0)
    for d in range(4000):
        rl = max(Q(0),3*r*(1-high[0]**2-high[1]**2))
        rh = 3*r*(1-low[0]**2-low[1]**2)
        if rh<1:
            lower,upper = sl+zl,sh+zh/(1-rh)
            if upper-lower<=tolerance:
                return d,lower,upper
        sl,sh = down(sl+zl),up(sh+zh)
        zl,zh = down(zl*rl),up(zh*rh)
        low = tuple(down((1-r)*prior+r*majority(p)) for prior,p in zip((s,1-s),low))
        high = tuple(up((1-r)*prior+r*majority(p)) for prior,p in zip((s,1-s),high))
    raise ArithmeticError("tail bound did not certify the requested precision")


def finite(r,s,depth):
    a=b=fa=fb=0.0
    frontier=1.0
    spent=0.0
    for _ in range(depth):
        spent += frontier
        frontier *= 3*r*(1-a*a-b*b)
        a,b = (1-r)*s+r*majority(a),(1-r)*(1-s)+r*majority(b)
        fa,fb = (1-r)*s+r*fa*fa*(1+2*fb),(1-r)*(1-s)+r*fb*fb*(1+2*fa)
    return a,b,spent,fa,fb


def content(seed,address,r,s):
    digest = blake2b(f"{seed}/{address}".encode(),digest_size=8).digest()
    uniform = int.from_bytes(digest,"big")/2**64
    return "branch" if uniform<r else int(uniform<r+(1-r)*s)


def children(node):
    return (4*node+1,4*node+2,4*node+3)


def unresolved(node,seen):
    val = seen.get(node,"unseen")
    if val=="unseen":
        return None,[node]
    if val!="branch":
        return val,[]
    reports = [unresolved(child,seen) for child in children(node)]
    for v in (0,1):
        if sum(out==v for out,_ in reports)>=2:
            return v,[]
    return None,[x for _,pending in reports for x in pending]


def batch(seed,r,s,depth,pruned):
    seen = {}
    frontier = [1]
    answer = None
    for _ in range(depth):
        expanded = []
        for node in frontier:
            seen[node] = content(seed,node,r,s)
            if seen[node]=="branch":
                expanded.extend(children(node))
        answer,needed = unresolved(1,seen)
        if answer is not None:
            break
        frontier = needed if pruned else expanded
    return answer,len(seen),sum(v!="branch" for v in seen.values())


def exact_small(r,s):
    # Expand a branch root and its three children; enumerate all possible child types.
    mass = {"branch":r,1:(1-r)*s,0:(1-r)*(1-s)}
    active=Q(0)
    for assignment in product(mass,repeat=3):
        prob=r
        seen={1:"branch"}
        for child,val in zip(children(1),assignment):
            prob*=mass[val]
            seen[child]=val
        _,needed = unresolved(1,seen)
        active += prob*len(needed)
    assert active==(3*r)**2*(1-((1-r)*s)**2-((1-r)*(1-s))**2)


def direct_panel(s,target):
    """Smallest odd fixed panel attaining the target with independent direct readings."""
    for n in range(1,501,2):
        needed = n//2+1
        correct = sum(comb(n,j)*s**j*(1-s)**(n-j) for j in range(needed,n+1))
        if correct>=target:
            reads = sum(comb(t,j)*s**j*(1-s)**(t-j)
                        for t in range(n) for j in range(t+1) if j<needed and t-j<needed)
            return n,correct,reads
    raise ArithmeticError("panel bound too small")


def main():
    for r,s,p in [(Q(3,8),Q(464,625),Q(4,5)),(Q(1,2),Q(88,125),Q(4,5)),
                  (Q(3,5),Q(66,125),Q(3,5))]:
        assert (1-r)*s+r*majority(p)==p
        exact_small(r,s)
        d,low,high = cost_enclosure(r,s)
        print("referral, primary accuracy, verdict, pivot derivative, DFS mean offspring",r,s,p,
              6*r*p*(1-p), 2*r*(1+p*(1-p)))
        print("enclosure depth, fair nodes and fresh signs",d,round(float(low),8),
              round(float(high),8),round(float((1-r)*low),8),round(float((1-r)*high),8))
        n,correct,reads = direct_panel(s,p)
        print("direct majority cap, accuracy and early-stopped reads",n,round(float(correct),6),round(float(reads),6))
        for cap in (4,8,16):
            a,b,paid,fa,fb = finite(float(r),float(s),cap)
            print("cap, complete right/wrong, expected nodes, DFS completion",cap,
                  *(round(x,6) for x in (a,b,paid,fa+fb)))
        checks = []
        for seed in range(2500):
            pr = batch(seed,float(r),float(s),6,True)
            full = batch(seed,float(r),float(s),6,False)
            assert pr[0]==full[0] and pr[1]<=full[1]
            checks.append((pr[0]==1,pr[0]==0,pr[1],full[1],pr[2]))
        print("paired depth-6 trees: right/wrong, pruned/full nodes, paid signs",
              *(round(mean(vals),5) for vals in zip(*checks)))


if __name__=="__main__":
    main()
