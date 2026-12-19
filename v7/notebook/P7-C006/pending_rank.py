"""Exact ranks for a balanced and unbalanced delivery law.
Integer arithmetic throughout. Imports from the design for its grid and edges only.
"""
from pending import np, G, F, D, MID, X, Y, DELIVERY, CLOSURE, CROSS, THERE, BASIS
import sympy as sy


def integers(q):
    assert G==4
    m=int(q[0].sum())
    assert np.all(q.sum(1)==m)
    g=sy.Matrix(q.tolist())
    h=20*m*sy.eye(3)-7*g
    det=int(h.det())
    a=np.array((13*g*h.adjugate()).tolist(),dtype=np.int64)
    assert a.min()>=0 and np.all(a.sum(1)==det)
    # .3/(G-1) per unit, and the average of endpoints gives another 1/2.
    prob=(MID*2).astype(np.int64)@a.T
    weights=np.c_[20*det-prob.sum(1),prob]
    assert 0<=weights.min() and 20*det<10**12
    out=np.einsum('ij,ijk->ik',weights,(BASIS[X]-BASIS[Y]).astype(np.int64))
    assert np.all(out.sum(1)==0)
    return out


def rank(a):
    return sy.polys.matrices.DomainMatrix.from_Matrix(sy.Matrix(a.tolist())).rank()


def test():
    two=np.where(np.all(MID==[1.,0.,0.],axis=1)&np.all(abs(THERE)==[2,0,0],axis=1))[0]
    assert len(two)==1
    for last,required in [([4,1,0],F-2),([3,2,0],F-1)]:
        p=np.array([[0,4,1],[1,0,4],last])
        z=integers(p)
        a=rank(z[CLOSURE])
        b=rank(np.vstack((z[CLOSURE],z[two])))
        print('last row numerator',last,'unit',a,'plus one',b,flush=True)
        assert a==required and b==F-1


if __name__=='__main__':test()
