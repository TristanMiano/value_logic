"""Rational root and interval checks for the subsidy switch proof.

Every sign query is on exact polynomials over Q. No tolerance for a
near-root is needed. SymPy handles rational polynomial root counting.
"""
import sympy as sp

x, b = sp.symbols('x b')
Q = sp.Rational
a, t = Q('.06'), Q('.20')
p = Q('.45')
rate = Q('.76')
V = [rate*(7*u*x**2+3*(u*x**2)**3)/10-2*u*x**3/3 for u in (p,1)]
J = sp.expand(sum(v*v+2*b*v for v in V)/2)
D = sp.cancel(sp.diff(J,x)/x)
J1 = J.subs(x,1)


def positive(expr, var=x, lo=0, hi=1):
    poly = sp.Poly(expr,var)
    if poly.degree()>0:
        assert poly.count_roots(lo,hi)==0
    assert poly.eval(lo)>0 and poly.eval(hi)>0


def run():
    for v in V:
        positive(a+v)
        positive(Q('.4')-v)
    # Direct-only unconstrained projection is inside the fee range.
    y = sp.cancel((p*V[0]+V[1])/(1+p*p))
    positive(sp.cancel(y/x**2))
    positive(Q('.4')-y)
    positive(2-sp.cancel(y/x**2)-2*x/3)
    # Number of stationary points cannot change on this interval.
    disc = sp.Poly(sp.discriminant(D,x), b)
    assert disc.count_roots(a,t)==0
    assert sp.Poly(D.subs(b,a),x).count_roots(0,1)==2
    for side, sign in [('0',1),('.59',1),('.62',-1),
                       ('.83',-1),('.92',1),('1',1)]:
        positive(sign*D.subs(x,Q(side)),b,a,t)
    # A tie with the high peak can occur at at most one b.
    tie = sp.Poly(sp.resultant(D,J-J1,x),b)
    assert tie.count_roots(a,t)==1
    roots = tie.intervals(eps=Q(1,10**10),inf=a,sup=t)
    print('subsidy tie', [tuple(map(float,i)) for i,_ in roots])
    # Determine signs avoiding approximate extrema.
    positive((J1-J).subs(b,a),x,Q('.59'),Q('.62'))
    assert (J-J1).subs({x:Q('.60'), b:t})>0
    for e, ceiling in ((a,Q('.0063')),(t,Q('.0116'))):
        net = J.subs(b,e)/(2*(e+Q('.40')))
        positive(ceiling-net,x,Q('.83'),Q('.92'))
        assert net.subs(x,Q('.60'))>ceiling and net.subs(x,1)>ceiling
    print('interior prices, stationary points and barrier checks passed')


if __name__=='__main__':
    run()
