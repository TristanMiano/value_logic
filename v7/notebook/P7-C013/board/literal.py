"""Separate square by square rules, pass checks and numerical minimax."""
import itertools
import numpy as np
from numba import njit
import league as L
import archive as A


@njit(cache=True)
def prefix(n, left, seed, style):
    np.random.seed(seed)
    v = np.empty(n*n, np.int32)
    steps = np.empty(2*n*n, np.int32)
    b, p, q = L.opening(n, left, style, v, steps)
    return b, p, steps[:q]


def play(b, p):
    n = len(b)
    for i, j in zip(*np.where(b == 0)):
        flips = []
        for s,t in itertools.product((-1, 0, 1), repeat=2):
            if s == t == 0:
                continue
            line = []
            for k in range(1, n+1):
                x, y = i+s*k, j+t*k
                if not (0 <= x < n and 0 <= y < n):
                    break
                if b[x,y] != -p:
                    if b[x,y] == p:
                        flips.extend(line)
                    break
                line.append((x,y))
        if flips:
            after = b.copy()
            after[i,j] = p
            for x,y in flips:
                after[x,y] = p
            yield (i,j), after


def exact(b, p, tasks, passed=False):
    childs = [exact(y,-p,tasks) for z,y in play(b, p)]
    if not childs:
        if passed:
            m = int(b.sum())
            group = int(np.searchsorted([-len(b)+1, 0, 1, len(b)], m, side='right'))
            return tasks[:,group], 1
        return exact(b, -p, tasks, True)
    val, mass = zip(*childs)
    return (np.min(val,0) if p<0 else np.max(val,0)), sum(mass)


def check():
    repeat = 0
    heads = [A.reward(o) for o in A.ORDERS]
    caps = [tuple(int(bool(w & (1 << i))) for i in range(5)) for w in range(32)]
    tasks = np.array(caps+heads+[(3., -9., .2, .2, 15.)])
    for n in (8,26):
        for left in (4,6,7):
            for style in (-1,0,1):
                seed = int(31317+n*left+style)
                b, p, trace = prefix(n,left,seed,style)
                x = np.zeros((n,n),np.int8)
                h = n//2-1
                x[h:h+2,h:h+2] = [[-1,1],[1,-1]]
                player = 1
                for z in trace:
                    k = z//(n+2)-1, z%(n+2)-1
                    move = dict(play(x,player))
                    if z >= 0:
                        x = move[k]
                    else:
                        assert not move
                    player *= -1
                assert np.array_equal(b.reshape(n+2,n+2)[1:-1,1:-1], x)
                if p:
                    assert p == player
                src, loc, bits, features, tree = L.generate(n,2,left,seed,style)
                if p and len(dict(play(x,p))) >= 2:
                    assert np.array_equal(src[0], x*p)
                for i in range(2):
                    a = dict(play(src[i], 1))
                    assert {r*n+c for r,c in a} == set(loc[i,loc[i]>=0])
                    assert np.array_equal(loc<0,bits==0)
                    for j in range(len(a)):
                        after = a[divmod(loc[i,j], n)]
                        value, count = exact(after, -1, tasks)
                        assert count == tree[i,j,1]
                        assert np.allclose(value, A.scores(bits[i,j], tasks))
                        assert np.isclose(features[i,j,0],after.sum()/n)
                        assert len(dict(play(after,-1))) == features[i,j,8]
                        repeat += 1
                assert not A.risk(bits,A.covered(A.RING)).any()
    print('Literal prefixes, legal menus, full minimax for',repeat,'openings OK')


if __name__ == '__main__':
    check()
