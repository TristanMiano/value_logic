"""Exact checks of both inequalities in T326 using only the standard library."""
from fractions import Fraction as F
from pathlib import Path
from math import lcm
import json


def solve(q, b):
    """Interior stationary point of x'Qx+2b'x, requiring Q positive definite."""
    m = [list(row)+[-bi] for row,bi in zip(q,b)]
    n = len(b)
    last = 1
    for i in range(n):
        p = m[i][i]
        if p <= 0:
            return None
        for j in range(i+1,n):
            a = m[j][i]
            for k in range(i+1,n+1):
                m[j][k] = (m[j][k]*p-a*m[i][k])//last
        last = p
    x = [0]*n
    for i in reversed(range(n)):
        x[i] = F(m[i][n]-sum(m[i][j]*x[j] for j in range(i+1,n)),m[i][i])
        if not 0 < x[i] < 1:
            return None
    return x


def minimum(c,b,q):
    """Integer form c+2b'x+x'Qx. Search minimal-dimensional minimizing faces."""
    count = [0, 0]
    best = None

    def search(todo, free, v, a):
        nonlocal best
        count[0] += 1
        # For a still free coordinate, its derivative must be able to vanish.
        # For an undecided coordinate, a one-signed derivative allows fixation.
        ids = todo+free
        pivot = None
        for i in ids:
            lo = hi = a[i]
            for j in ids:
                if q[i][j] < 0:
                    lo += q[i][j]
                else:
                    hi += q[i][j]
            if lo > 0 or hi < 0:
                if i in free:
                    return
                pivot = i, [int(hi < 0)]
                break
        if pivot is None and not todo:
            count[1] += 1
            x = solve([[q[i][j] for j in free] for i in free],[a[i] for i in free])
            if x is None:
                return
            value = v+sum(a[i]*xi for i,xi in zip(free,x))
            if best is None or value<best:
                best=value
            return
        if pivot is None:
            i = min(todo,key=lambda k:q[k][k])
            choices = [0,1,None] if q[i][i]>0 else [0,1]
        else:
            i,choices = pivot
        rest = [j for j in todo if j!=i]
        for choice in choices:
            if choice == 1:
                search(rest,free,v+2*a[i]+q[i][i],[x+y for x,y in zip(a,q[i])])
            elif choice == 0:
                search(rest,free,v,a)
            else:
                search(rest,free+[i],v,a)
    search(list(range(len(b))),[],c,b)
    assert best is not None
    return best,count


P = [F(8,18),F(2,18),F(4,18),F(4,18)]
Z = [F(1,2),F(1,2),F(1),F(0)]
R = [F(1,4),F(1),F(-1,2),F(-1,2)]
BUDGET = F(1,54)


def lower(g,lam):
    n = len(g)//2
    assert all(g[i][j]==g[j][i] and abs(g[i][j])<=1
               for i in range(2*n) for j in range(2*n))
    assert lam>0
    out = -lam*BUDGET
    for p,z,r in zip(P,Z,R):
        # Derive polynomial by summing all price and action pairs.
        c = lam*z*z/2
        b = [-lam*(z-F(i,n))/(2*n) for i in range(n)]
        q = [[(lam if i==j else F(0))/(2*n*n) for j in range(n)] for i in range(n)]
        for i,row in enumerate(g):
            for j,y in enumerate(row):
                # P(act|bin) = u + v*x, multiplied across independent visits.
                u, v = ((1,-1) if i<n else (0,1))
                a, d = ((1,-1) if j<n else (0,1))
                w = (2*r*y-y*y)/(n*n)
                c += w*u*a
                b[i%n] += w*v*a/2
                b[j%n] += w*d*u/2
                q[i%n][j%n] += w*v*d
        t = lcm(*(v.denominator for v in [c]+b+sum(q,[])))
        value,count = minimum(int(c*t),[int(x*t) for x in b],
                              [[int(x*t) for x in row] for row in q])
        print("conditional minimum",float(F(value,t)),"nodes, faces",count)
        out += p*F(value,t)
    return out

def upper(weights):
    # Deterministic thresholds chosen once, fully exposing the two actual prices.
    n = len(weights[0])-1
    assert len(weights)==4
    out = {}
    cost = 0
    for row,p,r,z in zip(weights,P,R,Z):
        assert len(row)==n+1 and min(row)>=0
        assert all(isinstance(j,int) for j in row) and sum(row)>0
        for k,u in enumerate(row):
            if u==0:
                continue
            mass=p*F(u,sum(row))
            cost += mass*(F(k,n)-z)**2/2
            for i in range(n):
                for j in range(n):
                    key = (i,j,int(i<k),int(j<k))
                    a,b = out.get(key,(0,0))
                    out[key] = (a+mass, b+mass*r)
    print("upper loss",float(cost), "headroom",float(BUDGET-cost))
    assert cost<=BUDGET
    return sum(b*b/a for a,b in out.values())/n**2


if __name__=="__main__":
    data=json.loads(Path(__file__).with_name("receipt_bounds.json").read_text())
    unit=data["unit"]
    g=[[F(k,unit) for k in row] for row in data["g"]]
    low=lower(g,F(data["lambda"],unit))
    high=upper(data["weights"])
    print("binary variance fractions",float(low),float(high))
    assert F(697,100000)<low<=high<F(755,100000)
