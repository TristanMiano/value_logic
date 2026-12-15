"""Development for price-only logic and planning."""
from office import *
import sys,time


def run(seed,kinds,steps):
    rng=np.random.default_rng(311+seed)
    a,b,U,c,h,fee=logical_data(rng,4096)
    x=record(a,b,U)
    y=expected(a,b,U)
    for kind in kinds:
        t=time.monotonic()
        net=train(kind,seed,steps)
        ans,w=act(net,x,c,h)
        out=settle(y,c,h,ans,w,fee)
        print(seed,kind,'seconds',round(time.monotonic()-t,2))
        print('new logical targets',*(k+'='+str(round(v*100,3)) for k,v in out.items()))
        gate=truth_test(net)
        print('wrong',sum(e[0] for e in gate.values()),'of 256',
              'worst',max(e[1] for e in gate.values()))
        if kind!='plain':
            H=latent(net,x)
            M=np.linalg.lstsq(np.c_[H,np.ones(len(H))],y,rcond=None)[0]
            err=(np.c_[H,np.ones(len(H))]@M-y)
            print('linear residue',np.sqrt((err**2).mean()))


if __name__=='__main__':
    run(int(sys.argv[1]),sys.argv[3:],int(sys.argv[2]))
