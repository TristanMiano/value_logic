"""P7-C010. Shared physical positions, identical signals and downstream checks."""
import sys
from pathlib import Path
from numba import njit
import numpy as np
from stone import table
from generate import src,seed
from credit import MENU


def sym(packed,n):
    # Board or its rotation, transposition exchanges teams.
    c=np.unpackbits(packed,axis=1)[:,:2*n*n].reshape(len(packed),2,n,n)
    red=c[:,1].astype(int)
    blue=1-red-c[:,0]
    assert blue.min()>=0 and (red.sum((1,2))==blue.sum((1,2))).all()
    b=np.stack([c[:,0],blue],1).transpose(0,1,3,2)
    def identity(z):
        return np.packbits(z.reshape(len(z),-1),axis=1)
    def lower(x,y):
        a=np.arange(len(x))
        i=(x!=y).argmax(1)
        return np.where((x[a,i]<y[a,i])[:,None],x,y)
    return lower(lower(packed,identity(c[:,:,::-1,::-1])),
                 lower(identity(b),identity(b[:,:,::-1,::-1])))


def rows(a):
    return np.ascontiguousarray(a).view(f'V{a.dtype.itemsize*a.shape[1]}').reshape(-1)


@njit(cache=True)
def digest(a):
    x=np.uint64(a)
    x=(x^(x>>np.uint64(33)))*np.uint64(0xff51afd7ed558ccd)
    x=(x^(x>>np.uint64(33)))*np.uint64(0xc4ceb9fe1a85ec53)
    return x^(x>>np.uint64(33))


@njit(cache=True)
def invariant(graph):
    # Same graph up to site names implies the same invariant.
    # Deliberately identify swaps of paired ends and of the two teams.
    # Thus novelty by this test is a lower bound. No inverse inference.
    n=len(graph)
    k=graph.shape[-1]-2
    tag=np.empty((n,k),np.uint64)
    v=np.empty(k+2,np.uint64)
    pair=np.empty(2,np.uint64)
    for h in range(n):
        for flip in range(2):
            v[:k]=np.uint64(1)
            v[k:]=np.uint64(13)
            for z in range(4):
                for i in range(k):
                    state=digest(v[i]+np.uint64(1))
                    for g in range(2):
                        tot=np.uint64(0)
                        mask=graph[h,flip^g,i]
                        for j in range(k+2):
                            if mask&(1<<j):
                                tot+=v[j]
                        state+=digest(tot+np.uint64(g+11))*np.uint64(g+23)
                    tag[h,i]=digest(state)
                v[:k]=tag[h]
            acc=np.uint64(0)
            for i in range(k):
                acc+=digest(v[i])
            pair[flip]=acc
        tag[h,0]=min(pair)
    return tag[:,0]


def invcheck():
    from economy import boards
    g=boards(759,13,9,199)['graph']
    orig=invariant(g)
    assert len(set(orig))>140
    p=np.array([3,8,7,1,5,6,2,4,0,10,9])
    a=(((g[:,::-1,p,None]>>p)&1)<<np.arange(len(p))).sum(-1)
    np.testing.assert_array_equal(invariant(a.astype('i')),orig)


def signature(y):
    inf=y[:,:,MENU.index('influence')]
    prob=y[:,:,MENU.index('coin')]-inf
    assert np.all(prob==prob[:,:1])
    z=np.column_stack([np.abs(prob[:,0]),np.sort(inf,1)])
    return rows(np.rint(z*4096).astype(np.int16))


def cohort(root,keys,include=False):
    laws=['pupil','test','bigger','scattered']+(['new'] if include else [])
    side={0:13,1:13,'pupil':13,'test':13,'bigger':19,'scattered':19,'new':25}
    allkeys=keys
    seeds=[seed(k,j) for k in allkeys for j in (10,11,20,21,30,31,32,33,34)]
    assert len(seeds)==len(set(seeds))
    scored=[]
    archive={n:[] for n in set(side.values())}
    def add(z,n,tag='boards'):
        archive[n].append(rows(sym(z[tag],n)))
    for key in keys:
        goods={}
        for tag in [0,1]+laws:
            with np.load(src(root,key,tag)) as z:
                add(z,side[tag])
                if tag in (0,1):
                    add(z,side[tag],'history')
                y=z['targets']
                goods[tag]=dict(graph=invariant(z['graph']),game=signature(y),
                          active=(y[:,:,MENU.index('influence')]>0).sum(1))
        store={}
        for tag in laws[1:]:
            a=goods[tag]['active']
            n=len(a)
            k={'test':9,'bigger':11,'scattered':9,'new':13}[tag]
            info=dict(block=key,domain=tag,n=n,mean=a.mean(),one=(a==1).mean(),
                      all=(a==k).mean(),many=(a>=7).mean())
            store[tag+'_active']=a.astype('i')
            for kind in ('graph','game'):
                target=goods[tag][kind]
                # Require novelty against BOTH practice schools and pupil data.
                old=np.concatenate([goods[x][kind] for x in (0,1,'pupil')])
                distinct=~np.isin(target,old) if k==9 else np.ones(n,dtype=bool)
                info[kind]=distinct.mean()
                store[tag+'_'+kind]=distinct
            scored.append(info)
        save=Path(root)/'cuts'
        save.mkdir(exist_ok=True,parents=True)
        np.savez(save/f'{key}.npz',**store)
    counts=[]
    for n,pack in archive.items():
        if pack:
            a=np.concatenate(pack)
            u=len(np.unique(a))
            counts.append(dict(side=n,total=len(a),unique=u))
            print(n,len(a),u,flush=True)
            assert u==len(a)
    table(root,'positions',counts)
    table(root,'novel',scored)


def matrix_test():
    from metrics import sim,torch,ten
    def center(z):
        g=z@z.T
        np.fill_diagonal(g,0)
        n=len(g)
        s=g.sum(0)
        g-=(s[None,:]+s[:,None]-s.sum()/(n-1))/(n-2)
        np.fill_diagonal(g,0)
        return g/np.linalg.norm(g)
    rng=np.random.default_rng(12890)
    for n in (7,59,163):
        a=(rng.normal(size=(n,18))+3).astype('f').astype(float)
        b=(rng.normal(size=(n,11))+a[:,:11]).astype('f').astype(float)
        np.testing.assert_allclose(float(sim(ten(a),ten(b))),(center(a)*center(b)).sum(),atol=1e-12)


if __name__=='__main__':
    invcheck()
    matrix_test()
    cohort(Path(sys.argv[1]),range(100,164),'new' in sys.argv)
