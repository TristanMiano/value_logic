"""An evolved ledger of payoffs for changing possession in full games."""
import sys,time
from pathlib import Path
import numpy as np
from numba import njit
from courts import N,F,LENS,court,simulate,value,shuffle,START

POP=24
GAMES=12
EPOCHS=96
SAVE=(0,1,4,8,16,32,48,64,80,96)
RATES=(0.,.04,.15,.4,1.)
TYPES=('earn','drift','mixed','calibrated','fans')
PRIMARY=0
NOISE=.05


@njit(cache=True)
def unit(w):
    y=np.sqrt((w*w).sum())
    if y<1.e-12:
        return np.zeros_like(w)
    return w/y


@njit(cache=True)
def normalize(a):
    for j in range(len(a)):
        a[j]=unit(a[j])


@njit(cache=True)
def vote(h,bank,signs,tests,seed,goal,noise,gate=1.):
    # Each new student gets four paired practice games per aim against
    # contemporaries still using their inherited signs.
    n=len(bank)
    choices=np.ones((n,2))
    if tests==0:
        return choices
    for j in range(n):
        for side in (0,1):
            estimate=0.
            d=1.-2.*side
            for t in range(tests):
                s=shuffle(seed+275587*j+410871*side+3361*t)
                other=shuffle(s+2351)%(n-1)
                if other>=j:
                    other+=1
                orientation=signs[other,side]
                diff=0.
                for a in (1.,-1.):
                    y=simulate(h,s,1-2*(t%2),bank[j],bank[other],noise,noise,a,orientation,START,gate)
                    diff+=a*value(y,goal)
                estimate+=d*diff
            if estimate<0. or (estimate==0. and shuffle(seed+313*j+side)%2==1):
                choices[j,side]=-1.
    return choices


@njit(cache=True)
def league(h,bank,uses,first,seed,goal,noise,pairs,gate=1.):
    n=len(bank)
    income=np.zeros(n)
    rounds=np.zeros((n,2))
    games=np.zeros((n,2))
    for t in range(pairs):
        seq=np.random.permutation(n)
        side=(first+t)%2 if first==2 else first
        for k in range(0,n,2):
            i=seq[k]
            j=seq[k+1]
            s=shuffle(seed+1738421*t+7323*k)
            y=simulate(h,s,1,bank[i],bank[j],noise,noise,uses[i,side],uses[j,side],START,gate)
            u=(1.-2.*side)*value(y,goal)
            games[i,side]+=1
            games[j,side]+=1
            rounds[i,side]+=u
            rounds[j,side]-=u
            income[i]+=u
            income[j]-=u
    return income/pairs,rounds,games


@njit(cache=True)
def dynasty(h,seed,first,style,goal,generations=EPOCHS,number=POP,games=GAMES,noise=NOISE,gate=1.):
    # first: 0 increase, 1 decrease, 2 both. earn and drift cannot reverse.
    # 2 is mixed with mandatory use as given. 3 can learn separately per job.
    # 4 knows whether to reverse by decree.
    np.random.seed(seed)
    bank=np.random.randn(number,F)
    normalize(bank)
    signs=np.ones((number,2))
    if style==4:
        signs[:,1]=-1.
    assert first==2 or style<=1
    hist=np.zeros((generations+1,number,F))
    uses=np.zeros((generations+1,number,2))
    tree=np.zeros((generations,number),np.int16)
    earned=np.zeros((generations,number,2))
    for epoch in range(generations+1):
        old=np.random.randint(0,2**31)
        if style==3:
            signs=vote(h,bank,signs,4,old,goal,noise,gate)
        hist[epoch]=bank
        uses[epoch]=signs
        if epoch==generations:
            break
        a,d,g=league(h,bank,signs,first,old+7804353,goal,noise,games,gate)
        earned[epoch]=d/np.maximum(1.,g)
        a+=np.random.rand(number)*1.e-7
        if style==1:
            a=np.random.rand(number)
        # Each vacant place samples three candidates. Offspring mutate their
        # priorities continuously, with occasional new immigrants.
        parents=np.random.randint(0,number,(number,3))
        child=np.zeros_like(bank)
        reading=np.ones_like(signs)
        mutation=np.random.randn(number,F)
        for j in range(number):
            q=parents[j,0]
            for k in (1,2):
                if a[parents[j,k]]>a[q]:
                    q=parents[j,k]
            r=np.random.rand()
            tree[epoch,j]=q
            if r<.04:
                child[j]=mutation[j]
                tree[epoch,j]=-1
                if style==4:
                    reading[j,1]=-1.
            else:
                magnitude=.025 if r<.6 else (.08 if r<.9 else .18)
                child[j]=bank[q]+mutation[j]*magnitude
                reading[j]=signs[q]
        normalize(child)
        bank=child
        signs=reading
    return hist,uses,tree,earned


def probe(h,seed,goal=0):
    out=[]
    for first,style in [(0,0),(1,0),(0,1),(2,2),(2,3),(2,4)]:
        a,b,t,y=dynasty(h,int(seed)+174*first+903*style,first,style,goal)
        assert np.isfinite(a).all() and np.allclose((a*a).sum(2),1.)
        avg=(a[-16:]*b[-16:,:,0,None]).mean((0,1))
        if first==1:
            avg=-avg
        out.append(np.r_[avg,np.linalg.norm(avg),np.mean(b[-16:,:,0]!=b[-16:,:,1])])
    return np.stack(out)


if __name__=='__main__':
    for h in (0,1,2):
        for m in range(2):
            t=time.perf_counter()
            print(h,m,probe(h,3815+m).round(2),round(time.perf_counter()-t,2),flush=True)
