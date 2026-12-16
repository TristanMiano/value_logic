"""Fresh randomized schools. Keep fitted counterfactual results in scratch only."""
from pathlib import Path
import sys
import numpy as np
from tutors import train, room, moving
from sectors import data
from tutor_market import panel, private_days, private_read
from tuition import paired

FIRST=17001
SIZE=96
CHUNK=8
SITES=("road","power","dc","seoul")
WIDTHS=(16,4,64)


def diagnostics(c,z,seeds,delay):
    ids,stop=private_days(c,seeds)
    test=np.arange(c.b,len(c.y))
    assert c.b-stop==delay
    score=z["score"][...,0]
    inc=private_read(c,z["score"],ids)
    later=inc[:,:,test,:]
    # Diagnostic use of the later mean of the score without later labels.
    mu=later.mean(axis=2,keepdims=True)
    proposed=later-mu
    base=c.base[test].T[None,:,:,None]
    y=c.y[test].T[None,:,:,None]
    def value(shift):
        x=(base+shift).clip(0.,1.)
        return ((.5/c.scale)*((y-base)**2-(y-x)**2)).mean(2)
    future_intercept=value(proposed)
    mean_effect=(mu[:,:,0,:]*(y-base).mean(2)-.5*mu[:,:,0,:]**2)/c.scale
    # Score sign and the empirical value under monotone authority.
    measured=score[:,:,test].swapaxes(1,2)[:,None,:,:].astype(float)
    x=measured-measured.mean(2,keepdims=True)
    demo=score[:,:,c.a:stop].swapaxes(1,2)[:,None,:,:].astype(float)
    orientation=((demo-demo.mean(2,keepdims=True))*inc[:,:,c.a:stop,:]).mean(2)>0
    thresholded=value(later)*orientation
    updated=value(moving(inc,28)[:,:,test,:])*orientation
    truth=y-y.mean(axis=2,keepdims=True)
    covariance=(x*truth).mean(2)
    correlation=covariance/(1.e-15+(x*x).mean(2)**.5*(truth*truth).mean(2)**.5)
    # Conditional skill on the stated training task, for the 'shuffle' control
    # compare with the unshuffled task on later dates.
    true=c.goals[test].T
    err=score[:,:,test]-true[None]
    fitloss=np.mean(err**2,2)
    return dict(transductive=future_intercept,mean_effect=mean_effect,
        fixed_limit=thresholded,update_limit=updated,positive=orientation.astype(int),
        corr=correlation,fitloss=fitloss)


def location(tmp,site,width):
    return tmp/f"lessons_{site}_{width}.npz"


def generate(tmp,df,key,width):
    c=room(df)
    packets=[]
    for first in range(FIRST,FIRST+SIZE,CHUNK):
        seeds=range(first,first+CHUNK)
        z=train(c,width,seeds)
        if first==FIRST:
            paired(c,z,seeds)
        fixed,update,delay=panel(c,z,seeds)
        record=diagnostics(c,z,seeds,delay)
        # Income and signs at each student, day and service. Float64 to
        # preserve the fixed tie tolerance in the selection step.
        packet=dict(fixed=fixed,update=update,**record)
        assert all(np.isfinite(r).all() for r in packet.values())
        packets.append(packet)
        print(key,width,first,flush=True)
    path=location(tmp,key,width)
    np.savez(path,delay=delay,**{k:np.concatenate([v[k] for v in packets]) for k in packets[0]})


if __name__=="__main__":
    tmp=Path(sys.argv[1])
    key=sys.argv[2]
    df=data(tmp)[key]
    for width in map(int,sys.argv[3:]):
        generate(tmp,df,key,width)
