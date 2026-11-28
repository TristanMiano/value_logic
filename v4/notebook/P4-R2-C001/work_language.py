"""Exact relations between paid work, identifiable frequencies and later conditioning."""

from fractions import Fraction as F
from itertools import combinations, product

from sympy import Matrix, Rational as R, eye


def event(mask, n):
    return Matrix([int(bool(mask & (1 << i))) for i in range(n)])


def conditioning(menu):
    """Recover direct-sum blocks without inspecting all subsets as candidates."""
    basis = Matrix.vstack(*[v.T for v in menu]).rowspace()
    matrix = Matrix.vstack(*basis)
    projection = matrix.T * (matrix * matrix.T).inv() * matrix
    n = matrix.cols
    unseen = set(range(n))
    blocks = []
    while unseen:
        found = {min(unseen)}
        frontier = found.copy()
        while frontier:
            i = frontier.pop()
            new = {j for j in unseen-found if projection[i,j] != 0}
            frontier.update(new)
            found.update(new)
        unseen -= found
        blocks.append(found)
    return projection, blocks


def menu_checks():
    n = 4
    ones = event(15,n)
    masks = list(range(1,8))  # one of each complementary nonconstant pair
    events = [event(e,n) for e in range(16)]
    checked = 0
    for size in range(len(masks)+1):
        for chosen in combinations(masks,size):
            rows = [ones]+[events[i] for i in chosen]
            projection, blocks = conditioning(rows)
            for e in events:
                selector = Matrix.diag(*e)
                covering = all(len({e[i] for i in block})==1 for block in blocks)
                multiplication = all(projection*selector*v == selector*v for v in rows)
                assert covering == multiplication
                assert covering == (projection*selector == selector*projection)
                if covering:
                    assert projection*e == e
                    assert projection*(ones-e) == ones-e
                checked += 1
    print("Work menus / exact event comparisons", 128, checked)

    a = Matrix([0,0,1,1])
    b = Matrix([0,1,0,1])
    both = a.multiply_elementwise(b)
    print("Work rows / individually identified events / events safe for conditioning every work value")
    for name, jobs in (("A",[a]),("A,B",[a,b]),("A,B,both",[a,b,both])):
        projection, blocks = conditioning([ones,*jobs])
        identified = sum(projection*e==e for e in events)
        usable = 2**len(blocks)
        print(name,identified,usable)
    assert conditioning([ones,a,b])[1] == [{0,1,2,3}]
    assert conditioning([ones,a,b,both])[0] == eye(4)
    graded=Matrix([0,R(1,4),R(1,2),1])
    projection,blocks=conditioning([ones,a,graded])
    assert sum(projection*e==e for e in events)==4 and len(blocks)==1
    assert projection*a.multiply_elementwise(graded)!=a.multiply_elementwise(graded)

    # Minimal completion that keeps each region of the A-partition usable.
    base = Matrix.vstack(ones.T,a.T,b.T)
    completion = Matrix.vstack(base*Matrix.diag(*a),base*Matrix.diag(*(ones-a)))
    assert completion.rank()-base.rank()==1


def physical_pair():
    """The owner receives one completed two-step job for two successful stages."""
    eps = F(1,5)
    distributions = ((F(1,2),0,0,F(1,2)), (0,F(1,2),F(1,2),0))
    types = tuple(product((0,1), repeat=2))
    patterns = types

    def report(mixture, yes_a, yes_b):
        total = F(0)
        for (a,b), prob in zip(types,mixture):
            pa,pb = (1-eps if a==yes_a else eps), (1-eps if b==yes_b else eps)
            total += prob*pa*pb
        return total

    same = [report(w,1,1) for w in distributions]
    independent = F(1,4)
    informed = F(0)
    for ra,rb in patterns:
        likelihoods = [report(w,ra,rb)/2 for w in distributions]
        weight = sum(likelihoods)
        shared = sum(p*q for p,q in zip(likelihoods,same))/weight
        informed += weight*max(shared,independent)
    gain = informed-independent
    assert same == [F(17,50),F(4,25)]
    assert gain == F(81,5000)
    fee = F(3,100)
    print("Both stages, same worker by supplier / split across workers", *same, independent)
    print("Value of paired test per future job / two jobs less fee", gain, 2*gain-fee)


def joint_range(eps):
    """Allow arbitrary dependence of the two Bernoulli results within each old type."""
    marginals = [eps,1-eps]
    boxes = [(max(F(),x+y-1),min(x,y)) for x,y in product(marginals,repeat=2)]
    def contrast(r):
        return r[0]-r[1]-r[2]+r[3]
    vertices = list(product(*boxes))
    assert min(map(contrast,vertices)) == 1-4*eps
    assert max(map(contrast,vertices)) == 1
    if eps >= F(1,4):
        hidden = (0,(1-2*eps)/2,(1-2*eps)/2,1-2*eps)
        assert all(l<=v<=u for (l,u),v in zip(boxes,hidden)) and contrast(hidden)==0
    count = 0
    for p00,p01,p10 in product(range(9),repeat=3):
        p11=8-p00-p01-p10
        if p11<0:
            continue
        weights=[F(x,8) for x in (p00,p01,p10,p11)]
        values=[sum(p*v for p,v in zip(weights,r)) for r in vertices]
        assert min(values)==(1-2*eps)*weights[3]
        assert max(values)==eps+(1-2*eps)*weights[3]
        count+=len(values)
    return count


def repeat_work():
    # Distinct old response profiles, possibly confounded under single jobs.
    first = [R(1,5), R(2,5), R(3,5), R(4,5)]
    for length in range(4):
        rows = Matrix([[x**k for x in first] for k in range(length+1)])
        assert rows.rank()==length+1
    print("Distinct four-level job, grouped-observation ranks:", [1,2,3,4])


if __name__ == "__main__":
    menu_checks()
    physical_pair()
    print("Joint-response vertices across mixture grids",
          sum(joint_range(e) for e in [F(1,10),F(1,5),F(1,4),F(1,3),F(2,5)]))
    repeat_work()
