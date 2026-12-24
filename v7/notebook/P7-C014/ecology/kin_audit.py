"""Direct comparisons, strategic equivalence, and two measurements that fail."""
import numpy as np

import field as f
import kin


def counterexample():
    # Replace every yield by 6 minus that yield for the reversed contest.
    # At zero matching both laws have the same required center of zero.
    a = np.array([.12,-.12,0.])
    solo = []
    for sign in (1,-1):
        M = sign*f.M
        gamma = M[f.IDX,f.NEXT].mean()
        m = M[f.IDX,f.NEXT]
        v = np.linalg.lstsq(f.D.T,gamma-m,rcond=None)[0]
        d = a-.5*gamma*f.J@a
        u = np.linalg.lstsq(f.D.T,d,rcond=None)[0]
        for r in (0,.5,.75):
            e = m-gamma+f.D.T@v
            b = np.linalg.solve(np.eye(3)-(1-r)*gamma*f.J,r*d+(1-r)*e)
            t = (1-r)*f.prices(0,f.composition(b),M)+f.D.T@(r*u+(1-r)*v)
            np.testing.assert_allclose(t,b,atol=1e-13)
            if r in (0,.5):
                np.testing.assert_allclose(b,r*a,atol=1e-13)
        solo.append(d)
        print('Sign',sign,'third response',b,'solo',d)
    assert solo[0][2]<0<solo[1][2]


def check():
    rng = np.random.default_rng(140277)
    for _ in range(64):
        pay = f.prize(rng.uniform(.54,.8),rng.uniform(.46,.61))
        p = rng.permutation(3)
        pay = pay[np.ix_(p,p)]
        s = rng.uniform(-.5,1)
        b,c = rng.uniform(-.3,.3,(2,3))
        v,u = rng.uniform(-.05,.05,(2,3))
        rel = rng.uniform()
        T = f.prices(s,f.composition(c),pay)
        best = (1-rel)*T+f.D.T@((1-rel)*v+rel*u)
        x = kin.direct(best,c,s,rel,pay,u,v)
        y = kin.direct(b,c,s,rel,pay,u,v)
        assert abs(x-y-np.mean((b-best)**2)/2)<1.e-13
        # Absolute concern and opposite concern with offsetting care for rival.
        assert abs(kin.direct(b,c,s,rel,pay,-u,v,2*u)-y)<1.e-13
        # With ordinary random rivals, different u and fixed v: constant across own bids.
        for own in (b,c):
            change = kin.direct(own,c,s,0,pay,u,v)-kin.direct(own,c,s,0,pay,-u,v)
            assert abs(change-2*f.composition(c)@u)<1.e-13
        # Before and after a common move both share the same population marginal.
        current = kin.direct(c,c,s,0,pay,u,v)
        replacement = kin.direct(b,b,s,0,pay,u,v)
        delta = f.composition(b)-f.composition(c)
        fee = np.mean(b*b-c*c)/2
        assert abs(replacement-current+fee-delta@u)<1.e-13
        # Explicit exposure response.
        eq = kin.ideal(pay,s,u,v)
        gamma = (1-s)*pay[f.IDX,f.NEXT].mean()
        exact = kin.forecast(eq,gamma,f.D.T@u)[0][0]
        np.testing.assert_allclose(exact,f.D.T@u,atol=1.e-11)
    # The zero correction case has a well-defined answer.
    flat = np.tile(np.array([.12,-.12,0.]),(3,1))
    np.testing.assert_allclose(kin.forecast(flat,.1,flat[0])[0][0],flat[0],atol=1.e-13)
    print('Checked 64 payoff laws and the zero correction case.')


if __name__=='__main__':
    check()
    counterexample()
