"""Exact certificates for the two resolution regimes in projection.md."""
from fractions import Fraction as F

a, r, c = F(3, 4), F(9, 10), F(1, 125)
n, d, alpha = F(19, 200), F(9, 20), F(7, 20)
x = 1 - n - d - alpha
s = 1+r*r
v = (a, 0)
u = (1, -r)
q = (a*r*r/s, a*r/s)
pop = ((n, (0, 0)), (d, (0, a)), (alpha, q), (x, v))


def dot(l, m):
    return sum(i*j for i,j in zip(l, m))


def excess(w, h, recheck):
    total = F(0)
    outputs = []
    for p, z in pop:
        y = dot(w, z)
        if abs(y)<=h:
            y = 0
        outputs.append(y)
        shift = (dot(w, v)-y)/dot(w, w)
        err = tuple(i-shift*j-k for i,j,k in zip(v, w, z))
        total += p*(c if recheck and y==0 else dot(err, err)/8)
    return total, outputs


def main():
    L = a*a*d*(1-r)/8
    assert n*r == d*(1-r*r) and x==F(21,200)
    assert sum(q)<1 and min(q)>F(1,5) and dot(u,q)==0
    assert L==F(81,25600)
    assert min((n+alpha)*c,d*c)>L
    assert sum(p*dot((a-z[0],-z[1]),(a-z[0],-z[1]))/8 for p,z in pop)>c+L
    for h in (F('.22'), F('.60')):
        err, outputs = excess(u,h,False)
        assert err==L and outputs==[0,-a*r,0,a]
        assert h*h>2*F('.15')**2
    bound = (1+r)*F('.15')/r-a*(1-r)
    assert bound>F('.24') and d*bound**2/8>L
    w = (1, -F(4,5))
    err, outputs = excess(w,F('.037'),True)
    assert outputs[0]==0 and len(set(outputs))==4 and err<L
    print('dual prices', *(float(y) for y in q))
    print('excess after first fee. high threshold optimum', float(L),
          'low threshold alternative', float(err))


if __name__=='__main__':
    main()
