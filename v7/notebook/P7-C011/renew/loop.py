"""Exact arithmetic for the three-objective cycles in loop.md. No input data."""
from fractions import Fraction as Q

# z = x+i sqrt(3) y. The triangle has face x=1, -1 <= y <= 1.
ROT = (Q(-1,2), Q(1,2))          # +120 degrees
BACK = (ROT[0], -ROT[1])


def times(u,v):
    x,y = u
    a,b = v
    return x*a-3*y*b, x*b+y*a


def normals(z):
    return (z[0], times(BACK,z)[0], times(ROT,z)[0])


def witness(eps,k,m,h):
    # C=I+eps*R for R the cyclic shift.
    den = 1-eps+eps*eps+k
    a,r = (1-eps/2+k)/den, eps/(2*den)
    assert a>1 and r>a-1
    factor = (a,r)
    w = BACK
    for _ in range(m):
        w = times(w,factor)
    # End of projected slide on one edge to end of slide on the next.
    L = a**h*w[0]
    intercept = a**h*w[1]+r*(a**h-1)/(a-1)
    s = intercept/(1-L)
    z = (Q(1),s)
    assert abs(s)<1
    path = [z]
    gaps = []
    for i in range(m):
        z = times(factor,z)
        if i+1 < m:
            gaps.append(1-max(normals(z)))
            path.append(z)
    x,y = times(BACK,z)
    entry = y
    gaps.extend([x-1,1-abs(y)])
    for _ in range(h):
        path.append(times(ROT,(Q(1),y)))
        x,y = times(factor,(Q(1),y))
        gaps.extend([x-1,1-abs(y)])
    assert min(gaps)>0 and y==s
    assert len(path)==m+h
    all_points = set()
    for _ in range(3):
        all_points.update(path)
        path = [times(ROT,z) for z in path]
    assert len(all_points)==3*(m+h)
    print('leak',eps,'bill',k,'flight',m,'slide',h,'period',len(all_points),
          'entry',round(float(entry),8),'exit',round(float(s),8),
          'edge slope',round(float(L),9),'return slope',round(float(L**3),9),
          'gap',float(min(gaps)))
    return L


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    assert 0 < witness(Q(1,40),Q(1),61,259) < 1
    assert witness(Q(1,40),Q(1),62,258) > 1
    assert 0 < witness(Q(1,160),Q(2,25),128,599) < 1
