"""Exact timing game on disc-reversal boards, using C004 moves and prefixes.

The first future turn is the rival's. A forced pass consumes a turn. Scores
come in opposing pairs. Both parties receive the new information together.
"""
import sys
from pathlib import Path
import numpy as np
from numba import njit

OLDER = Path(__file__).resolve().parent.parent/'P7-C004'
if str(OLDER) not in sys.path:
    sys.path.append(str(OLDER))
from disc import setup,legal,place,sample
from motifs import local
from prizes import forecast

ENDS = ('win','lead','border','corner','closeness','vote','territory','flips',
        'narrow','rebate','target','outsider','dispersion','pairs','centre','danger')
REPORTS = ('random','up','down','half_up','half_down','spread','skew','turns')
N = len(ENDS)
TIMES = 16
SIZE = 8+TIMES
assert N==16


@njit(cache=True)
def leaves(b,n,turns,flips,score,col,quad):
    w = n+2
    margin = border = corner = changes = geographic = bonds = vote = centre = risk = 0
    col[:] = 0
    quad[:] = 0
    for i in range(n):
        row = 0
        u = min(i,n-1-i)
        for j in range(n):
            h = (i+1)*w+j+1
            a = b[h]
            v = min(j,n-1-j)
            margin += a
            row += a
            col[j] += a
            quad[(i//(n//2))*2+j//(n//2)] += a
            if u*v==0:
                border += a
            if u+v==0:
                corner += a
            if min(u,v)>=(n+1)//3:
                centre += a
            if max(u,v)==1:
                risk += a
            if i+1<n:
                changes += a*b[h+w]<0
                bonds += a*(a*b[h+w]==1)
            if j+1<n:
                changes += a*b[h+1]<0
                bonds += a*(a*b[h+1]==1)
        vote += np.sign(row)
    for i in range(n):
        vote += np.sign(col[i])
    score[0,0] = np.sign(margin)
    score[0,1] = margin
    score[0,2] = border
    score[0,3] = corner
    score[0,4] = -abs(margin)
    score[0,5] = vote
    score[0,6] = quad.min()
    score[0,7] = flips
    score[0,8] = 0<margin<=n
    score[0,9] = margin-n*corner
    score[0,10] = -abs(margin-n)
    score[0,11] = margin>0 and border<0
    score[0,12] = changes
    score[0,13] = bonds
    score[0,14] = centre
    score[0,15] = risk
    for k in range(N):
        a = score[0,k]
        score[1,k] = score[3,k] = a
        score[2,k] = score[4,k] = -a
        for j in range(5,8):
            score[j,k] = 0.
        for j in range(8,8+turns):
            score[j,k] = 0.


@njit(cache=True)
def tree(x,y,matrix,move,counts,capture,passes,slots,tmp,best,tally,low,col,quad,clock):
    """Dynamic programming with one live board per ply. Record enumeration cost."""
    n = len(x)
    w = n+2
    _,dirs = setup(n)
    start = matrix[0]
    left = flipped = 0
    for i in range(n):
        for j in range(n):
            k = w*(1+i)+1+j
            start[k] = y[i,j]
            if y[i,j]==0:
                slots[left] = k
                left += 1
            flipped += (y[i,j]==1 and x[i,j]==-1)
    assert 2*left+2<=TIMES and flipped>0
    d = 0
    depth = 2*left+2
    clock[0] = depth
    counts[0] = move[0] = passes[0] = 0
    capture[0] = flipped
    nodes = 1
    finals = 0
    while True:
        board = matrix[d]
        # p is the owner of the next choice. Opponent goes first.
        p = 1 if d%2 else -1
        m = counts[d]
        # Number of root-relevant lags remaining. Fill all at terminal.
        lag = depth-d
        if passes[d]<2:
            pick = -1
            for i in range(move[d],left):
                if legal(board,slots[i],p,dirs):
                    move[d] = i+1
                    pick = slots[i]
                    break
            if m==0 or pick>=0:
                e = d+1
                matrix[e,:] = board
                capture[e] = capture[d]
                clock[e] = lag-1
                counts[e] = move[e] = 0
                passes[e] = 0
                if pick<0:
                    move[d] = left
                    passes[e] = passes[d]+1
                else:
                    capture[e] += place(matrix[e],pick,p,dirs)
                d = e
                nodes += 1
                continue
            # Every child has contributed. Small indices summarize informed play.
            inv = 1./m
            for k in range(N):
                mean = tally[d,0,k]*inv
                tmp[0,k] = mean
                tmp[1,k] = best[d,1,k]
                tmp[2,k] = best[d,2,k]
                tmp[3,k] = .5*(best[d,3,k]+tally[d,3,k]*inv)
                tmp[4,k] = .5*(best[d,4,k]+tally[d,4,k]*inv)
                tmp[5,k] = tally[d,5,k]*inv+.5*(best[d,0,k]-low[d,k])
                tmp[6,k] = tally[d,6,k]*inv+.5*(best[d,0,k]+low[d,k])-mean
                tmp[7,k] = tally[d,7,k]*inv+p*(m-1)
                # Lag zero = fair sign drawn and disclosed before anyone acts here.
                tmp[8,k] = .5*(tmp[1,k]+tmp[2,k])
            for i in range(1,lag):
                for k in range(N):
                    tmp[8+i,k] = best[d,7+i,k]
        else:
            leaves(board,n,lag,capture[d],tmp,col,quad)
            finals += 1
        if d==0:
            # All unfilled slots correspond to zero terminal expectation.
            for i in range(8+lag,SIZE):
                for k in range(N):
                    tmp[i,k] = 0.
            return nodes,finals
        d -= 1
        p = -p
        if counts[d]==0:
            for k in range(N):
                low[d,k] = tmp[0,k]
                for j in range(8):
                    tally[d,j,k] = tmp[j,k]
            for i in range(8+lag):
                for k in range(N):
                    best[d,i,k] = tmp[i,k]
        else:
            for k in range(N):
                if p*(tmp[0,k]-low[d,k])<0:
                    low[d,k] = tmp[0,k]
                for j in range(8):
                    tally[d,j,k] += tmp[j,k]
            for i in range(8+lag):
                for k in range(N):
                    v = tmp[i,k]
                    if p*(v-best[d,i,k])>0:
                        best[d,i,k] = v
        counts[d] += 1


@njit(cache=True)
def solve(x,y):
    n = x.shape[-1]
    matrix = np.full((TIMES+1,(n+2)**2),2,np.int8)
    move,counts,capture,passes,clock = np.empty((5,TIMES+1),np.int32)
    slots = np.empty(n*n,np.int32)
    tmp = np.empty((SIZE,N))
    best = np.empty((TIMES+1,SIZE,N))
    tally = np.empty((TIMES+1,8,N))
    low = np.empty((TIMES+1,N))
    col = np.empty(n,np.int32)
    quad = np.empty(4,np.int32)
    result = np.empty((len(x),2,SIZE,N),np.float32)
    visits = np.empty((len(x),2,2),np.int32)
    for i in range(len(x)):
        for j in range(2):
            a,b = tree(x[i],y[i,j],matrix,move,counts,capture,passes,slots,tmp,
                       best,tally,low,col,quad,clock)
            visits[i,j,0] = a
            visits[i,j,1] = b
            result[i,j] = tmp
    return result,visits


def games(n,key,count,lo=6,hi=6,prior=-1):
    x,a,y,_,_,m = sample(n,count,0,lo,hi,key,prior=prior)
    returns,size = solve(x,y)
    h = returns[:,:,8:]
    assert np.max(h[:,:,::2]-h[:,:,1::2])<=0
    assert np.max(h[:,:,2::2]-h[:,:,1:-1:2])<=0
    assert np.all(h[:,:,-1]==0)
    assert np.array_equal(returns[:,:,1:3,0],np.sign(returns[:,:,1:3,1]))
    assert np.all(returns[:,:,7]==returns[:,:,7,:1])
    aux = forecast(y.reshape(-1,n,n)).reshape(count,2,10).astype(np.float32)
    features = np.concatenate([local(y),aux],axis=2)
    return dict(x=x,a=a,y=y,source=m,v=returns,mass=size,f=features)
