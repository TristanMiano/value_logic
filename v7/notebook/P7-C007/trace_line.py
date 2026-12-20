"""Reconstruct full prefix from C004 sampling. Stop at the first witness."""
import numpy as np
from numba import njit
from later import sample,setup,solve
from disc import play_one,place,index,candidates


@njit(cache=True)
def path(n,seed,end,depth):
    np.random.seed(seed)
    line = np.empty(2*n*n,np.int64)
    moves = np.empty(n*n,np.int32)
    row = 0
    while True:
        t = 0
        b,dirs = setup(n)
        p = 1
        steps = n*n-4-np.random.randint(depth,depth+1)
        a = np.random.randint(4)
        c = np.random.randint(4)
        for _ in range(steps):
            i = play_one(b,p,dirs,moves,a if p==1 else c)
            if i<0:
                p = -p
                line[t] = -1
                t += 1
                i = play_one(b,p,dirs,moves,a if p==1 else c)
                if i<0:
                    break
            place(b,i,p,dirs)
            line[t] = index(i,n+2)
            t += 1
            p = -p
        else:
            m = candidates(b,p,dirs,moves)
            if m<2:
                continue
            for k in range(2):
                j = k+np.random.randint(m-k)
                moves[k],moves[j] = moves[j],moves[k]
            if row==end:
                return line[:t],p
            row += 1


def text(i,n):
    return '-' if i<0 else chr(ord('a')+i%n)+str(i//n+1)


def extract(n,seed,end,depth):
    x,a,y,*_ = sample(n,end+1,0,depth,depth,seed)
    line,p = path(n,seed,end,depth)
    b = x[end]
    v,_ = solve(x[-1:],y[-1:])
    print(n,' '.join(text(i,n) for i in line),p)
    print('  '+' '.join(text(i,n) for i in a[-1]))
    print('\n'.join(''.join('.XO'[r] for r in z) for z in b))
    print(v[0,:,[1,2,8,9,10,11],0].T)
    return line


if __name__=='__main__':
    extract(6,3671060779,651,5)
    extract(6,3376791135,269,6)
    extract(8,860069550,3608,5)
    extract(8,513157627,404,6)
