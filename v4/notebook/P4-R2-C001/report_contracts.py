"""Two clients' separate material incentives for passing a single revision bit."""
from fractions import Fraction as F
from itertools import product

import numpy as np
from scipy.optimize import brentq


def terms(z, d, w, v, g, c, eta, f, sigma):
    """Single choice of sign, Pareto exponent two. Works also with Fractions."""
    r = (1 + sigma*d*z)/2
    variance = d**2*(1-z*z)**2/(1-d*d*z*z)
    gain = w*w*variance/8
    b = 1/max(gain/gain, c/gain - eta)**2
    price = (1+sigma*g*z)/2
    delta = g*d*(1-z*z)/(4*r)
    exposure = 2*eta*gain/(r*delta)
    public_var = b*d**2*(1-z*z)**2/(4*r*(1-b*r))
    budget = b*(r*f + eta*gain)
    return r, gain, b, price, delta, exposure, public_var, budget, 8*budget/(v*v*public_var)


def verify():
    checks = 0
    for z, d, sigma, fee in product([F(i, 5) for i in range(-4,5)],
                                   (F(1,5), F(2,5), F(3,4)),
                                   (-1,1), (F(0), F(1,100))):
        w, v, g, c, eta = F(1,2), F(3,5), F(1,2), F(1,50), F(1)
        r, gain, b, price, delta, exposure, var, cost, need = terms(
            z,d,w,v,g,c,eta,fee,sigma)
        post = [(z+h*d)/(1+h*d*z) for h in (sigma,-sigma)]
        def cash(x):
            return fee+exposure*((1+sigma*g*x)/2-price-delta/2)
        assert cash(post[0])-fee == eta*gain/r
        assert cash(z) < fee and cash(post[1]) < fee
        assert cost == b*r*cash(post[0])
        assert gain == w*w*(r*(post[0]-z)**2+(1-r)*(post[1]-z)**2)/8
        rows = []
        for h in (-1,1):
            prior = (1+h*z)/2
            chance = b*(1+sigma*d*h)/2
            rows.append((prior*chance,prior*(1-chance)))
        report_var = F(0)
        for m,n in zip(*rows):
            report_var += (n-m-z*(n+m))**2/(n+m)
        assert report_var == var
        assert need*v*v*var/8 == cost
        full_var = b*8*gain/(w*w)
        assert var/full_var == (1-r)/(1-b*r)
        alt = terms(z,d,w,v,g,c,eta,fee,-sigma)
        assert alt[2] == b
        if r <= F(1,2):
            assert var >= alt[6] and need <= alt[-1]
        checks += 1
    print("exact prior/sensitivity/direction/fee cases", checks)


def trajectories(f, growth, dates=4096, count=2048):
    rng = np.random.default_rng(81923)
    z = np.zeros(count)
    h = np.where(rng.random(count)<.5, -1, 1)
    paid = np.zeros(count)
    realized_gain = np.zeros(count)
    flags = np.zeros(count)
    since_open = np.zeros(count, dtype=int)
    for t in range(1,dates+1):
        d, w, v, eta, c = .4, .5, .5, 1., .02
        T = 4*t**growth
        sigma = np.where(z <= 0, 1, -1)
        r = (1+sigma*d*z)/2
        gain = w*w*d*d*(1-z*z)**2/(8*(1-d*d*z*z))
        b = 1/np.maximum(1,c/gain-eta)**2
        var = b*d*d*(1-z*z)**2/(4*r*(1-b*r))
        transfer = b*(r*f + eta*gain)
        use = T*v*v*var/8 > transfer
        # Independent validator outcome is contracted bilaterally. The
        # public likelihood depends only on the sign and the posted wager.
        file_p = b*(1+sigma*d*h)/2
        signal = rng.random(count) < file_p
        p_plus, p_minus = b*(1+sigma*d)/2, b*(1-sigma*d)/2
        increment = np.where(signal,np.log(p_plus/p_minus),
                             np.log1p(-p_plus)-np.log1p(-p_minus))
        old = z.copy()
        z = np.tanh(np.arctanh(z)+np.where(use,increment/2,0))
        paid += np.where(use,transfer,0)
        realized_gain += T*v*v*((h-old)**2-(h-z)**2)/8
        flags += signal & use
        since_open = np.where(use,0,since_open+1)
    print(f"f={f:.3f} growth={growth:.2f} active_last={np.mean(since_open==0):.4f} "
          f"flags={np.mean(flags):.2f} mean_conf={np.mean((1+abs(z))/2):.4f} "
          f"right={np.mean((h*z>0) + .5*(z==0)):.4f} mean_cost={np.mean(paid):.4f} "
          f"material_gain={np.mean(realized_gain):.4f}")


if __name__ == "__main__":
    verify()
    for f in (0., .002, .02):
        for z in (0., .5, .8, .95):
            a = terms(z,.4,.5,.5,.5,.02,1.,f,-1)
            full_need = (f+a[1])/a[1]
            print(f"f={f:.3f} z={z:.2f} buy={a[2]:.6f} liability_slope={a[5]:.4f} "
                  f"cost={a[7]:.7f} required_jobs={a[-1]:.3f} full_need={full_need:.3f}")
        if f:
            need = lambda z: terms(z,.4,.5,.5,.5,.02,1.,f,-1)[-1]-4
            if need(0) < 0:
                print("constant pool 4 cutoff |z|",brentq(need,0,.9999))
        for growth in (0., .4):
            trajectories(f,growth)
