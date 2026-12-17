"""Unseen six-way choices. Never choose a move using a grading rollout."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from disc import setup,place,play_one,candidates,finish,emit,index
from games import keys
from prizes import basis,BASIS
from curriculum import local,train,difference

LABELS = ('victory','margin','corner','flips','churn','swing','own_options','security',
          'reach','contact','refusal','immediate')
COLS = [BASIS.index(c) for c in LABELS]
PANEL = 960
MENU = 6
ROLLS = 24


@njit(cache=True)
def deal(n,count,seed,m=MENU):
    np.random.seed(seed)
    w = n+2
    buf = np.empty(n*n,np.int32)
    x = np.empty((count,n,n),np.int8)
    a = np.empty((count,m),np.int16)
    y = np.empty((count,m,n,n),np.int8)
    row = 0
    while row<count:
        b,dirs = setup(n)
        p = 1
        age = n*n-4-np.random.randint(6,int(.64*n*n)+1)
        style = (np.random.randint(4),np.random.randint(4))
        for _ in range(age):
            i = play_one(b,p,dirs,buf,style[int(p==-1)])
            if i<0:
                p *= -1
                i = play_one(b,p,dirs,buf,style[int(p==-1)])
                if i<0:
                    break
            place(b,i,p,dirs)
            p *= -1
        else:
            h = candidates(b,p,dirs,buf)
            if h<m:
                continue
            emit(b,x[row],w,p)
            for j in range(m):
                k = np.random.randint(j,h)
                buf[j],buf[k] = buf[k],buf[j]
                a[row,j] = index(buf[j],w)
                v = b.copy()
                place(v,buf[j],p,dirs)
                emit(v,y[row,j],w,p)
            row += 1
    return x,a,y


@njit(cache=True)
def grade(x,y,seed,repeats=ROLLS):
    np.random.seed(seed)
    size,m,n,_ = y.shape
    w = n+2
    buf = np.empty(n*n,np.int32)
    scratch = np.empty(w*w,np.int16)
    z = np.empty((size,m,repeats,n,n),np.int8)
    t = np.zeros((size,m,repeats,8),np.int32)
    for row in range(size):
        for j in range(m):
            b,dirs = setup(n)
            f = 0
            old = np.zeros(w*w,np.int16)
            for u in range(n):
                for v in range(n):
                    i = w*(u+1)+v+1
                    b[i] = y[row,j,u,v]
                    old[i] = int(b[i]==1 and x[row,u,v]==-1)
                    f += old[i]
            assert f>0
            for r in range(repeats):
                s = b.copy()
                scratch[:] = old
                stat = t[row,j,r]
                stat[1] = stat[2] = stat[4] = f
                stat[3] = stat[5] = 1
                finish(s,-1,dirs,buf,0,0,scratch,stat)
                emit(s,z[row,j,r],w,1)
    return z,t


def prepare(work,n,k,panel=PANEL,rolls=ROLLS):
    src = Path(work)/'paired'/str(n)/str(k)
    seeda,seedb = np.random.SeedSequence([221049,n,k]).generate_state(2)
    seen = set()
    teachers = []
    for mark,key in zip(('paired','twin'),'ab'):
        with np.load(Path(work)/mark/str(n)/str(k)/(key+'.npz')) as p:
            for a in ('x','y'):
                seen.update(keys(p[a]).tolist())
        with np.load(src/'sample.npz') as p:
            weight,scale = train(p['y'+key],p['b'+key])
            teachers.append(weight*scale)
    x,a,y = deal(n,panel+128,int(seeda))
    rows = []
    for i,group in enumerate(np.column_stack([keys(x),keys(y).reshape(len(x),MENU)]).tolist()):
        if seen.isdisjoint(group):
            rows.append(i)
            seen.update(group)
            if len(rows)==panel:
                break
    assert len(rows)==panel
    x,a,y = x[rows],a[rows],y[rows]
    z,t = grade(x,y,int(seedb),rolls)
    # Group into pairs only for the vectorized pay calculator.
    def pair(t):
        return t.reshape(-1,2,*t.shape[2:])
    q = basis(np.repeat(x,MENU//2,axis=0),pair(y),pair(z),pair(t)).reshape(panel,MENU,-1)
    code = local(y).astype(float)
    code -= code.mean(1,keepdims=True)
    bids = np.stack([code@w for w in teachers])
    assert (np.diff(np.sort(a,axis=1),axis=1)>0).all()
    assert (y.sum((-2,-1))-x.sum((-2,-1))[:,None]==1+2*((y==1)&(x[:,None]==-1)).sum((-2,-1))).all()
    np.testing.assert_allclose(q[:,:,0],np.sign(z.sum((-2,-1))).mean(2),atol=1.e-6)
    assert (q[:,:,22]==y.sum((-2,-1))).all()
    np.savez(src/'menus.npz',pay=q,bids=bids,dropped=rows[-1]+1-panel,a=a,
             source=keys(x))


if __name__=='__main__':
    work,*jobs = sys.argv[1:]
    for job in jobs:
        n,k = divmod(int(job),1000)
        prepare(work,n,k)
