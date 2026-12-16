"""Exact checks for the free signal example, including a Bellman certificate."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from school import save

H = Q(1,200)
CAP = Q(1,10000)
G = H-CAP


def transfers(n,u,t):
    # Number of X offices goes up on outside replacement of a Y. It falls
    # on outside replacement of X or on a retained installation of Y over X.
    q = [Q(i,n) for i in range(n+1)]
    up = [(1-x)*u/2 for x in q]
    down = [x*u/2+(1-u)*x*(1-x)*t for x in q]
    weight = [Q(1)]
    for i in range(n):
        weight.append(weight[-1]*up[i]/down[i+1])
    return q,up,down,[w/sum(weight) for w in weight]


def expectation(p,values):
    return sum(w*z for w,z in zip(p,values))


def losses(x,p):
    alone = x*x
    cross = x*(1-x)
    old = H*(1-p)+(2*p*H-CAP)*alone+CAP*cross/2
    now = (1-p)*G+p*((H+G)*alone+CAP*cross/2)
    trained = now+(1-p)*(CAP+CAP/2)*cross
    return old,now,trained


def actions(x,p,signal,teach):
    # Enumerate both types in each role and both states rather than using losses().
    total = 0
    for joint,prob in ((1,p),(0,1-p)):
        informed = joint if signal else p
        for mentor,ma in (("X",x),("Y",1-x)):
            for default,mb in (("X",x),("Y",1-x)):
                expected = {"X":Q(8,100)+informed*H, "Y":(1-informed)*H, "I":G+informed*H}
                actual = {"X":Q(8,100)+joint*H,"Y":(1-joint)*H,"I":G+joint*H}
                best = min((default,"I"),key=expected.get)
                margin = expected[best]-expected[mentor]
                assert margin<=0 or margin>=CAP
                choose = margin>=CAP or (teach and default=="X" and mentor=="Y")
                pay = actual[mentor]+CAP/2 if choose else actual[best]
                total += prob*ma*mb*pay
    return total


def check(n,u,p):
    q,up,down,pi = transfers(n,u,Q(1))
    _,_,_,shift = transfers(n,u,p)
    old,now,fixed = zip(*(losses(x,p) for x in q))
    assert all(a>=b and a>=c for a,b,c in zip(old,now,fixed))
    for x,a,b,c in zip(q,old,now,fixed):
        assert [a,b,c]==[actions(x,p,k,j) for k,j in [(False,False),(True,False),(True,True)]]
    # Evaluate repair by solving the Poisson equation for adjacent differences
    # d_i = v(i)-v(i-1). Check its greedy improvement conditions for every fee.
    j = expectation(pi,fixed)
    d = [Q(0)]
    for i in range(n):
        d.append((j-fixed[i]+down[i]*d[-1])/up[i])
    assert j==fixed[-1]-down[n]*d[-1]
    # Only states i=1,...,n-1 have a mixed encounter. Installing Y over an
    # inherited X is worth (1-u)*d[i] in continuation; the reverse costs this.
    partial = [(1-u)*d[i] for i in range(1,n)]
    certified = min(partial)>=2*CAP
    value = expectation(pi,old)
    new = expectation(shift,now)
    if n==2 and u==Q(1,5) and p==Q(1,2):
        assert pi==[Q(5,8),Q(2,8),Q(1,8)] and shift==[Q(3,6),Q(2,6),Q(1,6)]
        assert certified
        print("exact old, news, long run with news, repair and marginal",value,
              expectation(pi,now),new,j,partial[0])
    return dict(n=n,turnover=float(u),specific=float(p),share_before=float(expectation(pi,q)),
                share_news=float(expectation(shift,q)),old=float(value),fixed_mix=float(expectation(pi,now)),
                news=float(new),ratio=float(new/value),repair=float(j),
                shadow_min=float(min(partial)),optimal_verified=int(certified))


def cases():
    for n in (2,4,8,32,128):
        for u in (Q(1,50),Q(1,5),Q(2,5)):
            for p in (Q(1,4),Q(1,2),Q(3,4)):
                yield check(n,u,p)


if __name__=="__main__":
    save(Path(sys.argv[1])/"preserve.csv",cases())
