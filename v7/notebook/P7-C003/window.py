"""Rational path and one-review switch proofs. Codex (GPT-6), P7-C003."""
from fractions import Fraction as F
from pathlib import Path
import sys
from rigidity import T,W,system,dot,verdict
from measure import table

WEIGHTS=[95]*6+[15]*2
BASE=(9358,9358,9358,8337,8337,8337,10974,14037,15306)
R=F(4,5)


def vector(v):
    return tuple(F(x,v[-1]) for x in v[:-1])


GOAL,BAD,STUCK=map(vector,(T,W,BASE))


def plus(u,v,t=F(1)):
    return tuple(x+t*y for x,y in zip(u,v))


def sub(u,v):
    return tuple(x-y for x,y in zip(u,v))


def inner(u,v):
    return sum(c*x*y for x,y,c in zip(u,v,WEIGHTS))


def dist2(u,v):
    a=sub(u,v)
    return inner(a,a)


def affine(rule,x,v):
    if rule is None:
        return (F(0),)*8,(F(0),)*8,F(0),F(1)
    cert,mat,den=rule
    lo,hi=F(0),F(1)
    for row in cert:
        p,q=dot(row,x),dot(row,v)
        if q>0:
            lo=max(lo,-p/q)
        elif q<0:
            hi=min(hi,-p/q)
        elif p<0:
            return None
    if lo>hi:
        return None
    return tuple(dot(r,x)/den for r in mat),tuple(dot(r,v)/den for r in mat),lo,hi


def verify(law,origin,end,wrong=None):
    # Projection of a line onto each piece is affine. Within the closed
    # feasible subinterval pairwise squared loss differences are quadratics.
    v=sub(end,origin)
    tests=[a for rule in law+[None] if (a:=affine(rule,origin,v))]
    entire=[a for a in tests if a[2:]==(0,1)]
    c,d,_,_=min(entire,key=lambda a:dist2(a[0],origin))
    x,y=sub(c,origin),sub(d,v)
    if wrong is not None:
        assert c==wrong[0] and plus(c,d)==wrong[1]
    else:
        # One step inside the strict distance sublevel at both ends
        # suffices, since squared distance is convex along a line.
        assert max(dist2(c,GOAL),dist2(plus(c,d),GOAL))<dist2(STUCK,GOAL)
    for left,slope,lo,hi in tests:
        h,k=sub(left,origin),sub(slope,v)
        a=inner(k,k)-inner(y,y)
        b=2*(inner(h,k)-inner(x,y))
        e=inner(h,h)-inner(x,x)
        where=[lo,hi]
        if a>0 and lo< -b/(2*a)<hi:
            where.append(-b/(2*a))
        for t in where:
            gap=e+t*(b+t*a)
            assert gap>=0 and (gap>0 or plus(c,d,t)==plus(left,slope,t))
    return len(tests),float(c[-2]),float(c[-1]),float(plus(c,d)[-2]),float(plus(c,d)[-1])


def run(work):
    law=system(WEIGHTS)
    assert verdict(BASE,law,WEIGHTS)==2
    rows=[]
    def case(label,k,lo,hi,left):
        chart=lambda t:plus(STUCK,sub(BAD,STUCK),t)
        point=lambda t:plus(GOAL,sub(chart(t),GOAL),R**(1+k))
        path=(chart(lo*R**(1+k)),chart(hi*R**(1+k))) if left else None
        m,a,b,c,d=verify(law,point(lo),point(hi),path)
        rows.append(dict(label=label,wide=k,lo=str(lo),hi=str(hi),
            feasible=m,left=int(left),x0=a,y0=b,x1=c,y1=d))
    case('base',0,F(0),F(1),True)
    case('early_one',1,R**5,F(1),True)
    case('late_one',1,F(0),R**6,False)
    case('early_two',2,F(1),F(1),True)
    case('early_three',3,F(1),F(1),False)
    table(work,'window',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
