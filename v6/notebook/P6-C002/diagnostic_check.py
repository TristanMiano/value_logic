"""Enumerate actual equipment, reference purchases and offers independently."""
from diagnostic import Device, decisions, earned, risk, data, posterior_average, transplant
from diagnostic_run import JOBS
import numpy as np


def by_type(dev,q,guess,price,tasks,flip):
    # Column order none, noisy reference, exact reference.
    old=dev.check()
    N=len(q)
    cash=np.zeros((N,3))
    for j,noise in enumerate((.5,.25,0.)):
        for purchased in (True,False):
            # The original judge's purchase rather than the name of its type.
            prob=np.where(old==purchased,1-noise,noise)
            guessed=guess@(prob[::-1] if flip else prob)
            for typ in range(2):
                # Compute expected payoff per true outcome.
                for y in (0,1):
                    joint=.5*prob[typ]*(q[:,typ] if y==1 else 1-q[:,typ])
                    if tasks=='uniform':
                        # Conditional on the action, mean declined offer is
                        # the midpoint of the missed interval.
                        outcome=guessed*y+(1-guessed)*(1+guessed)/2
                    else:
                        outcome=sum(np.where(guessed>t,y,t) for t in tasks)/len(tasks)
                    cash[:,j]+=joint*outcome
        cash[:,j]-=price*[0,.15,1][j]
    return cash


def main():
    rng=np.random.default_rng(311)
    largest=np.zeros(4)
    for j in range(10):
        dev=Device.random(rng)
        for case in ('twins','cancel','ordinary','short'):
            u,z=data(rng,128,case)
            q=dev.truth(u,z)
            g=rng.random(q.shape)
            fee=rng.choice([.008,.024,.060,.105],len(g))
            if case=='twins':
                assert np.allclose(u.sum(1),0)
                assert np.allclose(q[:64],1-q[64:])
                assert np.allclose(q.mean(1),.5)
            # Check numerical prior mixture against higher-order quadrature.
            err=np.max(abs(posterior_average(u,z,6)-posterior_average(u,z,11)))
            largest[0]=max(largest[0],err)
            for job in JOBS.values():
                full=by_type(dev,q,g,fee,job,False)
                rev=by_type(dev,q,g,fee,job,True)
                pick=decisions(g,fee,job)
                proposals=by_type(dev,g,g,fee,job,False)
                assert np.allclose(proposals.max(1),proposals[np.arange(len(q)),pick])
                for tick,xx,reverse in [(1,full,False),(2,rev,True)]:
                    actual=earned(q,g,fee,pick,job,reverse)
                    err=np.max(abs(actual-xx[np.arange(len(g)),pick]))
                    largest[tick]=max(largest[tick],err)
                got=full[np.arange(len(g)),pick]
                shuffled=np.zeros_like(got)
                for c in np.unique(fee):
                    ids=fee==c
                    shuffled[ids]=full[ids][:,pick[ids]].mean(1)
                stats=risk(q,g,fee,job)
                largest[3]=max(largest[3],abs(stats['mixgain']-(got-shuffled).mean()))
        z,(u,v,t,f,r)=transplant(rng,dev,128)
        get=lambda x:dev.parts(x,z).sum(1)
        x,y=get(t).T
        assert np.allclose(abs(2*x),abs(y))
        assert np.allclose(get(u),np.c_[x,0*y])
        assert np.allclose(get(v),np.c_[-x,y])
        assert np.allclose(get(f),np.c_[-x,0*y])
        assert np.allclose(get(r),np.c_[x,-y])
    print('max errors prior numerical integration, net, reversed, reallocating',largest)
    assert largest[0]<1.e-4 and max(largest[1:])<1.e-12
    print('validated 15360 decisions, 1280 matched changes')


if __name__=='__main__':
    main()
