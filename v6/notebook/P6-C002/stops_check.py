"""Forward evaluation on every path using separate code-conditional laws."""
from stops import *
from teach_check import likelihood
import math


def forward(s,prior,sched,policy,u,cost):
    # Independent of the reference posterior transition in ledger.py.
    # Probability of (T,Y) for teachers A,B from primitive enumeration,
    # and uniform for C.
    vals=[likelihood(s,k) for k in 'AB']
    mass=np.array([1.])
    total=price=count=0.
    for depth in range(len(sched)+1):
        act=policy[depth] if depth<len(sched) else np.zeros(len(mass),dtype=bool)
        stop=mass*(1-act)
        if np.sum(stop)>0:
            end=np.zeros(len(stop))
            for j,truth in enumerate(product([0,1],repeat=3)):
                C=math.prod([2*x-1 for x in truth])
                t=(1+s*C)//2
                for f in range(2):
                    y=TEST[f,j]
                    bid=u[depth][:,t,f]
                    end+=(y-bid/2)*bid/16
            total+=stop@end
        if depth==len(sched):
            break
        price+=sum(mass*act)*cost[depth]
        count+=sum(mass*act)
        a=sched[depth]
        p=np.array([.25]*4) if a==2 else np.array([float(vals[a][g,x])
                                 for g in (-1,1) for x in (0,1)])
        mass=np.outer(mass*act,p).ravel()
    return np.array([total-price,price,count])*(1+s*prior)*.5


if __name__=='__main__':
    m=train(714,steps=80)
    rng=np.random.default_rng(329)
    err=0.
    for i in range(15):
        z=rng.uniform(-1,1,1)
        j=np.array([i%5])
        fee=rng.uniform(.0003,.01,(1,H))
        a=branch(m,z,j,'one')
        ideal=val(a[0][0])[0]
        for rule in RULES:
            policy,_=choose(a,fee,rule)
            p=settle(a,fee,policy)
            ref=sum(forward(s,z[0],SCHED[j[0]],policy,[r[2] for r in a],fee[0])
                     for s in (-1,1))
            error=max(abs(ref-np.array([p['gain'][0]+ideal,p['spend'][0],p['times'][0]])))
            err=max(err,error)
        exact=branch(None,z,j,'exact')
        vals=[settle(exact,fee,choose(exact,fee,k)[0])['gain'][0] for k in RULES[:-1]]
        assert max(vals)-min(vals)<1.e-10
    assert err<1.e-10
    print('90 plans, verification of exact policies. Largest discrepancy',err)
