"""Which price information supports a move on the decisive positions?"""
import numpy as np
from game_prices import (score_comparison,probes,game,CHILD,ROOT,TEST,FOIL,
                         DRAW,CHANGES,pick,read)
from game_train import train_cases,outputs,partition,rewards
from erase import CUT,CLEAR,THREAT,PAY,G


def noise_value(v,scale=.04):
    # Exact choice probability under independent uniform +/-scale noise.
    d=np.minimum(1.,np.abs(v[:,0]-v[:,1])/(2*scale))
    not_chosen=.5*(1.-d)**2
    best=pick(v)
    return best+(1.-2*best)*not_chosen


def evaluate(seed,name,model):
    train,held=partition(seed)
    use=held&CHANGES
    l,h,z=outputs(model,name)
    s=z[:,0]
    original=rewards(name)
    if name=="step":
        # On these queries probability 1/2 of a finish means a
        # surviving threat, so reverse and scale the sign.
        s=CLEAR-2*s*(CLEAR-THREAT)
        z=s[:,None]
    def rate(v):
        return float(np.mean(v[use]))
    earlier=np.sort(s[TEST],axis=2)[:,:,:2].mean(axis=2)
    def rms(x,where=use):
        return np.mean(x[where]**2)**.5
    def calc(x):
        return rate(pick(x[CHILD]))
    scored=score_comparison(z)
    # Discard the actual score directions. The remaining activation
    # is not used by any original affine output. One hidden example
    # may have no valid raw-board counterpart after projection.
    w=model[-2].astype(float)
    null=h-(h@w)@np.linalg.pinv(w)
    assert np.max(abs(null@w))<1.e-8
    mask=train&game.continuing
    res=probes(l,h,z,mask)
    if name.startswith("cells"):
        # The engineered features are still included as an outside rival.
        assert np.all((game.inputs[:,:19]==0)|(game.inputs[:,:19]==1))
    ans=dict(training=train.sum(),probe=mask.sum(),total=held.sum(),cases=use.sum(),
             earlyrmse=rms(z[TEST,0]-game.old_target[TEST]),
             latermse=rms(z[CHILD,0]-game.old_target[CHILD]),
             eightdiff=rate(np.sum(z[CHILD,0]*(2*DRAW-1),axis=1)),
             noise=rate(noise_value(s[CHILD])),noise_earlier=rate(noise_value(earlier)),
             **{k:rate(v) for k,v in scored.items()},
             **{"read_"+k:calc(v) for k,v in res.items()},
             read_null=calc(read(null,mask)))
    if name=="step":
        # Above RMSE refer to prices transformed onto this use's
        # old scale, not estimated one-step probabilities at other boards.
        assert np.max(abs((original[TEST]-.5*(game.old_target[TEST]<CUT))))<1.e-12
    return ans


NAMES=("score","score_stop","cells","cells_stop","late","step")


def run(seed,steps=1200,names=NAMES):
    _,models=next(train_cases(seed,names,steps=steps))
    return {name:evaluate(seed,name,model) for name,model in zip(names,models)}


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--n",type=int,default=5)
    p.add_argument("--start",type=int,default=130)
    p.add_argument("--steps",type=int,default=1200)
    a=p.parse_args()
    all_rows=[run(i,a.steps) for i in range(a.start,a.start+a.n)]
    print("N, training",np.round(np.mean([[r["score"][k] for k in ("cases","total","training")]
                                          for r in all_rows],0),1))
    for keys in ["earlyrmse latermse native earlier foil noise noise_earlier ask3",
                 "read_spline read_hidden read_both read_both8 read_null read_first read_features"]:
        print(keys)
        for name in NAMES:
            arr=np.array([[r[name].get(k,np.nan) for k in keys.split()] for r in all_rows])
            print(name,*np.mean(arr,0).round(4))
    for name,b,c in [("score","earlier","native"),("score","earlier","foil"),
                     ("cells","earlier","native"),("score","read_hidden","read_spline")]:
        a=np.array([r[name][b]-r[name][c] for r in all_rows])
        print(name,b,c,np.round([a.mean(),a.std(ddof=1)],4))
