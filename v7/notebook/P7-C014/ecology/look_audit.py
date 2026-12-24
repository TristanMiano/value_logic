"""Independent integration check and sensitivity tests for look.py. Codex (GPT-6)."""
import numpy as np

import look as t
from ask_audit import schedules


def compare(g,e,r,a,b):
    p,x = np.zeros(17),np.zeros(17)
    p[0],p[-1] = e,1-e
    x[0],x[-1] = r,(.5-e*r)/(1-e)
    v = schedules(g,p,x,0.)
    y = g.copy()
    y[3:] = 0.
    z = schedules(y,p,x,0.)
    w = 2*schedules(y,p,x,.5)-z
    return a*w+b*z+(1.-a-b)*v


def main():
    rng = np.random.default_rng(143270)
    for _ in range(1024):
        g = rng.uniform(t.LOW,t.HIGH)
        a,b = rng.uniform(0,.5,2)
        e = rng.uniform(.001,.20)
        r = rng.uniform(-1.,.25)
        np.testing.assert_allclose(compare(g,e,r,a,b),t.earnings(g,e,r,a,b),atol=1e-13)
    for e in (1/8,1/31,1/128):
        live = (.5+e)/(1-e)
        z = 9*e**2/(8*(1-e))
        g = np.array([.50,.50,live,z,0.,0.])
        for a in (0.,.20):
            step = np.eye(6)[1]*1e-5
            derivative = (t.earnings(g+step,e,-1.,a,0.)-t.earnings(g-step,e,-1.,a,0.))/2e-5
            theory = -.6*1.5*e*(a+2*(1-a)*z)
            np.testing.assert_allclose(theory,derivative,atol=1e-11)
    print('1,024 mixtures agree and six sensitivity checks pass.')


if __name__=='__main__':
    main()
