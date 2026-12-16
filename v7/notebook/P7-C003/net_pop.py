"""Generate cohorts for the fresh capacity test. Codex (GPT-6)."""
from pathlib import Path
import argparse
import numpy as np
from net_value import domain,histories,train,checks

STEPS = (12,48,192,768)
FORMS = (0,2,8,32,-32)


def roster(d,m,blocks=96,offset=0):
    X = domain(d,8-d)
    laws = np.eye(d)[[0,0,d-1,d-1]*blocks]
    ref,train_set,audit = histories(X, laws,7452931+9*d+offset,m,64)
    return X,ref,train_set,audit


def experiment(work,d,m,form):
    X,truth,Y,val = roster(d,m)
    pred = train(X,Y,abs(form),79547391+9*d,STEPS,fixed=form<0)
    assert np.isfinite(pred).all()
    np.save(work/f'net_{d}_{m}_{form}.npy',pred)
    print(d,m,form,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('work',type=Path)
    p.add_argument('dim',type=int,nargs='*')
    p.add_argument('--m',type=int,default=0)
    args=p.parse_args()
    checks()
    for d in args.dim or (3,4):
        for m in ([args.m] if args.m else [6,96]):
            for form in FORMS:
                experiment(args.work,d,m,form)
