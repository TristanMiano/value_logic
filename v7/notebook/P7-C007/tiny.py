"""Exhaust all reachable 4x4 states, without symmetries or solver reuse."""
from functools import lru_cache
from itertools import combinations,product
from pathlib import Path
import sys
from support import table


DIRS = [p for p in product((-1,0,1),repeat=2) if p!=(0,0)]


def expand(board,turn,n=4):
    for here,tile in enumerate(board):
        if tile!='.':
            continue
        role = 'X' if turn>0 else 'O'
        other = 'O' if turn>0 else 'X'
        flips = set()
        for a,b in DIRS:
            i,j = divmod(here,n)
            i += a
            j += b
            path = []
            while 0<=i<n and 0<=j<n:
                seen = board[n*i+j]
                if seen==other:
                    path.append(n*i+j)
                else:
                    if seen==role:
                        flips.update(path)
                    break
                i += a
                j += b
        if flips:
            flips.add(here)
            yield here,''.join(role if i in flips else x for i,x in enumerate(board))


def all_games(criterion):
    rows = {i:dict(score=criterion,empty=i,positions=0,choices=0,both=0,first=0,
                   second=0,anytime=0,exact1=0,exact2=0) for i in range(2,13)}
    example = {}

    @lru_cache(maxsize=None)
    def play(b,p,passed):
        after = list(expand(b,p))
        if not after:
            if passed:
                raw = b.count('X')-b.count('O')
                if criterion=='win':
                    raw = (raw>0)-(raw<0)
                return raw,-raw,(0,)*25
            a,m,v = play(b,-p,True)
            return a,m,(a+m,)+v[:-1]
        values = [play(t,-p,False) for _,t in after]
        if len(after)>1:
            record = rows[b.count('.')]
            record['positions'] += 1
            for i,j in combinations(range(len(after)),2):
                record['choices'] += 1
                q,r = values[i],values[j]
                x,y = q[0]-r[0],q[1]-r[1]
                d = [u-v for u,v in zip(q[2],r[2])]
                if x*y>0:
                    record['both'] += 1
                    record['first'] += (x*d[1]<0)
                    record['second'] += (x*d[2]<0)
                    effect = any(x*j<0 for j in d)
                    record['anytime'] += effect
                    if effect:
                        t = next(a for a,f in enumerate(d) if x*f<0)
                        if 'time' not in example or t<example['time']:
                            example.update(board=b,turn=p,moves=(after[i][0],after[j][0]),
                                           time=t,difference=(x,y,d[t]*.5))
                if x==y==0:
                    record['exact1'] += d[1]!=0
                    record['exact2'] += d[2]!=0
        best = max if p>0 else min
        aa = best(z[0] for z in values)
        mm = best(z[1] for z in values)
        ww = (aa+mm,)+tuple(best(u) for u in zip(*(z[2][:-1] for z in values)))
        return aa,mm,ww

    score = play('.....OX..XO.....',1,False)
    print(criterion,play.cache_info(),score[:2],flush=True)
    counts = {k:sum(r[k] for r in rows.values()) for k in list(rows[2])[2:]}
    print(counts,example,flush=True)
    play.cache_clear()
    return list(rows.values())


if __name__=='__main__':
    output = all_games('win')+all_games('lead')
    table(Path(sys.argv[1]),'tiny',output)
