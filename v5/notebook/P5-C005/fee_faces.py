"""Compare a tree-only inequality with all ordered level sets of a small tree."""
from fractions import Fraction as F
from itertools import product
from random import Random
from source_switch import clip


def profile(z,s):
    pair=clip([F(1,2)]*2,[F(x,100) for x in z[:2]],s/10)
    return clip([F(1,3)]*3,pair+[F(z[2],100)],s/50)


def local(tree,p):
    def mass(t):
        return sum(p[i] for i in t)
    for t,w in tree.items():
        for u in tree:
            if not u<t or any(u<v<t for v in tree):
                continue
            for i in u:
                path=sum(k for v,k in tree.items() if i in v and v<=u)
                if path*(mass(t)-mass(u))>w*p[i]:
                    return False
    return True


def faces(tree,p):
    # Enumerate all ordered partitions. Form the projected vector by averaging
    # one maximizing vertex over components, then test against all cut bounds.
    n=len(p)
    events=[set(j for j in range(n) if m>>j&1) for m in range(1,2**n-1)]
    costs=[sum(w for t,w in tree.items() if t&e and t-e) for e in events]
    for levels in product(range(n),repeat=n):
        if len(set(levels))!=max(levels)+1:
            continue
        groups=[{i} for i in range(n)]
        r=[0]*n
        for t,w in tree.items():
            for sign in [-1,1]:
                peak=max(sign*levels[i] for i in t)
                both=[i for i in t if sign*levels[i]==peak]
                union=set().union(*(groups[i] for i in both))
                for i in union:
                    groups[i]=union
                r[both[0]]+=sign*w
        def coord(i):
            g=groups[i]
            return F(p[i]*sum(r[j] for j in g),sum(p[j] for j in g))
        a=[coord(i) for i in range(n)]
        if any(sum(a[i] for i in e)>c for e,c in zip(events,costs)):
            return False
    return True


if __name__=="__main__":
    assert profile([5,95,25],F(1))==profile([7,95,23],F(1))==[F(28,100),F(69,100),F(28,100)]
    assert profile([5,95,25],F(2))==profile([6,94,25],F(2))==[F(44,100),F(44,100),F(37,100)]
    assert profile([7,95,23],F(2))==[F(45,100),F(45,100),F(35,100)]
    assert profile([6,94,25],F(1))!=profile([5,95,25],F(1))
    rng=Random(5328)
    for nodes in [("012","01"),("0123","01","23"),("0123","012","01"),
                  ("01234","01","234","23")]:
        sets=[frozenset(map(int,t)) for t in nodes]
        n=len(sets[0])
        good=0
        for j in range(44):
            p=[rng.randint(1,5) for i in range(n)]
            tree={t:rng.randint(1,3**len(t)) for t in sets}
            if j==0:
                p=[1]*n
                tree={t:len(t) for t in sets}
            b=local(tree,p)
            assert b==faces(tree,p)
            good+=int(b)
        print(nodes,good,"pass the test,",44-good,"fail")
