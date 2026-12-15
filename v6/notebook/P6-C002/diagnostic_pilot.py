"""Development cases only; do not pool with held-out cases."""
from diagnostic import *
import sys,time


def pilot(seed,steps=1100):
    rng=np.random.default_rng(seed)
    dev=Device.random(rng)
    print(dev)
    U,Z=data(rng,16384,'train')
    Q=dev.truth(U,Z)
    tests=[]
    for case in ['short','ordinary','twins','cancel']:
        u,z=data(rng,1200,case)
        q=dev.truth(u,z)
        tests.append((case,u,z,q,np.full(len(q),.024)))
    def show(label,func):
        print(label,end=' ')
        for case,u,z,q,fee in tests:
            est=func(u,z)
            s=risk(q,est,fee)
            print(case,*(round(s[x]*100,3) for x in ('old','optimal','net','acquisition','use','strong')),end=' | ')
        print()
    show('oracle',dev.truth)
    for k in ['price','wide','raw','flat','direct']:
        t=time.monotonic()
        net=train(k,U,Z,Q,seed,steps)
        show(k,lambda u,z:forecast(net,u,z))
        if k in ('price','direct','wide'):
            show('single',lambda u,z:reuse(net,u,z))
        print('fit seconds',round(time.monotonic()-t,2))


if __name__=='__main__':
    pilot(int(sys.argv[1]),int(sys.argv[2]))
