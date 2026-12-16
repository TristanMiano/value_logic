"""Matched earlier labels for three alternatives to a neural teacher."""
import sys
from pathlib import Path
import numpy as np
from tutors import TASK, room, moving
from sectors import data
from fit_tuition import FIRST, SIZE
from tutor_market import private_days,private_read

FAMILIES=("ridge","radial","trees")


def alternatives(c):
    from sklearn.ensemble import ExtraTreesRegressor
    from scipy.spatial.distance import cdist
    n=c.a
    x=c.x[:n]
    gram=x.T@x+.15*n*np.eye(x.shape[1])
    alpha=c.x@np.linalg.solve(gram,x.T)
    radial=np.exp(-cdist(c.x,x,"sqeuclidean")/(2*x.shape[1]))
    kernel=np.linalg.solve(radial[:n].T+.01*n*np.eye(n),radial.T).T
    for seed in range(FIRST,FIRST+SIZE):
        goals=c.goals[:n].copy()
        rng=np.random.default_rng([94136,seed,91])
        rng.shuffle(goals[:,-1])
        # Same response labels as the neural study. Trees are trained one
        # target at a time to align their supervision with the other models.
        tree=np.stack([ExtraTreesRegressor(n_estimators=96,min_samples_leaf=4,
            max_features=.8,n_jobs=1,random_state=seed*100+i).fit(
            x,goals[:,i]).predict(c.x) for i in range(len(TASK))],-1)
        yield np.stack([alpha@goals,kernel@goals,tree])


def build(tmp,tag):
    c=room(data(tmp)[tag])
    ids,stop=private_days(c,range(FIRST,FIRST+SIZE))
    forecasts=np.stack(list(alternatives(c)))
    streams={}
    for j,name in enumerate(FAMILIES):
        temp=forecasts[:,j].transpose(0,2,1)[...,None]
        moves=private_read(c,temp,ids)
        for state,change in (("fixed",moves),("update",moving(moves))):
            pred=(c.base.T[None,:,:,None]+change).clip(0.,1.)
            y=c.y.T[None,:,:,None]
            reference=c.base.T[None,:,:,None]
            streams[name+"_"+state]=(.5/c.scale)*(
                ((y-reference)**2-(y-pred)**2)[:,:,stop:])
    np.savez(tmp/f"rivals_{tag}.npz",delay=c.b-stop,**streams)


if __name__=="__main__":
    build(Path(sys.argv[1]),sys.argv[2])
