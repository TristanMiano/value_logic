"""Replay two complete legal prefixes and solve all continuations. Standard Python."""
from functools import lru_cache
from itertools import product

CASES = [
    (6, 'e4 c5 b4 a5 b3 e3 e2 f4 e5 d6 b6 b2 e6 f2 a1 e1 a3 f6 f3 b5 d5 a2 d1 c6 a6 f5 f1', 'd2', 'c2'),
    (8, 'd3 c5 e6 f3 f5 e3 g3 d2 c2 f2 c6 h4 c4 c3 g1 f6 h3 e2 b3 g6 h6 f7 e8 h7 c1 b5 '
        'd6 a2 g5 b2 a3 f8 b6 f4 f1 h2 a5 d8 g7 e1 g2 b1 h8 e7 a1 a4 h5 d7 g8 d1 g4 b4 a6 h1', 'c7', 'b7')
]


def verify(n,record,first,other):
    def place(b,p):
        for i,j in product(range(n),repeat=2):
            if b[i*n+j]:
                continue
            a = list(b)
            for x,y in product((-1,0,1),repeat=2):
                if not (x or y):
                    continue
                path = []
                r,c = i+x,j+y
                while 0<=r<n and 0<=c<n and b[n*r+c]==-p:
                    path.append(n*r+c)
                    r,c = r+x,c+y
                if 0<=r<n and 0<=c<n and b[n*r+c]==p:
                    for s in path:
                        a[s] = p
            if tuple(a)!=b:
                a[i*n+j] = p
                yield chr(97+j)+str(1+i),tuple(a)

    start = [0]*(n*n)
    lo = n//2-1
    for i,j in product((lo,lo+1),repeat=2):
        start[i*n+j] = 1 if i!=j else -1
    b = tuple(start)
    side = 1
    for move in record.split():
        legal = dict(place(b,side))
        if move=='-':
            assert not legal
        else:
            b = legal[move]
        side = -side
    # Active side becomes + from this point.
    b = tuple(v*side for v in b)
    print(n,'to play')
    for i in range(0,n*n,n):
        print(''.join('.XO'[v] for v in b[i:i+n]))

    @lru_cache(maxsize=None)
    def informed(board,p,passed,preference):
        branches = [informed(a,-p,False,preference) for _,a in place(board,p)]
        if not branches:
            if not passed:
                return informed(board,-p,True,preference)
            gap = sum(board)
            return preference*((gap>0)-(gap<0))
        return (max if p==1 else min)(branches)

    def delayed(board,p,passed,t):
        if t==0:
            return sum(informed(board,p,passed,f) for f in (-1,1))*.5
        branches = [delayed(a,-p,False,t-1) for _,a in place(board,p)]
        if not branches:
            if passed:
                return 0.
            return delayed(board,-p,True,t-1)
        return (max if p==1 else min)(branches)

    legal = dict(place(b,1))
    for move,answer in [(first,(0,0,0.,-.5)),(other,(-1,-1,0.,0.))]:
        a = legal[move]
        got = (informed(a,-1,False,1),informed(a,-1,False,-1),
               delayed(a,-1,False,1),delayed(a,-1,False,2))
        print(move,got)
        assert got==answer


if __name__=='__main__':
    for case in CASES:
        verify(*case)
