"""Compare archived conditional counts to explicit rival menus and direct pilots."""
import numpy as np
import itertools
import mandate as a
import audit as au
import field as f


def main():
    for role,h,s in itertools.product(a.TYPES,(0,1),a.HABITATS):
        b,u = a.legacy(role)
        cen = b-b.mean()
        target = cen if h else b
        probs = a.archive_probs(role,s).reshape(3,2,2)
        direct = np.zeros_like(probs)
        for e,g in itertools.product(range(3),repeat=2):
            imp = s*(e==g)+(1-s)/3
            assert imp>=0
            for x,y in itertools.product(range(2),repeat=2):
                i,j = au.PAIRS[e][x],au.PAIRS[g][y]
                p = (.5+(1-2*x)*b[e])*(.5+(1-2*y)*b[g])*imp/3
                direct[e,x,1] += p*(.5+f.M[i,j])
                direct[e,x,0] += p*(.5-f.M[i,j])
        np.testing.assert_allclose(probs,direct,atol=1.e-12)
        np.testing.assert_allclose(f.composition(b),f.composition(cen))
        change = a.gross(cen,target,s,u)-a.gross(b,b,s,u)
        ref = au.evaluate(cen,target,s)-au.evaluate(b,b,s)
        assert abs(change-ref)<1.e-12
        assert abs(change/a.g-(1-2*s*(1-h)))<1.e-12
    print('Both private interests, both powers, three matching laws independently summed.')


if __name__=='__main__':
    main()
