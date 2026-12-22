"""Development and production harness. Save a final population per independent history."""
import sys,time
import numba
from families import *

BASE={
 'even':dict(select=False,control=LOCK),
 'vote':dict(select=False),
 'fixed':dict(control=LOCK),
 'joint':dict(),
 'heir':dict(edited=True),
 'peer':dict(peer=True),
 'cash':dict(control=MONEY),
 'smart':dict(control=LOCK,mode=1),
 'combined':dict(mode=1),
 'direct':dict(control=LOCK,mode=2),
 'blind':dict(control=LOCK,mode=6),
 'random':dict(control=RANDOM)
}


@njit(cache=True,parallel=True)
def panel(keys,n=64,steps=200,select=True,edited=False,control=ACCEPT,mode=0,runs=2,
          fee=.34,amp=1.,peer=False,pair=1.1,need=18.,noise=.146,cross=0.):
    m=len(keys)
    paths=np.empty((m,steps,len(NAMES)))
    cov=np.empty((m,n,2,SIZE))
    founders0=np.empty((m,n),dtype=np.int64)
    tag=founders0.copy()
    crop=np.empty((m,2))
    for i in prange(m):
        key=keys[i]
        pop,kind=founders(8800000+key,n)
        a,b,c,d,e=series(4500000+key*1200,pop,kind,steps,select,edited,control,mode,runs,
                         fee,amp,peer,pair,need,noise,cross)
        paths[i]=a
        cov[i]=b
        tag[i]=c
        crop[i]=d
        founders0[i]=e
    return paths,cov,tag,crop,founders0


def handle(seed,n,output,arms=BASE,size=64,steps=200,**extra):
    numba.set_num_threads(min(10,numba.config.NUMBA_NUM_THREADS))
    dest=Path(output)
    dest.mkdir(exist_ok=True,parents=True)
    st=time.monotonic()
    keys=np.arange(seed,seed+n,dtype=np.int64)
    assert 0<=min(keys) and max(keys)<14500 and steps<=1200
    for name,kw in arms.items():
        opts=dict(select=True,edited=False,control=ACCEPT,mode=0,runs=2,
                  fee=.34,amp=1.,peer=False,pair=1.1,need=18.,noise=.146,cross=0.)
        opts.update(extra)
        opts.update(kw)
        paths,cov,tag,crop,line=panel(keys,size,steps,*opts.values())
        assert np.all(np.isfinite(paths))
        np.savez(dest/(name+'.npz'),keys=keys,paths=paths,cov=cov,tag=tag,crop=crop,line=line)
        frame=paths[:,-min(40,steps):].mean(axis=1)
        print(name,round(time.monotonic()-st,1),*(round(v,3) for v in
           frame[:,[NAMES.index(k) for k in ['alive','food','paid','change_m','change_v','repair','high','low']]].mean(axis=0)),
           'both',int(sum(frame[:,NAMES.index('repair')]>5.0)),flush=True)


CHALLENGE={
 'echo':dict(select=False,edited=True),
 'any':dict(edited=True,control=RANDOM),
 'other':dict(edited=True,control=OTHER),
 'before':dict(edited=True,control=TAPE),
 'twins':dict(edited=True,control=TWINS),
 'reflect':dict(edited=True,control=MIRROR),
 'mixed':dict(edited=True,cross=.35),
 'flex':dict(edited=True,peer=True),
 'renew':dict(edited=True,control=KEEP),
 'paid':dict(edited=True,mode=1),
 'correct':dict(edited=True,control=MONEY)
}


def read(dest,arm):
    with np.load(Path(dest)/(arm+'.npz')) as d:
        return tuple(d[k].copy() for k in d.files)


if __name__=='__main__':
    handle(0,20,sys.argv[1])
