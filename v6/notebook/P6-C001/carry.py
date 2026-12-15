"""Price interpretation and interventions on the first activation vector."""
import numpy as np
from game_train import game,CELL,ROOT,TEST,CHILD,CHANGES,DRAW,partition,train_cases,outputs,LEFT,rng
from game_prices import pick
from erase import TARGET,CLEAR,THREAT
from horizon import price_map


def decompose(model,h,u,v,axis,g,normal):
    # From the natural low endpoint u to high endpoint v.
    # The high and low names refer to the desired later ordering,
    # never the network's observed preference between the boards.
    def later(w):
        x=np.maximum(0.,w@model[2]+model[3])
        return x@model[4][:,0]+model[5][0]
    a,b=h[u],h[v]
    x,y=later(a),later(b)
    unit=axis/np.linalg.norm(axis)
    score=(b-a)@unit
    if normal is None:
        pr=score[:,None]*unit
    else:
        # Predict the vector displacement conditional on the old
        # score contrast, using covariance of the earlier records.
        d=unit@normal
        pr=(score/(d@unit))[:,None]*d
    # Random matched control orthogonal to the carried direction.
    ctrl=g.normal(size=(12,len(x),len(unit)))
    ctrl-=(ctrl@unit)[:,:,None]*unit
    ctrl*=np.linalg.norm(pr,axis=1)[None,:,None]/np.linalg.norm(ctrl,axis=2,keepdims=True)
    prefix=later(a+pr)
    suffix=later(b-pr)
    total=y-x
    local=.5*(prefix-x+y-suffix)
    foil=.5*(later(a+ctrl)-x+y-later(b-ctrl))
    residual=total-local
    return dict(effect=np.mean(local),native=np.mean(total),
                leftover=np.mean(residual),foil=np.mean(foil),
                absfoil=np.mean(abs(foil)),intervened=np.mean(prefix>suffix),
                direct=np.mean(y>x),delta=np.mean(np.linalg.norm(pr,axis=1)),
                off=np.mean(np.mean(((a+pr)<0)|((b-pr)<0),axis=1)),
                clipped=np.mean(.5*(later(np.maximum(0.,a+pr))-x+y-later(np.maximum(0.,b-pr)))))


def sides(seed,rep,model,name):
    train,held=partition(seed)
    old=train&game.continuing&(LEFT==2)
    chosen=held&CHANGES
    x,h,z=outputs(model,name)
    s=z[:,0]
    native=pick(s[CHILD])[chosen].mean()
    v,beta=price_map(x,s,old,.01)
    out=dict(past=pick(v[CHILD])[chosen].mean(),unmoved=native)
    sides=CHILD[chosen]
    a,b=np.array([w[np.argsort(r)] for w,r in zip(sides,DRAW[chosen])]).T
    # For early work the desired contrast is known from the actual
    # old score on the lawful queries. On each decisive position
    # contrast every detecting deletion against the corresponding
    # harmless deletion of the same cell on the other side.
    low,high=np.stack([t[np.argsort(r)] for t,r in zip(TEST[chosen],DRAW[chosen])]).transpose(1,0,2)
    mask=(game.old_target[low]<0.)
    u=low[mask]
    v=high[mask]
    assert np.max(abs(game.old_target[v]-game.old_target[u]-(CLEAR-THREAT)))<1.e-10
    cov=np.cov(x[old],rowvar=False)
    for where,(i,j) in [("early",(u,v)),("late",(a,b))]:
        for typ,op in [("scaled",cov),("orth",None)]:
            report=decompose(model,x,i,j,beta,rng(seed,89+rep),op)
            out.update({where+"_"+typ+"_"+k:l for k,l in report.items()})
    return out


if __name__=="__main__":
    from game_decide import NAMES
    import sys
    n=int(sys.argv[1]) if len(sys.argv)>1 else 3
    for seed in range(171,171+n):
        _,models=next(train_cases(seed,NAMES))
        for i in (0,2):
            info=sides(seed,0,models[i],NAMES[i])
            print(seed,NAMES[i],*[round(info[k],3) for k in ("past","unmoved")])
            for prefix in ["early_scaled_","late_scaled_","early_orth_","late_orth_"]:
                print(prefix,*[round(info[prefix+k],3) for k in
                             ("effect","native","clipped","absfoil","intervened","off")])
