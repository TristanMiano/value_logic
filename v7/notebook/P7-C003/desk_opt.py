"""Scalar optima, separate from the search over programs. P7-C003."""
import sys

from numpy.polynomial import Polynomial as Poly
from scipy.optimize import brentq

from desk import SETTINGS
from measure import table


def solve(d, l):
    def q(r):
        return min(1., .30*(1+d)/(.5+.60*d*(l+(1-l)*r)))
    def marginal(r):
        z = q(r)
        return (.30*(1+d)*z - (.25+.30*d*(l+2*(1-l)*r))*z**2 - .22*r)
    def gain(x,r):
        return r*(.30*(1+d)*x - (.25+.30*d*(l+(1-l)*r))*x*x) - .11*r*r
    r = brentq(marginal,0.,1.)
    z = q(r)
    M = .22*r - z*z/4
    assert abs(M-.30*d*l*z*z)<1e-10 and 0<z<1
    assert abs(2*M/z)<=1
    X = Poly([0.,1.])
    cap = .88**.5
    points = [0.,cap,1.]
    for law, low, high in [(X*X/.88,0.,cap),(1.,cap,1.)]:
        for t in gain(X,law).deriv().roots():
            if abs(t.imag)<1e-9 and low<t.real<high:
                points.append(t.real)
    def direct(y):
        return gain(y,min(1.,y*y/.88))
    best = max(points, key=direct)
    return dict(d=d, visible=l, value=z, keep=r, price=M, gross_priced=gain(z,r),
                direct=best, restricted=direct(best), advantage=gain(z,r)-direct(best))


if __name__=='__main__':
    table(sys.argv[1],'desk_opt',[solve(d,l) for d,l in
        dict.fromkeys((d,l) for d,l,_,_ in SETTINGS)])
