"""Use complete activation support from two boards in each intervention."""
import numpy as np
from game_train import game,ROOT,TEST,CHILD,CHANGES,DRAW,partition,train_cases,outputs,LEFT,rng
from game_prices import pick
from erase import CLEAR,THREAT
from horizon import price_map,predict
from game_decide import NAMES


def crossing(model,h,low,high,beta,g,base):
    a=h[low]
    b=h[high]
    width=model[2].astype(float)
    bias=model[3]
    w=model[4][:,0]
    def raw(x):
        return np.maximum(0,x@width+bias)@w+model[5][0]
    def compare(mask):
        return raw(np.where(mask,b,a))-raw(np.where(mask,a,b))
    d=b-a
    normal=beta/np.linalg.norm(beta)
    # Form coordinate swaps using real activations only.
    # Alternative signs move the centered contrasts by the exact same
    # absolute amount in each neuron.
    aligned=(d*normal>=0.)
    control=g.random((18,len(a),a.shape[1]))>.5
    matched=compare(control)
    target=compare(aligned)
    alt=compare(d*base>=0.)
    natural=raw(b)-raw(a)
    # Interpolate the swaps to the actual size of the old price
    # contrast. The two endpoints now carry exactly the old
    # estimated contrast in the indicated orientation.
    denom=abs(d*normal).sum(1)
    scale=np.divide(d@normal,denom,out=np.zeros(len(d)),where=denom>0.)
    mid=.5*(a+b)
    def partial(signs):
        z=.5*scale[:,None]*abs(d)*signs
        return raw(mid+z)-raw(mid-z)
    small=partial(np.sign(normal))
    noise=partial(2.*control-1.)
    assert max(abs(scale))<1.+1.e-10
    assert np.max(abs((scale[:,None]*abs(d)*np.sign(normal))@beta-d@beta))<1.e-9
    # Exact secant accounting between *natural* endpoints for a
    # separate direction test, using no off-board activation pattern.
    lo=a@width+bias
    hi=b@width+bias
    diff=hi-lo
    slopes=np.divide(np.maximum(hi,0.)-np.maximum(lo,0.),diff,
                     out=(lo>0.).astype(float),where=abs(diff)>1.e-14)
    salience=(slopes*w)@width.T
    effects=(salience@normal)*(d@normal)
    assert np.max(abs((salience*d).sum(1)-natural))<1.e-9
    return dict(natural=natural.mean(),separate=effects.mean(),rest=np.mean(natural-effects),
                aligned=target.mean(),alignedpos=(target>0).mean(),altsign=alt.mean(),
                randomabs=abs(matched).mean(),n=natural.size,
                partial=small.mean(),smallfoil=abs(noise).mean(),share=abs(scale).mean(),
                measure=np.mean(d@beta),risk=np.mean((d@beta-natural)**2)**.5)


def compare(seed,model,name):
    train,held=partition(seed)
    learn=train&game.continuing&(LEFT==2)
    keep=held&CHANGES
    x,h,z=outputs(model,name)
    s=z[:,0]
    out=predict(seed,0,model,name,.01)
    earlier,beta=price_map(x,s,learn,.01)
    # Other continuing boards, supplied the same number of prices.
    g=rng(seed,417)
    rest=np.flatnonzero(train&game.continuing&(LEFT>=3))
    other=g.choice(rest,learn.sum(),replace=False)
    past,base=price_map(x,s,other,.01)
    out["other"]=pick(past[CHILD])[keep].mean()
    ac=CHILD[keep]
    u,v=np.array([w[np.argsort(r)] for w,r in zip(ac,DRAW[keep])]).T
    lo,hi=np.stack([t[np.argsort(r)] for t,r in zip(TEST[keep],DRAW[keep])]).transpose(1,0,2)
    flag=game.old_target[lo]<0.
    l,r=lo[flag],hi[flag]
    assert np.max(abs(game.old_target[r]-game.old_target[l]-(CLEAR-THREAT)))<1.e-10
    for k,i,j in [("early",l,r),("late",u,v)]:
        obs=crossing(model,x,i,j,beta,g,base)
        out.update({k+"_"+name:value for name,value in obs.items()})
    return out


if __name__=="__main__":
    import sys
    stats=[]
    n=int(sys.argv[1]) if len(sys.argv)>1 else 3
    for s in range(182,182+n):
        _,nets=next(train_cases(s,NAMES))
        stats.append(compare(s,nets[2],"cells"))
    for k in stats[0]:
        if k.endswith("_teacher"):
            continue
        arr=np.array([r[k] for r in stats])
        print(k,round(arr.mean(),4),round(arr.std(ddof=1),4))
