"""Finite checks of Results 6–12 and 18. Python standard library."""
from fractions import Fraction as F
from itertools import combinations, product


def normalize(row):
    return tuple(F(a,sum(row)) for a in row)


def mean(w,x):
    return sum(a*b for a,b in zip(w,x))


def signature(w,x):
    """Build a piecewise linear price list using primitive optimal payoffs.
    Separately count action reversals and slopes, including possible ties.
    Return the nonredundant vertices after checking the two reconstructions.
    """
    mu = mean(w,x)
    knots = sorted({F(0),F(1),mu,*x})
    out, switches = [], [F(0)]
    for k in knots:
        revenue = max(mean(w, [(u-k)*a for u,a in zip(x,take)])
                      for take in product((0,1), repeat=len(x)))
        default = max(F(0), mean(w,[u-k for u in x]))
        out.append(revenue-default)
    for j,(l,h) in enumerate(zip(knots,knots[1:])):
        t = (l+h)/2
        acts = tuple(u>t for u in x)
        flip = mean(w,[a != (mu>t) for a in acts])
        slope = (out[j+1]-out[j])/(h-l)
        assert (-slope)%1 == mean(w,acts)%1 and abs(slope)==flip
        switches.append(switches[-1]+flip*(h-l))
    assert out==[min(a,switches[-1]-a) for a in switches]
    return tuple((v,z) for v,z in zip(knots,out) if z or v in (0,1)
                 or v in (min(a for a,b in zip(x,w) if b),
                           max(a for a,b in zip(x,w) if b)))


def canonical(w,x):
    # Do not label zero or redundant turns. Build the canonical vertices
    # independently of unused report rows and collinear subdivisions.
    verts = signature(w,x)
    poly = []
    for v,z in verts:
        while len(poly)>1:
            (l,f),(u,g)=poly[-2:]
            if (f-g)*(v-u) != (g-z)*(u-l):
                break
            poly.pop()
        poly.append((v,z))
    return tuple(poly)


def refines(olds, targets):
    same = {}
    for key, val in zip(olds, targets):
        if same.setdefault(key,val) != val:
            return False
    return True


def identification():
    worlds = list(product([F(i,4) for i in range(5)], repeat=3))
    subsets = list(product((0,1),repeat=3))
    rows = sorted(set(normalize(t) for t in product((0,1,2),repeat=3) if any(t))
                  | {normalize((1,2,4)),normalize((4,2,1))})
    profiles = [[canonical(w,x) for x in worlds] for w in rows]
    codes = [[mean(w,t)%1 for t in subsets] for w in rows]
    eligible = 0
    counts = [0,0]
    for k in (1,2):
        for panel in combinations(range(len(rows)),k):
            old = list(zip(*(profiles[i] for i in panel)))
            code = list(zip(*(codes[i] for i in panel)))
            identifiable = len(set(code)) == 7
            assert (len(set(old)) == len(worlds)-4) == identifiable
            eligible += int(identifiable)
            for i in range(len(rows)):
                good = refines(code,codes[i])
                assert good == refines(old,profiles[i])
                counts[good] += 1
            if not identifiable:
                continue
            # The extended sums include the negative baselines.
            aug = set()
            for t in subsets:
                for bits in product((0,1),repeat=k):
                    aug.add(tuple(mean(rows[i],t)-z for i,z in zip(panel,bits)))
            assert len(aug)==2**(3+k)-1
    print("Row profiles",len(rows)*len(worlds),"panels identifying",eligible,
          "failed and successful transfers",counts)


def determinant(matrix):
    if not matrix:
        return F(1)
    return sum((-1)**i * x * determinant([r[:i]+r[i+1:] for r in matrix[1:]])
               for i,x in enumerate(matrix[0]))


def spans(rows,m):
    return any(determinant(c) for c in combinations(rows,m))


def complement(rows,m):
    frame = list(rows)+[tuple(int(t==j) for t in range(m)) for j in range(m)]
    for bits in product((0,1),repeat=len(frame)-1):
        if not any(spans([r for r,b in zip(frame,bits+(0,)) if b==side],m)
                   for side in (0,1)):
            return False
    return True


def disjoint(rows,m):
    """Look for two supports with nontrivial annihilators on assigned rows."""
    for side in product((0,1),repeat=m):
        if not any(side) or all(side):
            continue
        for parts in product((0,1),repeat=len(rows)):
            for b in (0,1):
                restricted = [tuple(val for val,s in zip(row,side) if s==b)
                              for row,p in zip(rows,parts) if p==b]
                if spans(restricted,side.count(b)):
                    break
            else:
                return False
    return True


def geometry():
    tests=0
    for m in (3,4):
        rows = [tuple(r) for r in product((1,2),repeat=m)][:6]
        rows += [tuple((j+1)**i for j in range(m)) for i in range(1,m)]
        for k in (m-2,m-1):
            for panel in combinations(rows,k):
                assert disjoint(panel,m)==complement(panel,m)
                tests+=1
        assert complement(rows[1-m:],m)
    print("Exact rank tests",tests)


def premium(w,x,k):
    return sum(b*max(a-k,0) for a,b in zip(x,w))-max(mean(w,x)-k,0)


def integral(w,x,y):
    ks = sorted({F(0),F(1),*x,*y,mean(w,x),mean(w,y)})
    f = [premium(w,x,k)-premium(w,y,k) for k in ks]
    return sum((b-a)*(c*c+c*d+d*d)/3 for a,b,c,d in zip(ks,ks[1:],f,f[1:]))


def stability():
    w = normalize((1,2,4))
    w2 = w[::-1]
    v = normalize((1,1,1))
    t,d = F(1,4),F(1,2)
    for i in range(4,20):
        h = F(1,2**i)
        x = (t,t,t+d)
        y = (t+2*h,t-h,t+d)
        assert integral(w,x,y)==4*h**3/49
        assert integral(v,x,y)>=(d/3-2*h)*h*h/9
        assert integral(w2,x,y)>h*h/1000
    print("Exact slow and repaired rates at 16 scales")


def check_orientation():
    # Three positive jump slots and a negative baseline for two reports.
    w = normalize((1,2))
    J = (F(1,3),)*3+(F(-1),)
    for a,b in product(range(6),repeat=2):
        x = F(a,5),F(b,5)
        X = (min(x),max(x),x[1],mean(w,x))
        for k in [F(i,18) for i in range(19)]:
            for sign in (-1,1):
                out = sum(j*max(0,sign*(t-k)) for j,t in zip(J,X))
                assert out == premium(w,x,k)
    print("Both orientations, an exact change of slot, 36 ordered contexts")


if __name__=="__main__":
    identification()
    geometry()
    stability()
    check_orientation()
