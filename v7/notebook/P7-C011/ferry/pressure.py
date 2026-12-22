"""Evolution over a graded cost of changing the settlement's initial standard."""
import numpy as np
from strategic import RATE2,choices,table,ROOT,GRID
from numba import njit

SIZE=48
LIFE=160
SCALE=.0007


@njit
def settle(seed,payoff,sigma,rest,initial,noise=SCALE):
    np.random.seed(seed)
    x=np.random.randint(0,10001,SIZE)
    for j in range(SIZE):
        if initial==1:
            x[j]//=4
        elif initial==2:
            x[j]=10000-x[j]//4
    history=np.zeros((LIFE,SIZE),dtype=np.int32)
    for t in range(LIFE):
        history[t]=x
        nxt=x.copy()
        for i in range(SIZE):
            l=np.random.randint(SIZE)
            m=(l+np.random.randint(1,SIZE))%SIZE
            p=np.random.random()
            a=x[l] if payoff[x[l]]+noise*np.log((1-p)/p)>=payoff[x[m]] else x[m]
            fresh=np.random.randint(0,10001)
            redo=np.random.random()
            step=int(np.rint(sigma*10000*np.random.randn()))
            nxt[i]=fresh if redo<rest else abs((a+step+10000)%20000-10000)
        x=nxt
    return history


def pay(d,r=.16):
    return (choices(r,2,d)[:,0]+choices(r,10,d)[:,0])/2


if __name__=='__main__':
    for d in (.05,.14):
        w=pay(d)
        for sd in [.002,.008,.016,.032,.063]:
            for rest in [0.,.03,.15]:
                a=np.array([settle(k,w,sd,rest,0)[-20:] for k in range(24)])
                z=a/10000
                print(d,sd,rest,'x',round(z.mean(),3),'high',round((z>.45).mean(),3),'worlds',round((z.mean((1,2))>.45).mean(),3),'net',round(w[a].mean(),6))
