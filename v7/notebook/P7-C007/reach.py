"""Range of all attainable ranking gains for two bids. Includes any
number and kind of lessons and any linear control in the editable span."""
import numpy as np


def peak(offset,direction,target):
    """Sort roots and change only those positions at each crossing.

    Allow optimizing AFTER seeing all the labels. Distinct threshold
    grouping uses machine arithmetic. A conservative bound for nearly
    coincident roots is also returned.
    """
    op = abs(target).sum()
    if op==0:
        return 0.,0.
    nz = direction!=0
    if not np.any(nz):
        q = np.sign(offset)@target/op
        return q,q
    jumps = 2*np.sign(direction[nz])*target[nz]
    init = np.sign(offset[~nz])@target[~nz]-.5*jumps.sum()
    roots = -offset[nz]/direction[nz]
    rank = np.argsort(roots)
    xs,delta = roots[rank],jumps[rank]
    first = np.r_[0,np.flatnonzero(np.diff(xs)>0)+1]
    # A simultaneous fair split yields the midpoint, no better than the larger limit.
    gain = init+max(0.,np.add.reduceat(delta,first).cumsum().max())
    # Give every uncertain crossing a favorable order.
    sep = np.diff(xs)>1.e-8*(1+abs(xs[:-1])+abs(xs[1:]))
    groups = np.r_[0,np.flatnonzero(sep)+1]
    total = np.add.reduceat(delta,groups)
    favorable = np.add.reduceat(np.maximum(0.,delta),groups)
    safe = init+(np.r_[0.,total.cumsum()[:-1]]+favorable).max()
    assert safe>=gain-1.e-7
    return gain/op,safe/op


def oracle(x,l,m,t):
    """If all directions editable use a planar circle broken into two
    charts, one on each side of the first coordinate axis."""
    span = np.linalg.matrix_rank(m)
    if span==0:
        return peak(x@l,np.zeros(len(t)),t)
    if span==1:
        col = np.argmax((m*m).sum(0))
        return peak(x@l,x@m[:,col],t)
    a,b = peak(x[:,0],x[:,1],t)
    c,d = peak(-x[:,0],x[:,1],t)
    axis = max(0.,abs(np.sign(x[:,1])@t)/max(abs(t).sum(),1.e-12))
    return max(a,c,axis),max(b,d,axis)


def check():
    rng=np.random.default_rng(87)
    n=0
    for i in range(200):
        x=rng.integers(-5,6,(35,2))
        u=rng.integers(-6,7,len(x))
        l=rng.integers(-3,4,2)
        v=rng.integers(-5,6,2)
        a,b = peak(x@l,x@v,u)
        terms = {-(row@l)/(row@v) for row in x if row@v}
        points = sorted(terms|{-100.,100.})
        trials = [j/2+k/2 for j,k in zip(points,points[1:])]
        value=max(np.sign(x@(l+j*v))@u for j in trials)/abs(u).sum()
        np.testing.assert_allclose(a,value,atol=1.e-9)
        assert b>=a-1.e-9
        # Full span: normals to the rays through endpoints of all line segments.
        ph = (np.arctan2(x[:,1],x[:,0])+np.pi/2)%np.pi
        phi = np.unique(np.r_[ph,ph+np.pi,ph.min()+2*np.pi])
        angles = .5*(phi[1:]+phi[:-1])
        choice = x@np.stack([np.cos(angles),np.sin(angles)])
        full = (u@np.sign(choice)).max()/abs(u).sum()
        best,_ = oracle(x,l,np.eye(2),u)
        np.testing.assert_allclose(full,best,atol=1.e-9)
        n+=2
    print('verified ranking optima',n)


if __name__=='__main__':
    check()
