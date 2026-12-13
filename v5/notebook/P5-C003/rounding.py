"""A twelve-job comparison. Receipts are conditional independent audit bits.
Columns of outputs are per job unless stated otherwise. No fitted study data."""

from functools import cache
import argparse
import numpy as np
from scipy.special import logit
from scipy.stats import binom

M=12
H=1/64
GRID=1/8+H*np.arange(17)
SINGLE=GRID[1::2]
LEVELS=(1,3,10,100,1000,10000)
TYPES=("first","second","even")
ALPHA=.01


def digits(radix,n):
    return np.arange(radix**n)[:,None]//(radix**np.arange(n))%radix


def construct():
    a=np.ones((6,6),int)
    a[0,0]=0
    a[1:,1:]=np.array([0,1,-1,-1,1])[(np.arange(5)[None,:]-np.arange(5)[:,None])%5]
    assert np.array_equal(a@a.T,5*np.eye(6))
    check=np.hstack((np.eye(6,dtype=int),a))
    z=digits(3,6)
    code=np.c_[-z@a.T%3,z]
    assert np.max(code@check.T%3)==0
    count=np.bincount((code!=0).sum(1))
    assert list(count[[0,6,9,12]])==[1,264,440,24]
    cols=digits(2,12)
    keys=(cols@check.T%3)@(3**np.arange(6))
    sizes=np.bincount(keys,minlength=729)
    assert sizes.min()>=5
    return check,code,[cols[keys==i] for i in range(729)]


CHECK,CODE,OPTIONS=construct()


def choose(prices):
    # Index points at the two ends of each containing interval. At
    # an exact grid point use the interval to its right except at 16.
    scaled=(prices-GRID[0])/H
    assert np.min(scaled)>=0 and np.max(scaled)<=16
    lows=np.minimum(15,np.floor(scaled).astype(int))
    index=(-lows@CHECK.T%3)@(3**np.arange(6))
    selected=[]
    for z,j,k in zip(scaled,lows,index):
        options=OPTIONS[k]+j
        selected.append(options[((options-z)**2).sum(1).argmin()])
    code=np.array(selected)
    assert (code@CHECK.T%3==0).all() and abs(GRID[code]-prices).max()<=H+1.e-14
    return code


def prob(kind,v):
    if kind=="first":  # also third, fifth and subsequent odd handovers
        return .5+v
    if kind=="second":
        return .5+(.5-v)/(2*(1-v))
    assert kind=="even"
    return 1-v


def mix(r):
    return np.array([(r+1)//2,int(r>=2),max(0,r//2-1)])


def decode(kind,n,x):
    # Exact finite maximum likelihood by enumeration of 729 residue classes,
    # optimizing the allowed integer price separately in each coordinate.
    p=prob(kind,GRID)
    score=x[:,:,None]*logit(p)+n*np.log1p(-p)
    best=np.stack([score[:,:,h::3].argmax(-1)*3+h for h in range(3)],axis=-1)
    val=np.take_along_axis(score,best,axis=-1)
    total=sum(val[:,j,CODE[:,j]] for j in range(12))
    residue=CODE[total.argmax(1)]
    return np.take_along_axis(best,residue[:,:,None],axis=-1)[:,:,0]


@cache
def factors(kind):
    p=prob(kind,GRID)
    a=np.arcsin(np.sqrt(p))
    affin=np.array([max(np.cos(a[l:]-a[:-l])) for l in range(1,len(a))])
    tau=2*min(min(p),1-max(p))
    step=min(abs(np.diff(logit(p))))
    return affin,tau,step


def joint(kind,n,improved=True):
    # Include both signs of every nonzero multiple of 3. For residues
    # 1 and 2, each absolute nonmultiple of 3 occurs with just one sign.
    affin,tau,step=factors(kind)
    u=affin**n
    multiples=2*u[2::3].sum()
    other=u[(np.arange(1,17)%3)>0].sum()
    def tilt(weight):
        if not improved:
            return 1.
        return min(1.,1/np.sqrt((1+weight*n)*tau)/(-np.expm1(-step/2)))
    total=tilt(1)*np.expm1(12*np.log1p(multiples))
    for w,k in ((6,264),(9,440),(12,24)):
        total+=k*tilt(w)*(1+multiples)**(12-w)*other**w
    return total


def threshold(p,q,n):
    return n*(np.log1p(-p)-np.log1p(-q))/(logit(q)-logit(p))


def separate(kind,n):
    # Counts up to the likelihood intersection go to the smaller probability.
    # Use exact binomial CDF/survival expressions, double precision.
    p=np.sort(prob(kind,SINGLE))
    h=np.floor(threshold(p[:-1],p[1:],n))
    tail=binom.sf(h,n,p[:-1])
    head=binom.cdf(h,n,p[1:])
    worst=np.max(np.r_[0,head]+np.r_[tail,0])
    return -np.expm1(M*np.log1p(-min(worst,1.-1.e-15)))


def enough(test,kind,target):
    low,high=0,32
    while test(kind,high)>target:
        high*=2
    # Binomial counts can cause small reversals in separate(). This
    # returns a sufficient integer, with no minimality claim.
    while high-low>1:
        mid=(low+high)//2
        if test(kind,mid)<=target:
            high=mid
        else:
            low=mid
    assert test(kind,high)<=target
    return high


def required(kind,size,alpha=ALPHA):
    # Any independent reader, including a joint decoder of the eight
    # scalar centers per job, must decode a pair near the difficult end.
    ps=np.sort(prob(kind,SINGLE))
    j=np.argmin(np.diff(np.arcsin(np.sqrt(ps))))
    a,b=ps[j:j+2]
    n=np.arange(0,2*enough(separate,kind,alpha/(size+1))+2)
    h=np.floor(threshold(a,b,n))
    err=(binom.sf(h,n,a)+binom.cdf(h,n,b))/2
    fail=-np.expm1(M*np.log1p(-err))
    # If the same book must survive every link, all paths with no
    # errors so far have the same encoded values. Average log success.
    quota=-np.log1p(-alpha)/size
    lo,hi=0.,1.
    while np.argmin(n+hi*fail)<len(n)-1 and fail[np.argmin(n+hi*fail)]>quota:
        hi*=2
    def floor(lam):
        # Beyond the truncation n alone lower bounds the expression.
        return min(len(n),np.min(n+lam*fail))-lam*quota
    for _ in range(52):
        lam=(lo+hi)/2
        if fail[np.argmin(n+lam*fail)]>quota:
            lo=lam
        else:
            hi=lam
    return int(np.floor(size*max(floor(lo),floor(hi))-.001))


def compare():
    print("r  scalar necessary / sufficient, joint simple / sharpened sufficient, ratio")
    for r in LEVELS:
        counts=mix(r)
        assert counts.sum()==r
        def vector(test):
            return np.array([enough(test,k,ALPHA/r) if m else 0 for k,m in zip(TYPES,counts)])
        lone=vector(separate)
        same=vector(joint)
        loose=vector(lambda k,n:joint(k,n,False))
        bound=sum(required(k,m) if m else 0 for k,m in zip(TYPES,counts))
        assert bound<=lone@counts
        print(r,bound,lone@counts,loose@counts,same@counts,round(same@counts/bound,4),
              "n",same,"scalar",lone,flush=True)
    alt=np.array([enough(joint,k,ALPHA*v/17) for k,v in zip(TYPES,(1,8,1))])
    print("follow-up 10",mix(10)@alt)


def sample(trials):
    rng=np.random.default_rng(973111)
    sets=[np.full((1,M),.125),np.linspace(.125,.375,12)[None,:],
          rng.uniform(.125,.375,size=(2048,M))]
    print("syndrome coverage",np.bincount(list(map(len,OPTIONS))))
    for prices in sets:
        code=choose(prices)
        sq=(GRID[code]-prices)**2/2
        print("examples",len(prices),"cost",sq.mean(),sq.max())
        for kind in TYPES:
            nominal=enough(joint,kind,ALPHA)
            p=prob(kind,GRID[code])
            for n in (nominal//2,nominal):
                count=0
                for i in range(0,trials,512):
                    ids=rng.integers(len(p),size=min(512,trials-i))
                    x=rng.binomial(n,p[ids])
                    fail=(decode(kind,n,x)!=code[ids]).any(1)
                    count+=int(fail.sum())
                print(kind,n,"errors",count,"/",trials,flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--trials",type=int,default=0)
    args=parser.parse_args()
    compare()
    if args.trials:
        sample(args.trials)
