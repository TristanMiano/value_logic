"""Reread the same fitted value direction at a different horizon.

Fit the earlier score from its own activations when two cells are
empty. Carry this reader forward unchanged to one cell left.
"""
import numpy as np
from game_prices import read,game,ROOT,CHILD,CHANGES,pick,CELL,TEST,DRAW
from game_train import partition,outputs,train_cases,initial
from game_decide import NAMES
from erase import G,PAY,CLEAR,THREAT,LEFT


def size(x):
    return np.mean(x*x)**.5


def price_map(x,y,train,ridge=0.):
    x=x.astype(float)
    a=x[train].mean(0)
    b=y[train].mean()
    t=x[train]-a
    norm=(t*t).sum()/t.shape[1]
    if ridge:
        beta=np.linalg.solve(t.T@t+ridge*norm*np.eye(t.shape[1]),t.T@(y[train]-b))
    else:
        beta=np.linalg.lstsq(t,y[train]-b,rcond=1.e-7)[0]
    return b+(x-a)@beta,beta


def predict(seed,rep,model,name,ridge=0.):
    train,hold=partition(seed)
    old=train&game.continuing&(LEFT==2)
    use=hold&CHANGES
    x,h,z=outputs(model,name)
    s=z[:,0]
    if name=="step":
        s=CLEAR-2*(CLEAR-THREAT)*s
    def decision(v):
        return pick(v[CHILD])[use].mean()
    # Exact true step-value labels on earlier states already belong
    # to the old task. Main readout sees the learner's own estimates.
    dummy=initial(seed+rep*1000000,NAMES)
    fixed=[p[0].astype(float) for p in dummy]
    fx=outputs(fixed,name)[0]
    out=dict(boards=old.sum(),original=decision(s))
    for k,a in dict(first=x,last=h,score=s[:,None],fixed=fx,
                    raw=game.inputs[:,:19],engineered=game.inputs,
                    exact=game.old_target[:,None]).items():
        prices,w=price_map(a,s,old,ridge)
        out[k]=decision(prices)
        fit_true=price_map(a,game.old_target,old,ridge)[0]
        out[k+"_teacher"]=decision(fit_true)
    if z.shape[1]==2:
        out["outputs"]=decision(price_map(z,s,old,ridge)[0])
    # The only public variable supplied here is timing/seat.
    return out


def pilot():
    import argparse
    q=argparse.ArgumentParser()
    q.add_argument("--start",type=int,default=171)
    q.add_argument("--n",type=int,default=4)
    q.add_argument("--ridge",type=float,default=.01)
    a=q.parse_args()
    stats={n:[] for n in NAMES}
    for seed in range(a.start,a.start+a.n):
        _,models=next(train_cases(seed,NAMES))
        for model,name in zip(models,NAMES):
            stats[name].append(predict(seed,0,model,name,a.ridge))
    keys="boards original first last first_teacher last_teacher fixed raw engineered".split()
    print(*keys)
    for name,rows in stats.items():
        print(name,*np.mean([[x[k] for k in keys] for x in rows],axis=0).round(4))


if __name__=="__main__":
    pilot()
