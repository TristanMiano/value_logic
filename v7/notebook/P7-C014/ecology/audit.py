"""Direct summation over both offers, choices and all crop yields."""
import itertools
import numpy as np
import field

ITEMS = [np.array([3]*100),np.array([2]*70+[5]*30),np.array([4]*55+[1]*45)]
PAIRS = [(0,1),(1,2),(2,0)]


def evaluate(b, opponent, s, additive=False):
    out = 0.
    for i,j in itertools.product(range(3),repeat=2):
        prob = (1-s)/9 + (s/3 if i==j else 0)
        for k,l in itertools.product(range(2),repeat=2):
            p = .5 + (1-2*k)*b[i]
            q = .5 + (1-2*l)*opponent[j]
            a,c = ITEMS[PAIRS[i][k]],ITEMS[PAIRS[j][l]]
            diff = a[:,None]-c
            expected = ((diff/10).mean() if additive else .5*np.sign(diff).mean())
            out += prob*p*q*expected
    fees = sum(abs(x)*abs(x)/2 for x in b)/3
    return out-fees


def check():
    r = np.random.default_rng(140272)
    for pay,linear in [(field.M,False),(field.LINEAR,True)]:
        for s in field.SCHEDULE:
            b = field.equilibrium(s,pay)
            t = field.prices(s,field.composition(b),pay)
            np.testing.assert_allclose(b,t,atol=1e-13)
            assert np.max(abs(b))<.25
            for _ in range(5):
                x,y = r.uniform(-.36,.36,(2,3))
                direct = evaluate(x,y,s,linear)
                assert abs(field.net(x,y,s,pay)-direct)<1e-12
                opt = field.prices(s,field.composition(y),pay)
                regret = evaluate(opt,y,s,linear)-direct
                centered = opt-opt.mean()
                gap = evaluate(opt,y,s,linear)-evaluate(centered,y,s,linear)
                assert abs(regret-np.mean((opt-x)**2)/2)<1e-12
                assert abs(gap-s*s*pay[field.IDX,field.NEXT].sum()**2/18)<1e-12
            # Check the exposed reporting data path at opening.
            u = field.colony(14,s,.0025,False,False,1,pay,np.array([0]))[0]
            x = np.array([.12,.12,-.24])
            t = field.prices(s,field.composition(x),pay)
            assert abs(u[7]-.5-evaluate(x,x,s,linear))<1e-12
            assert abs(u[5]-np.mean((t-x)**2)/2)<1e-12
            assert abs(u[3])+abs(u[4])+abs(u[6])<1e-12
        if linear:
            assert np.max(abs(field.equilibrium(0,pay)-field.equilibrium(1,pay)))<1e-13
    print('Passed pair-by-pair enumeration, equilibrium, price loss and opening census.')


if __name__=='__main__':
    check()
