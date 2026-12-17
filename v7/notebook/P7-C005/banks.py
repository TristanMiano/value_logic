"""Matched but independent exact teacher and student histories."""
from pathlib import Path
import sys
import numpy as np
from endings import samples, BILLS
from motifs import local

TRAIN=16384
N=256
MAP=512
START=3*N+MAP
MAIN=2048
TRANSFER=768
TOTAL=START+MAIN+TRANSFER
RIVAL=START+MAIN
USERS=(0,1,4,5,10,14,16,21,27,28,29,30,31)
FRESH=tuple(j for j,a in enumerate(USERS) if a>=27)
JOBS=tuple(BILLS[i]+suffix for i in USERS for suffix in ('_up','_down'))
NEW=np.repeat(np.array(USERS)>=27,2)
assert TOTAL==4096


def costs(v):
    return v[:,:,3:5,USERS].transpose(0,1,3,2).reshape(len(v),2,-1)


def digest(x):
    # position in acting player's colors, invariant to square symmetries
    best=None
    for _ in range(4):
        for z in (x,x.swapaxes(1,2)):
            flat=z.reshape(len(z),-1)
            s=np.packbits(np.concatenate([flat==1,flat==-1],1),axis=1)
            raw=s.view('S'+str(s.shape[1])).ravel()
            if best is None:
                best=raw.copy()
            else:
                m=raw<best
                best[m]=raw[m]
        x=np.rot90(x,axes=(1,2))
    return best


def path(work,n,index):
    return work/'court'/str(n)/str(index)


def board_features(y):
    # C004 motifs plus its ten tactical statistics of the current board.
    from prizes import forecast
    n=y.shape[-1]
    return np.concatenate([local(y),forecast(y.reshape(-1,n,n)).reshape(*y.shape[:-2],10)],-1)


def make(work,n,index):
    folder=path(work,n,index)
    folder.mkdir(exist_ok=True,parents=True)
    seeds=np.random.SeedSequence([73100,n,index]).generate_state(7)
    for p,key in enumerate(('a','b','users')):
        dest=folder/(key+'.npz')
        if dest.exists():
            with np.load(dest) as f:
                assert f['y'].shape==((TRAIN if p<2 else TOTAL),2,n,n)
                assert int(f['seed'])==int(seeds[p])
            continue
        if p==2:
            early=samples(n,int(seeds[p]),RIVAL,7,7)
            late=samples(n,int(seeds[3]),TRANSFER,8,8,style=1)
            g={k:np.concatenate([early[k],late[k]]) for k in early}
        else:
            g=samples(n,int(seeds[p]),TRAIN,4,7)
        g['code']=digest(g['x'])
        g['features']=board_features(g['y'])
        g['seed']=np.array(seeds[p])
        name=dest.with_suffix('.partial')
        with open(name,'wb') as f:
            np.savez(f,**g)
        name.replace(dest)


def inspect(work,n,index):
    folder=path(work,n,index)
    a,b,t=[np.load(folder/f'{k}.npz') for k in ('a','b','users')]
    a0,b0,t0=[pack['code'] for pack in (a,b,t)]
    seen=np.concatenate([a0,b0,t0[:START]])
    return dict(n=n,index=index,positions=len(a0)+len(b0)+len(t0),
                shared=np.isin(b0,a0).sum(),leak=np.isin(t0[START:],seen).sum(),
                repeated=len(t0[START:])-len(np.unique(t0[START:])),
                leaves=sum(z['tally'][:,:,1].sum() for z in (a,b,t)))


if __name__=='__main__':
    work=Path(sys.argv[1])
    for x in map(int,sys.argv[2:]):
        n=8 if x<1000 else 12
        make(work,n,x%1000)
        print(inspect(work,n,x%1000),flush=True)
