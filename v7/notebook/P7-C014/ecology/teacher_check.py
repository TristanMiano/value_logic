"""Exact rational checks of the information gained from inconsistent prices."""
from pathlib import Path
import sys

from sympy import Rational as R, Matrix, zeros, ones, eye

from number import eq, make, physically_possible
from field import write


def skew(z,n):
    C = zeros(n)
    e = 0
    for i in range(n):
        for j in range(i+1,n):
            C[i,j] = z[e]
            C[j,i] = -z[e]
            e += 1
    return C


def test(n,s):
    D,O,M,w = make(n)
    physically_possible(M)
    m = D.cols
    weights = Matrix([R(i+1,m*(m+1)//2) for i in range(m)])
    W = Matrix.diag(*list(weights))
    Q = D.T[:,:n-1]
    P = Q*(Q.T*W*Q).inv()*Q.T*W
    d = D.T*Matrix([R(i,256) for i in range(n)])
    def parts(M,s):
        K = s*eye(m)+(1-s)*ones(m,1)*weights.T
        A = K.multiply_elementwise(D.T*M*D)
        known = K.multiply_elementwise(D.T*M*O)*ones(m,1)
        return A,known
    A,known = parts(M,s)
    h = known+D.T*w
    assert A == (1-s)*D.T*M*D*W
    t,r,l = R(1),R(3,4),R(2,5)
    x,y,v = [eq(A,h,d,a) for a in (t,r,l)]
    z = (eye(m)-P)*x/t
    B = D.T*skew(z,n)*D*W
    a = (r*x-t*y)/(r-t)
    q = t*r*B*(x-y)/(r-t)
    aa = (l*x-t*v)/(l-t)
    qq = t*l*B*(x-v)/(l-t)
    # New teacher, different purposes. No observation of its w or d.
    tc = R(3,5)
    AT,knownT = parts(M,R(1))
    XT = eq(AT,knownT-3*D.T*w,-2*d,tc)
    AT_recovered = D.T*skew((eye(m)-P)*XT/tc,n)*D*W-B
    assert AT_recovered == A
    assert d == a-t*r*AT_recovered*(x-y)/(r-t)
    if s != 0:
        theta = (1-s)/s
        assert d == a-theta*q
        assert q != qq
        k = next(i for i in range(m) if q[i]!=qq[i])
        assert theta == (a[k]-aa[k])/(q[k]-qq[k])
        if s<1:
            # Two response vectors agree. A third is needed for unknown s.
            ss = s*R(9,10)
            MM = M*s/ss
            physically_possible(MM)
            A2,known2 = parts(MM,ss)
            theta2 = (1-ss)/ss
            d2 = a-theta2*q
            h2 = (x-d2)/t-theta2*B*x
            assert P*d2==d2 and P*(h2-known2)==h2-known2
            assert x == eq(A2,h2,d2,t) and y == eq(A2,h2,d2,r)
            assert d2!=d and v!=eq(A2,h2,d2,l)
    else:
        assert z==zeros(m,1)
    return [n,m,str(s),int(s!=0),int(s not in (0,1)),1]


if __name__=='__main__':
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True,exist_ok=True)
    rows = [test(n,s) for n in range(3,7) for s in (R(0),R(1,3),R(1))]
    write(dest/'sharing.csv',['crops','offers','s','visible','two_insufficient_checked',
                               'teacher_transfer_checked'],rows)
    print(len(rows),'systems checked.')
