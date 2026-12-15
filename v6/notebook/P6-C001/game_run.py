"""Fresh stopping value control. New training, fixed game, two restarts/split."""
import os
for p in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"):
    os.environ[p]="1"
import argparse
import csv
import numpy as np
from game_train import train_cases,outputs,partition
from game_decide import NAMES,evaluate
from game_prices import game,CELL,TEST,ROOT,FOIL,CHILD,DRAW,CHANGES,pick
from erase import G,PAY,CLEAR,THREAT


def turn(i,r):
    return game.idx[tuple(np.rot90(CELL[i].reshape(3,3),r).ravel())]


ROT=np.array([[[turn(i,r) for r in range(4)] for i in candidates] for candidates in CHILD])


def add(seed,model,name):
    train,held=partition(seed)
    mask=held&CHANGES
    result=evaluate(seed,name,model)
    _,_,z=outputs(model,name)
    s=z[:,0]
    if name=="step":
        s=CLEAR-2*s*(CLEAR-THREAT)
    def policy(x):
        return pick(x)[mask].mean()
    a=np.sort(s[TEST],axis=2)[:,:,:2].mean(2)
    b=s[ROT].mean(2)
    c=s[CHILD]
    # 4fold rotated choices have the same raw number of calls.
    # Snap scores on candidates to a fixed grid such that the old
    # common true price is a cell center.
    quant=lambda x,unit:np.round((x+G*PAY)/unit)*unit-G*PAY
    assert not train[ROT[held]].any()
    decisive=(s[TEST]-game.old_target[TEST])[mask]
    alarm=np.abs(decisive)>=(CLEAR-THREAT)/2
    m=a[mask,0]-a[mask,1]
    return dict(**result,rotate=policy(b),rot_min=policy(np.sort(s[ROT],2)[:,:,:2].mean(2)),
                coarse=policy(quant(c,.2)),coarse_past=policy(quant(a,.2)),
                alarm=alarm.mean(),
                margin=np.mean(m*(DRAW[mask,0]-DRAW[mask,1])),
                oldbound=np.mean(np.minimum(1.,np.sum(decisive**2,axis=(1,2))/(CLEAR-THREAT)**2)))


def study(seed):
    out=[]
    for rep in range(2):
        _,models=next(train_cases(seed,NAMES,steps=1200,rep=rep))
        for name,model in zip(NAMES,models):
            result=add(seed,model,name)
            out.append(dict(split=seed,init=rep,arm=name,
                            **{k:format(v,".12g") for k,v in result.items()}))
    print(seed,flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("destination")
    p.add_argument("--workers",type=int,default=1)
    p.add_argument("--first",type=int,default=75101)
    p.add_argument("--n",type=int,default=96)
    a=p.parse_args()
    from multiprocessing import Pool
    with Pool(a.workers) as pool,open(a.destination,"x",newline="") as f:
        w=None
        for group in pool.imap(study,range(a.first,a.first+a.n)):
            if w is None:
                w=csv.DictWriter(f,fieldnames=sorted(set.union(*(set(r) for r in group))),
                                 lineterminator="\n")
                w.writeheader()
            w.writerows(group)
            f.flush()
