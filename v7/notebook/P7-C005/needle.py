"""Cheap substitutes for the price setter. New development on district populations."""
from trustees import (np,Path,sys,njit,K,PUBLISH,STEP,FINE,DURATION,POP,AUCTIONS,
                      RATE,act,assess,sample)

RULES=('feedback','steady','decay','sweep','initial','later','aggregate',
       'officer','chirp','warm','spaced','balanced','ladder','grid','wheel','window',
       'random_log','repeated','feedback_one','fixed_one')
M=len(RULES)
IDS=tuple(range(821,965))


@njit(cache=True)
def winner(p,contest):
    a=contest[0]
    for j in contest[1:]:
        if p[j]>p[a]:
            a=j
    return a


@njit(cache=True)
def develop(parent,rates,seed):
    np.random.seed(seed)
    state=np.zeros((M,POP,2*K+1))
    state[:]=parent
    child=np.empty_like(parent)
    fees=np.full(M,FINE)
    record=np.zeros((M,DURATION,8))
    for t in range(DURATION):
        draw=np.random.rand(AUCTIONS,7)
        tests=np.random.rand(RATE,4)
        lottery=np.random.randint(0,POP,(POP,3))
        noise=np.random.randn(POP,2*K)
        reporter=np.random.randint(0,POP)
        original=tests.copy()
        game=sample(rates,draw,1.,1.,0.)
        for j in range(M):
            p=state[j]
            live=assess(p,game,1.)[:,0]
            steady=.0024
            smooth=steady+.016*np.exp(-t/13.)
            price=fees[j]
            if j==1 or (j==4 and t>=64):
                price=steady
            elif j==2 or (j==5 and t<64):
                price=smooth
            elif j==3:
                price=.072*(.002/.072)**((t%16)/15.)
            elif j==8:
                price=.072*(.002/.072)**((t%4)/3.)
            elif j==9:
                price=.008 if t%16==0 else steady
            elif j==10:
                price=.002 if t%2==0 else .004
            if j==11:
                for h in range(RATE):
                    tests[h,2]=1. if h%2==0 else 0.
            debit=act(p,tests,RATE,13,price)
            paid=debit.mean()*AUCTIONS/(RATE*price)
            if j>=12 and j<18:
                # Twelve comparisons split across distinct fixed prices.
                # Each pair offers the two opposite orientations except in
                # the independent logarithmic draw.
                debit[:]=0.
                price=0.
                paid=0.
                for h in range(RATE):
                    k=h//2
                    q=.002*2.**k
                    sense=1. if h%2==1 else -1.
                    if j==13:
                        q=.002+.012*k
                    elif j==14:
                        q=.002*2.**(k+(t%4)/4.)
                    elif j==15:
                        q=.002*1.6**k
                    elif j==16:
                        q=.002*32.**original[h,3]
                        sense=1. if original[h,2]>.5 else -1.
                    elif j==17:
                        q=.002*4.**(k//2)
                    price+=q/RATE
                    for z in range(POP):
                        if sense*.8*(p[z,1]+p[z,K+1])>q:
                            paid+=1./(RATE*POP)
                            debit[z]+=q/AUCTIONS
            if j>=18:
                if j==19:
                    price=.01
                debit=act(p,original,1,13,price)
                paid=debit.mean()*AUCTIONS/price
            signal=paid
            if j==6 or j==7:
                first=act(p,tests,1,13,price)*AUCTIONS/price
                signal=first.mean() if j==6 else first[reporter]
            if j==5 and t<64:
                fees[j]=steady
            else:
                fees[j]=min(.13,max(.002,price*np.exp(2.*(signal-.25))))
            score=live-debit
            changes=0
            for k in range(POP):
                a=winner(score,lottery[k])
                changes+=int(a!=winner(live,lottery[k]))
                for h in range(2*K):
                    child[k,h]=p[a,h]+STEP*noise[k,h]
                child[k,-1]=1.
            # weak order changed on at least one pair (exact ties very rare)
            moved=0
            for a in range(POP):
                for b in range(a):
                    if (live[a]-live[b])*(score[a]-score[b])<0:
                        moved=1
                        break
                if moved:
                    break
            p[:]=child
            trial=np.abs(.8*(p[:,1]+p[:,K+1]))
            row=record[j,t]
            row[0]=(trial>FINE).mean()
            row[1]=price
            row[2]=paid
            row[3]=debit.mean()
            row[4]=moved
            row[5]=int(changes>0)
            row[6]=changes/POP
            row[7]=np.minimum(trial,.13).dot(np.minimum(trial,.13))/.52/POP
    return record


def run(work,n,i):
    d=work/'needle_menu'/str(n)
    d.mkdir(exist_ok=True,parents=True)
    path=d/f'{i}.npy'
    if path.exists():
        return
    a=[]
    with np.load(work/'divided'/str(n)/f'{i}.npz') as f:
        w=f['weights'][:,PUBLISH,-1]
        v=f['rates']
    for h in (0,1):
        seed=int(np.random.SeedSequence([304581,n,i,h]).generate_state(1)[0])
        a.append(develop(w[h],v[0,h,:,0],seed))
    with open(path.with_suffix('.part'),'wb') as g:
        np.save(g,np.stack(a))
    path.with_suffix('.part').replace(path)


if __name__=='__main__':
    for h in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),8+4*(h//1000),h%1000)
