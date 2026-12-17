"""Replay actual released cohorts with interventions on hidden innovations."""
from trustees import (np,sys,Path,K,njit,AUCTIONS,POP,sample,assess,DURATION,STEP,FINE)
from needle import winner
from trustees_grade import IDS,CUT,SCHEMES
from book import table


@njit(cache=True)
def run(w,g,seed):
    np.random.seed(seed)
    p=np.empty((4,POP,2*K+1))
    p[:]=w
    u,v=K+1,K+3
    for j in (2,3):
        p[j,:,v]+=p[j,:,u]
        p[j,:,u]=0.
    a=np.empty_like(w)
    parents=np.empty(POP,np.int64)
    error=0.
    for t in range(2*DURATION):
        draw=np.random.rand(AUCTIONS,7)
        extra=np.random.rand(48,4)
        lots=np.random.randint(0,POP,(POP,3))
        eps=np.random.randn(POP,2*K)
        if t<DURATION:
            continue
        game=sample(g,draw,1.,1.,0.)
        for k in range(len(p)):
            pay=assess(p[k],game,1.)[:,0]
            if k==0:
                first=pay.copy()
            for j in range(POP):
                error=max(error,abs(pay[j]-first[j]))
                who=winner(pay,lots[j])
                if k==0:
                    parents[j]=who
                else:
                    assert who==parents[j]
                for h in range(2*K):
                    a[j,h]=p[k,who,h]+eps[j,h]*STEP
                a[j,-1]=1.
                if k%2==1:
                    delta=.5*(eps[j,u]+eps[j,v])*STEP
                    for h in (u,v):
                        a[j,h]=p[k,who,h]+delta
            p[k]=a
    return p,error


def main(work):
    rows=[]
    h=SCHEMES.index('observed')
    for n in (8,12):
        for i in IDS:
            with np.load(work/'trustee'/str(n)/f'{i}.npz') as f:
                w=f['record'][:,h]
            with np.load(work/'divided'/str(n)/f'{i}.npz') as f:
                rates=f['rates'][0,:,:,0]
            for direction in (0,1):
                seed=int(np.random.SeedSequence([82633,n,i,direction]).generate_state(1)[0])
                a=w[direction,CUT]
                p,error=run(a,rates[direction],seed)
                assert np.array_equal(p[0],w[direction,-1])
                assert error<1e-13
                buy=(np.abs(.8*(p[:,:,1]+p[:,:,K+1]))>FINE).mean(axis=1)
                rows.append(dict(n=n,i=i,direction=direction,error=error,
                    base=buy[0],split=buy[1],reset=buy[2],both=buy[3]))
    table(work,'trust_replay',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
