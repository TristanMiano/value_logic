"""Rational certificates for the missing-price table, with exact grid bounds."""
from sympy import Matrix, Rational as R, symbols, Poly, factor

GRID = 1800
BASES = [
    [(0,0),(1,1335),(2,743),(2,744),(2,1800)],
    [(0,522),(1,1165),(1,1800),(2,687),(2,688),(2,1420)],
]
x = symbols("x")
pay = [8*x**2, 2*x**2, 4*(1-x)**2]


def certify(basis, width=6000):
    k = len(basis)-3
    def column(i, t):
        return Matrix([int(i==j) for j in range(3)]+
                      [(-1 if i==2 else 1)*t**(2*j) for j in range(1,k+1)])
    a = Matrix.hstack(*(column(i,R(j,GRID)) for i,j in basis))
    cost = Matrix([pay[i].subs(x,R(j,GRID)) for i,j in basis])
    b = Matrix([1,1,2]+[0]*k)
    weights = a.inv()*b
    assert min(weights) >= 0 and a*weights == b
    price = a.inv().T*cost
    upper = weights.dot(cost)/8
    lower = 0
    for i,mass in enumerate([1,1,2]):
        slack = Poly(pay[i]-price.dot(column(i,x)), x)
        # Chord interpolation error <= max |f''| / (8 width^2).
        curvature = sum(abs(c) for c in slack.diff().diff().all_coeffs())
        least = min(slack.eval(R(j,width)) for j in range(width+1))
        lower += mass*(price[i]+least-curvature/(8*width**2))/8
    print(2*k, float(lower), float(upper))
    assert 0<=upper-lower<R(1,100000)
    return lower, upper


def full():
    t=x**2
    q=R(9,4)*t**3-3*t**2+R(25,12)*t+R(11,81)-R(7,4)*(t-R(1,9))**2*(t-R(4,9))**2
    a = 863+1206*x-90*x**2-1134*x**3-567*x**4
    assert factor(q-x-(3*x-1)**2*(3*x-2)**2*a/26244)==0
    assert a.subs(x,1)>0
    for j in (1,2):
        tangent = (R(j,3)+t/R(j,3))/2
        residual = factor((tangent-q)/(9*t-j*j)**2)
        print("tangent residual",residual)
        if j==1:
            assert factor(residual-(10-9*t)/324-R(7,4)*(t-R(4,9))**2/81)==0
        else:
            assert factor(residual - ((t-R(7,9))**2*R(27,16)+(t-R(1,9))**2/16)/81)==0
    print("8+ exact 1/2")


if __name__=="__main__":
    lo,hi = certify(BASES[0])
    assert R(43857,100000) < lo <= hi < R(43859,100000)
    lo,hi = certify(BASES[1])
    assert R(49253,100000) < lo <= hi < R(49255,100000)
    full()
