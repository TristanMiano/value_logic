"""Independent finite checks of task alignment bounds. Codex (GPT-6), P7-C013."""
from itertools import product, permutations
import numpy as np
from scipy.optimize import linprog
from identify import hull, ask, link, grouped, screen, match_count


def witness(first, second, change, shift, perm, bad, eps, width):
    """Assign common observations and verify both possible records directly."""
    old = np.r_[0.,0.,first]
    new = np.r_[change,second]
    assert abs(old[0]-old[1]-new[0]+new[1]) == width
    assert len(shift) == 3 and perm.shape == (3,len(old))
    assert np.all(np.sort(perm,axis=-1) == np.arange(len(old)))
    # bad lists latent indices in each world, one per row.
    assert all(len(set(rows))==3 for rows in bad)
    y = old + np.zeros_like(perm)
    z = new[perm] + np.array(shift)[:,None]
    p = np.arange(len(old)) == np.array(bad[0])[:,None]
    q = perm == np.array(bad[1])[:,None]
    x = np.where(p,z,np.where(q,y,(y+z)/2))
    assert np.all((abs(x-y)<=eps)|p)
    assert np.all((abs(x-z)<=eps)|q)
    return x


def two(P,Q,h,e,span=False):
    """Construct two worlds on P and Q, including approximate chains."""
    old = np.r_[P,Q]
    edge = h/2 - (2*e if span else 0)
    new = np.r_[P[0]-edge,(P[:-1]+P[1:])/2,(Q[:-1]+Q[1:])/2,Q[-1]+edge]
    m = len(P)+2
    n = len(old)+2
    perm = np.tile(np.arange(n),(3,1))
    perm[:2,m:] = np.roll(perm[:2,m:],1,axis=-1)
    perm[2,2:m] = np.roll(perm[2,2:m],-1)
    result = witness(old,new,[-h/2-2*e,h/2+2*e],[h/2,h/2,-h/2],perm,
                     ([1,m,0],[n-1,1,2]),e,h+4*e)
    return result,new


def check_constructions():
    count = 0
    for e, k, s in product([0,1,3],range(3,23),[0,2,10]):
        a = np.arange(k)*s
        p = np.tile(np.arange(k+2),(3,1))
        p[0,2:] = np.roll(p[0,2:],1)
        p[1,2:] = np.roll(p[1,2:],-1)
        x = witness(a,a,[-s-4*e,s+4*e],[s+2*e,-s-2*e,0],p,
                    ([1,k+1,0],[k+1,0,1]),e,2*s+8*e)
        if k == 3:
            low,high = hull(x[None],[k],e)
            assert high-low >= 2*s+8*e
        for m in range(1,k):
            P,Q = np.arange(m)*s+20,np.arange(k-m)*s
            if m == 1:
                P[0] = max(Q)
            y,b = two(P,Q,s+4*e,e,span=True)
            assert np.ptp(b[:m])==np.ptp(P) and np.ptp(b[m:])==np.ptp(Q)
            if m == 1:
                assert np.ptp(b)==np.ptp(Q)
            if k == 3:
                lo,hi = hull(y[None],[m,k-m],e)
                assert hi-lo >= s+8*e
            # Perturb steps on either side of the allowed center.
            two(P+np.arange(m)*8*e,Q,s+4*e,e)
            count += 2
        count += 1
    print("Verified pairs of indistinguishable worlds",count)


def lp(x,eps):
    """Independent extrema via explicit linear programs for a named slot."""
    values = []
    for switch1,switch2 in product(range(2),repeat=2):
        y = x.copy()
        for r,rev in enumerate([0,switch1,switch2]):
            if rev:
                y[r,3:] = y[r,3:][::-1]
        for bad in permutations(range(5),3):
            lhs, rhs = [],[]
            for a,s in product(range(3),range(5)):
                if s==bad[a]:
                    continue
                row = np.zeros(8)
                row[a] = row[3+s] = 1
                lhs.extend([row,-row])
                rhs.extend([y[a,s]+eps,-y[a,s]+eps])
            obj = np.zeros(8)
            obj[3:5] = [1,-1]
            for sign in (-1,1):
                r = linprog(sign*obj,lhs,rhs,bounds=(None,None))
                if r.success:
                    values.append(sign*r.fun)
                else:
                    assert r.status==2
    return [min(values),max(values)]


def check_programs():
    rng = np.random.default_rng(23816)
    for _ in range(10):
        x = rng.normal(size=(5,)) + rng.normal(size=(3,1))
        x[np.arange(3),rng.permutation(5)[:3]] += rng.normal(size=3)
        x += rng.uniform(-.08,.08,x.shape)
        x[1,3:] = x[1,3:][::-1]
        assert np.allclose(np.ravel(hull(x[None],[1,2],.08)),lp(x,.08))
    print("Hulls agree with independent linear programs on 10 test tables")


def check_finite():
    # Exhaust all assignments of three revisions at unit size, with signs,
    # when the three auxiliary values are -1,0,1 or repeats. Shift target
    # levels to zero since a shared shift has no effect on identification.
    data = []
    for levels in product(range(-1,2),repeat=3):
        for bad in permutations(range(5),3):
            for signs in product([-1,1],repeat=3):
                x = np.tile(np.r_[0.,0.,levels],(3,1))
                x[np.arange(3),bad] += signs
                data.append(x)
    misses = choices = 0
    for batch in np.split(np.array(data),135):
        lo,hi = screen(batch,0.)
        assert (lo<=0).all() and (hi>=0).all()
        assert np.all(grouped(batch)==0.)
        for form in ([2,3,4],[3,4,2],[4,2,3]):
            names = np.broadcast_to([0,1,*form],batch.shape)
            y = np.take_along_axis(batch,names,axis=-1)
            q = ask(y)
            lo,hi = hull(link(y,names,q),[1,2],0.)
            assert np.all(lo==0) and np.all(hi==0)
            choices += len(batch)
        lo,hi = hull(batch,[1,2],0.)
        misses += (hi>lo).sum()
    print("Exact grid, tables / cyclic tie orders / ambiguous fixed names",
          len(data),choices,misses)
    # Every small maximum matching by direct permutation search.
    sets = np.array(list(product(range(4),repeat=3)))
    a,b = np.repeat(sets,len(sets),0),np.tile(sets,(len(sets),1))
    for t in range(4):
        exact = np.max([(abs(a-b[:,p])<=t).sum(1)
                        for p in permutations(range(3))],0)
        assert np.all(exact==match_count(np.sort(a),np.sort(b),t))
    print("Maximum partial match sizes verified",4*len(a))


if __name__ == '__main__':
    check_constructions()
    check_programs()
    check_finite()
