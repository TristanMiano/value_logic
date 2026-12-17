"""Exact evaluation of any deterministic symmetry-respecting policy against all replies."""
from numba import njit
import numpy as np
from royal import DRAW, TOTAL


@njit(cache=True)
def solve(policies, white, black, mate, depth, probe, horizons):
    """Count white-parent orbits won within each budget, and greedy move quality."""
    n = len(white)
    scores = np.zeros((len(policies),len(horizons)+7),np.float64)
    move = np.empty(n,np.int32)
    # Mark capture of a major piece as an extra white parent outside the attractor.
    for j, policy in enumerate(policies):
        for i in range(n):
            best, key = -1.e60,-1
            opt = DRAW
            for z in white[i]:
                if z < 0:
                    break
                opt = min(opt,depth[z])
                if policy[z] > best:
                    best = policy[z]
                    key = z
            move[i] = key
            scores[j,0] += depth[key]<DRAW
            scores[j,1] += depth[key]==opt
            scores[j,2] += depth[key]==0
            if opt==0:
                scores[j,3] += 1
            scores[j,4] += min(42,depth[key])-opt
        # Held-out choices. Subset of actions on sampled parents.
        for z in probe:
            k = z[0] if policy[z[0]]>=policy[z[1]] else z[1]
            scores[j,5] += depth[k]<DRAW
            scores[j,6] += depth[k]==min(depth[z[0]], depth[z[1]])
        time = np.full(n+1,-1,np.int32)
        for i,z in enumerate(move):
            if mate[z]:
                time[i] = 1
        remaining = np.arange(n)
        count = n
        for d in range(3,horizons[-1]+1,2):
            updated = 0
            length = 0
            for k in range(count):
                i = remaining[k]
                if time[i] > 0:
                    continue
                z = move[i]
                win = black[z,0]>=0
                for r in black[z]:
                    if r < 0:
                        break
                    if time[r]<0 or time[r]>=d:
                        win = False
                        break
                if win:
                    updated += 1
                    time[i] = d
                else:
                    remaining[length] = i
                    length += 1
            count = length
            if updated == 0:
                break
        for k,h in enumerate(horizons):
            scores[j,7+k] += ((time>0)&(time<=h)).sum()
    scores[:,:5] /= n
    scores[:,5:7] /= len(probe)
    scores[:,7:] /= n
    return scores


HORIZONS = (9,19,31,79)
FIELDS = ('safe','fast','mate','possible','delay','held_safe','held_fast',
          *('mate'+str(h) for h in HORIZONS))


class Compressed:
    def __init__(self, board):
        # White and black orbits sorted by canonical code. The deterministic
        # white policy breaks score ties by smallest child orbit.
        black = board.canon
        white = np.unique(board.key[board.prefix])
        def reduce(parent, children, target):
            raw = board.game[children][parent]
            out = np.full_like(raw,-1)
            ok = (raw>=0)&(raw<TOTAL)
            y = board.key[raw[ok]]
            j = np.searchsorted(target,y)
            assert np.array_equal(target[j],y)
            out[ok] = j
            out[raw==TOTAL] = len(target)
            # Sort row then send all placeholders to the end.
            out = np.sort(np.where(out<0,TOTAL,out),axis=1)
            out[out==TOTAL] = -1
            return out
        self.white = reduce(white,'white',black)
        self.black = reduce(black,'black',white)
        self.depth = board.game['v'][black]
        self.mate = self.depth == 0
        self.parent = board.game['w'][white]
        self.index = np.full(TOTAL,-1)
        self.index[board.all] = np.searchsorted(black,board.key[board.all])
        self.orbits = len(black)

    def play(self, value, pairs):
        assert value.shape[1] == self.orbits
        assert np.isfinite(value).all()
        probe = self.index[pairs]
        assert np.min(probe)>=0
        return solve(np.ascontiguousarray(value),self.white,self.black,self.mate,
                     self.depth,probe,np.array(HORIZONS))


def check(work):
    from endgame import Board,KINDS
    for game in KINDS:
        board = Board(work,game)
        policy = Compressed(board)
        v = policy.play(-policy.depth[None].astype(np.float32),board.split(1)[-1])[0]
        print(game,len(policy.parent),v)
        assert v[0]==v[1]==1 and v[4]==0 and v[2]==v[3] and v[6]==1
        for d,r in zip(HORIZONS,v[7:]):
            assert np.isclose((policy.parent<=d).mean(),r)


if __name__=='__main__':
    import sys
    check(sys.argv[1])
