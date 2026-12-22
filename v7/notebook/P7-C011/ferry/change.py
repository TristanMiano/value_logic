"""Fee change on the same founding cohort rather than separate histories."""
from pressure import *
from scipy.stats import t as student

TRIGGER=1660000
MODES=('keep','change','drift','closed','one')
SAMPLE=(0,1,5,10,20,40,80,120,160,240,320)


@njit
def follow(seed,start,payoff,mode):
    np.random.seed(seed)
    x=start.copy()
    origin=np.zeros(SIZE,dtype=np.int64)
    out=np.zeros((321,SIZE),dtype=np.int64)
    who=np.zeros_like(out)
    for t in range(321):
        out[t]=x
        who[t]=origin
        nx=x.copy()
        nw=origin.copy()
        for i in range(SIZE):
            l=np.random.randint(SIZE)
            m=(l+np.random.randint(1,SIZE))%SIZE
            p=np.random.random()
            k=l if payoff[x[l]]+SCALE*np.log((1-p)/p)>=payoff[x[m]] else m
            if mode==2:
                k=i
            fresh=np.random.randint(0,10001)
            redo=np.random.random()
            step=int(np.rint(.008*10000*np.random.randn()))
            nx[i]=abs((x[k]+step+10000)%20000-10000)
            nw[i]=origin[k]
            if mode<=2 and redo<.03:
                nx[i]=fresh
                nw[i]=1
        if mode==4 and t==0:
            nx[0]=5853
            nw[0]=1
        x=nx
        origin=nw
    return out,who


def history(seed):
    low=pay(.05)
    high=pay(.14)
    s=settle(seed,low,.008,.03,0)[-1].copy()
    aa=[choices(.16,c,.05) for c in [2,10]]
    bb=[choices(.16,c,.14) for c in [2,10]]
    arrays={}
    for idx,nm in enumerate(MODES):
        x,o=follow(seed+TRIGGER,s,high if idx else low,idx)
        a,b=bb if idx else aa
        small=bb[0][:,0]-aa[0][:,0]
        big=bb[1][:,0]-aa[1][:,0]
        before=high-low
        preference=lambda f: (f[x]>.0002).mean(1)
        arrays[nm]=dict(
            x=GRID[x].mean(1),q=a[x,1].mean(1),q10=b[x,1].mean(1),
            order=a[x,2].mean(1),score=(high if idx else low)[x].mean(1),
            renewal=before[x].mean(1),back=preference(before),
            lower=preference(-before),support=preference(big),oppose=preference(-small),
            origin=o.mean(1),more=(x>4500).mean(1),
            split=((before[x]>.0002)&(big[x]>.0002)&(small[x]<-.0002)).mean(1))
    return arrays


if __name__=='__main__':
    results=[history(i) for i in range(24)]
    for mode in MODES:
        heat={k:np.mean([r[mode][k] for r in results],0) for k in results[0][mode]}
        print(mode,*heat.keys())
        for t in [0,40,80,160,320]:
            print(t,*[round(z[t],4) for z in heat.values()])
