"""Independent numerical checks of voluntary restraint and voluntary restoration."""
import math
from scipy.optimize import brentq
import numpy as np

BETA = .81
GAMMA = .95
RHO = .75
A = RHO/(1-BETA)
J = BETA*GAMMA/(1-BETA)
E = .02
ROOT = brentq(lambda x: x+J*x**3-A, 0, 1)
H0 = ROOT**3
V0 = ROOT**4/(2*(1-BETA))
T = brentq(lambda x: x+2*J*x**3-A, 0, 1)
U = A/(1+2*J)


def allowed(z, u):
    return 2*z*u - u*u


def best(z):
    return max(0., allowed(z, min(2., max(-2., z))))


def ideal(p, y):
    h = p*y
    z = A-J*h
    v = p*(allowed(z, y)-p/2)/(1-BETA)
    return v, z


def price(p, y):
    v, z = ideal(p, y)
    strongest = p if p < 1 else allowed(z, y)
    def slack(d):
        return BETA*d*(v-V0)+strongest-best(z+d*(ROOT-z))
    d = brentq(slack, 0, 1)
    minimum = (best(z)-strongest)/BETA
    print('discipline', p, y, z, v, 'd', d, 'K', minimum, v-V0)
    # At the binding charge isolate the permitted and best rival action.
    t = p if p < 1 else 1.
    good = v*BETA + (0. if p < 1 else allowed(z, y)-t)
    other = (v*(1-d)+V0*d)*BETA + max(0., best(z+d*(ROOT-z))-t)
    assert abs(good-other) < 1e-10


def terms(r, k=4., h=U, error=E):
    s = error*(1-r)
    D = 1-BETA+BETA*s
    z = A-J*h + J*(h-H0)*s/D
    pre = allowed(z,h)-.5-(1-BETA)*V0
    w = (pre-BETA*error*r*k)/D
    critical = pre/(1-BETA+BETA*error)
    zd = RHO+BETA*(r*(z-GAMMA*h)+(1-r)*(ROOT-GAMMA*H0))
    deterrent = BETA*(1-error)*((1-r)*w+r*k)
    return w, critical, z, zd, deterrent-max(1, best(zd))+allowed(z,h)


def policy(r, k, h=U, err=E, d=1.):
    # Conditional mass of compliant holders and future mean amendments
    # from direct forward transitions after the initial choice. With the
    # good continuation evaluation, the first payment being compared is
    # not counted in advance.
    out = []
    for record in (err, d):
        z = 0.
        cost = 0.
        alive = 1.
        mark = record
        yh = np.array([h, ROOT])
        pay = np.array([1., ROOT**2])
        previous = np.array([0., 0.])
        for j in range(1, 401):
            reset = mark*r
            now = alive-mark*(1-r)
            mass = np.array([now, 1.-now])
            hh = pay*yh
            # q-th moment of past changes weighted by currently active regime.
            shifted = mass*hh
            flow = ((2*A)*hh - pay*(yh*yh+pay/2))@mass
            cost += BETA**j*(flow - reset*k)
            # Sum the interactions with previous changes in each still-active
            # term, using the full effect of each change on subsequent jobs.
            cost -= BETA**j * 2*GAMMA * (previous @ hh)
            previous += shifted
            moved = previous[0]*err*(1-r)
            previous += np.array([-moved, moved])
            alive, mark = now, now*err
            z += BETA**j*(RHO/BETA - GAMMA*hh@mass)
        out.append((z, cost))
    return out


def brute(r, k):
    # Evaluate the expected continuation by simulating future mean *shifts*.
    # Each later holder's linear term for future work has total coefficient
    # RHO/(1-BETA), not just the next date's RHO.
    w, _, z, zd, slack = terms(r,k)
    clean, fault = policy(r,k)
    assert np.allclose([clean[0],fault[0]], [z,zd])
    assert np.isclose(clean[1], BETA*(V0+w-E*((1-r)*w+r*k)))
    assert np.isclose(fault[1], BETA*(V0+r*(w-k)))
    charge = np.linspace(0,1,51)
    attempts = np.linspace(-2.,2.,401)
    rival = (2*zd*attempts-attempts**2)[None,:]-charge[:,None]*(attempts!=0)
    comply = clean[1]+2*z*U-U**2-charge
    measured = np.min(comply-rival.max(1)-fault[1])
    assert slack-1e-9 <= measured <= slack+.000026


def main():
    price(T*T,T)
    price(1.,U)
    for r in [0., brentq(lambda r:terms(r)[0]-4,0,1), 1.]:
        print('restore',r,terms(r))
        brute(r,4.)
    print('probability',.9*E/(1-.9*(1-E)))


if __name__ == '__main__':
    main()
