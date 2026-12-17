"""Exact 8×8 king-and-major-piece endings. Black-to-move depth in plies."""
from pathlib import Path
import sys
from numba import njit
import numpy as np

TOTAL = 64**3
DRAW = 126
CAPTURE = TOTAL


@njit(cache=True)
def close(a, b):
    return max(abs(a%8-b%8), abs(a//8-b//8)) <= 1


@njit(cache=True)
def attack(a, r, b, queen):
    ax, ay, x, y, u, v = a%8, a//8, r%8, r//8, b%8, b//8
    if x != u and y != v and (not queen or abs(x-u) != abs(y-v)):
        return False
    if (ax-x)*(v-y) == (ay-y)*(u-x):
        if min(x,u) <= ax <= max(x,u) and min(y,v) <= ay <= max(y,v):
            return False
    return True


@njit(cache=True)
def code(a, r, b):
    return 4096*a+64*r+b


@njit(cache=True)
def decode(s):
    return s//4096, s//64%64, s%64


@njit(cache=True)
def graph(queen):
    white = np.full((TOTAL, 35), -1, np.int32)
    black = np.full((TOTAL, 8), -1, np.int32)
    legal = np.zeros(TOTAL, np.bool_)
    free = np.zeros(TOTAL, np.bool_)
    check = np.zeros(TOTAL, np.bool_)
    dirs = ((1,0),(0,1),(-1,0),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1))
    for s in range(TOTAL):
        a,r,b = decode(s)
        if a == r or r == b or close(a,b):
            continue
        legal[s] = True
        check[s] = attack(a,r,b,queen)
        size = 0
        for dx, dy in dirs:
            x, y = b%8+dx, b//8+dy
            i = 8*y+x
            if x<0 or x>7 or y<0 or y>7 or close(i,a):
                continue
            if i == r:
                black[s, size] = CAPTURE
                size += 1
            elif not attack(a,r,i,queen):
                black[s, size] = code(a,r,i)
                size += 1
        if check[s]:
            continue
        free[s] = True
        size = 0
        for dx, dy in dirs:
            x, y = a%8+dx, a//8+dy
            i = 8*y+x
            if 0<=x<8 and 0<=y<8 and i != r and not close(i,b):
                white[s, size] = code(i,r,b)
                size += 1
            if not queen and dx*dy:
                continue
            x, y = r%8+dx, r//8+dy
            while 0<=x<8 and 0<=y<8:
                j = 8*y+x
                if j == a or j == b:
                    break
                white[s, size] = code(a,j,b)
                size += 1
                x += dx
                y += dy
        assert size
    return white, black, free, legal, check


@njit(cache=True)
def retro(white, black, free, legal, check):
    """Alternating attractor layers. Unassigned legal states are drawn."""
    w = np.full(TOTAL+1, DRAW, np.int32)
    v = np.full(TOTAL, DRAW, np.int32)
    for i in range(TOTAL):
        if black[i,0]<0 and check[i]:
            v[i] = 0
    r = 0
    while True:
        assigned = 0
        for i in range(TOTAL):
            if not free[i] or w[i] != DRAW:
                continue
            for z in white[i]:
                if z < 0:
                    break
                if v[z] == r:
                    w[i] = r+1
                    assigned += 1
                    break
        if not assigned:
            break
        assigned = 0
        for i in range(TOTAL):
            if not legal[i] or v[i] != DRAW or black[i,0] < 0:
                continue
            waiting = False
            for z in black[i]:
                if z < 0:
                    break
                if w[z] == DRAW:
                    waiting = True
                    break
            if not waiting:
                v[i] = r+2
                assigned += 1
        r += 2
        assert r < DRAW
        if not assigned:
            break
    return w,v


def build(work, queen):
    white,black,free,legal,check = graph(queen)
    w,v = retro(white,black,free,legal,check)
    print('queen',queen,'valid',free.sum(),legal.sum(),'max',w[w<DRAW].max(),v[v<DRAW].max(),
          'draws',(w[:-1][free]==DRAW).sum(),(v[legal]==DRAW).sum(),'mates',(v==0).sum())
    # Check each Bellman equation including residual draws and captures.
    assert np.all(legal[white[white>=0]])
    assert np.all(np.r_[free,True][black[black>=0]])
    z = np.min(np.where(white>=0,v[white],DRAW),axis=1)
    assert np.array_equal(w[:-1][free], np.minimum(z[free]+1,DRAW))
    i = legal & (black[:,0]>=0)
    z = np.max(np.where(black>=0,w[black],-1),axis=1)
    assert np.array_equal(v[i], np.minimum(z[i]+1,DRAW))
    assert np.array_equal(v==0, check & (black[:,0]<0))
    np.savez(Path(work)/('queen.npz' if queen else 'rook.npz'),
             white=white, black=black, free=free, legal=legal, check=check, w=w, v=v)


if __name__ == '__main__':
    for queen in (False,True):
        build(sys.argv[1],queen)
