"""Exact calibration of separate lottery charts and a finite network check."""

from itertools import combinations, product

from sympy import Matrix, Rational as Q, sign, zeros

# Edge orientation is positive for first, negative for second local expression.
ROWS = ((0,1,Q(1,10),Q(13,60)), (0,2,Q(2,5),Q(2,5)), (0,3,Q(4,5),Q(7,10)),
        (1,2,Q(4,15),0), (1,3,Q(31,60),Q(19,30)), (2,3,Q(3,5),Q(1,2)))


def four_charts():
    A, rhs = zeros(6,6), zeros(6,1)
    for i,(u,v,p,q) in enumerate(ROWS):
        for node, score, s in ((u,p,1),(v,q,-1)):
            if node:
                A[i,2*node-2:2*node] = Matrix([[s*score,s]])
            else:
                rhs[i] -= s*score
    assert A.det() == Q(37,1500)
    x = A.inv()*rhs
    assert list(x) == [2,-Q(1,3),Q(1,2),Q(1,5),Q(3,2),-Q(1,4)]
    before = A[:-1,:]
    alternative = x - before.nullspace()[0]/2
    assert before*alternative == rhs[:-1,:]
    job = Matrix([[0,0,0,0,Q(1,2),1]])
    other = Matrix([[0,0,0,0,Q(7,10),1]])
    assert (other*x)[0] == (other*alternative)[0] == Q(4,5)
    print("first five, two positive-slope calibrations", list(x), list(alternative))
    assert all(alt[i] > 0 for alt in (x,alternative) for i in (0,2,4))
    print("chart 3's half service", (job*x)[0], (job*alternative)[0], "vs", Q(9,20))
    assert (job*alternative)[0] < Q(9,20) < (job*x)[0]

    dual = job*A.inv()
    assert list(37*dual) == [15,-54,2,18,-3,-36]
    tol = ((job*x)[0]-Q(9,20))/sum(abs(c) for c in dual)
    assert tol == Q(37,2560)
    adverse = x - A.inv()*Matrix([sign(c)*tol for c in dual])
    assert all(adverse[i] > 0 for i in (0,2,4)) and (job*adverse)[0] == Q(9,20)
    print("dual gain", sum(abs(c) for c in dual), "tie at", tol, "slopes", list(adverse[::2]))


def tree_rows(k, edges):
    incidence = zeros(len(edges),k-1)
    for i,(u,v) in enumerate(edges):
        if u:
            incidence[i,u-1] = 1
        if v:
            incidence[i,v-1] = -1
    trees = []
    for indices in combinations(range(len(edges)),k-1):
        if incidence[list(indices),:].det() != 0:
            trees.append(set(indices))
    packing = next(((t,s) for t in trees for s in trees if t.isdisjoint(s)), None)
    levels = [int(i in packing[0]) for i in range(len(edges))] if packing else range(len(edges))
    left = incidence.copy()
    for i, t in enumerate(levels):
        left[i,:] *= t
    assert (left.row_join(incidence).rank() == 2*k-2) == bool(packing)
    return packing is not None


def census():
    for k, max_mult in ((3,2),(4,1)):
        base = list(combinations(range(k),2))
        total, identified = 0, 0
        for mult in product(range(max_mult+1),repeat=len(base)):
            edges = [e for e,m in zip(base,mult) for _ in range(m)]
            total += 1
            identified += tree_rows(k,edges)
        print(k, "charts:", identified, "of", total, "graphs admit identifying levels")


if __name__ == "__main__":
    four_charts()
    census()
