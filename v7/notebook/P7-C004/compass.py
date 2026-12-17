"""Can a player pursuing a changing balance make use of a single signal?"""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from arena import setup, play_one, select, place, candidates, orbits, motifs
from league import TEACHERS, GOALS
from graded import D, N

TAGS = ('victory', 'space', 'process', 'flips', 'immediate', 'direct')
PLANS = ('down', 'up', 'balance', 'oppose', 'clock', 'offset')
# In the up policy, calibrate the signal to take the bigger immediate gain.
# In the down policy, prefer the smaller immediate gain.


@njit(cache=True)
def choose_closest(board, dirs, moves, lead):
    count = candidates(board, 1, dirs, moves)
    best = -1
    loss, ties = 1.e9, 0
    for j in range(count):
        z = board.copy()
        k = place(z, moves[j], 1, dirs)
        cost = abs(lead+1+2*k-2.5)
        if cost < loss:
            loss, best, ties = cost, moves[j], 1
        elif cost == loss:
            ties += 1
            if np.random.randint(ties) == 0:
                best = moves[j]
    return best


@njit(cache=True)
def simulate(n, seed, weights, plan, op, seat, cells, regions, canon, count):
    board, dirs = setup(n)
    if seat < 0:
        for j in range(len(board)):
            if board[j] != 2:
                board[j] = -board[j]
    lead = moves_played = old_lead = last = 0
    skipped = switches = close = assignments = up = 0
    action, changes = -1, 0
    player = seat
    moves = np.empty(n*n, np.int32)
    while skipped < 2:
        np.random.seed((seed+12343*(player+1)+82091*moves_played+97*skipped) % 4294967291)
        if player < 0:
            j = play_one(board,player,dirs,moves,op)
        elif plan < 0:
            if plan == -2:
                j = choose_closest(board, dirs, moves, lead)
            else:
                j = play_one(board,player,dirs,moves,0)
        else:
            if plan == 0:
                mode = 0
            elif plan == 1:
                mode = 1
            elif plan == 2:
                mode = int(lead < -3)
            elif plan == 3:
                mode = int(lead >= -3)
            elif plan == 4:
                mode = (moves_played//2)%2
            else:
                assert plan == 5
                mode = int(lead < -1)
            j = select(board,1,dirs,moves,weights[mode],cells,regions,canon,count)
            if j >= 0:
                changes += action != -1 and mode != action
                action = mode
                assignments += 1
                up += mode
        if j < 0:
            skipped += 1
        else:
            moves_played += 1
            skipped = 0
            f = place(board,j,player,dirs)
            lead += player*(1+2*f)
            if lead:
                switches += last*lead < 0
                last = lead
            close += abs(lead)<=3
        player = -player
    return switches, close, lead, moves_played, assignments, up, changes


@njit(cache=True)
def compete(n, seeds, bank, plans, op, cells, regions, canon, count):
    out = np.empty((len(bank),len(seeds),7),np.int32)
    for i in range(len(bank)):
        for j, seed in enumerate(seeds):
            out[i,j] = simulate(n,seed,bank[i],plans[i],op,1-2*(j%2),cells,regions,canon,count)
    return out


def bank(work, n, k):
    from motifs import local
    from curriculum import difference
    path = work/'paired'/str(n)/str(k)
    group = np.load(path/('league2.npz' if k>=42 else 'league1.npz'))
    slopes = group['policies'][:4*D].reshape(2,2,D,-1)[:,0]
    y = np.load(path/'sample.npz')['y'][:256]
    pattern = difference(local(y))
    delta = (y[:,0]-y[:,1]).sum((-2,-1))
    panel = []
    for row in slopes:
        for t in TAGS:
            j = N+9 if t == 'direct' else TEACHERS.index(t)
            h = row[j]
            anchor = np.sign(delta@(pattern@h))
            assert anchor
            panel.append(np.stack([-anchor*h,anchor*h]))
    plans = np.arange(len(PLANS))
    hands = np.repeat(panel,len(plans),axis=0)
    return (np.concatenate([hands,hands[:2]]),
            np.concatenate([np.tile(plans,len(panel)),[-1,-2]]))


def test(work,n,k,games,series):
    hands,plans = bank(work,n,k)
    rng = np.random.default_rng([54692,n,k,series])
    out = []
    for op in range(2):
        seeds = rng.integers(1,2**31,games)
        block = compete(n,seeds,hands,plans,op,*orbits(n),*motifs())
        out.append(block)
    np.savez(work/'paired'/str(n)/str(k)/f'compass{series}.npz', out=out)


if __name__ == '__main__':
    work, series, games, *args = sys.argv[1:]
    for case in map(int,args):
        test(Path(work),case//1000,case%1000,int(games),int(series))
