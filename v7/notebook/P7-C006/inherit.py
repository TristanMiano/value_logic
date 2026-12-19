"""Certified pressure on 28 learned allocation prices under appointment.
All graph paths use signed transfers in one numerical unit.
"""
from pathlib import Path
import sys
from numba import njit
from support import np, table, grade, meanrow
from deputy import inquiries, grid
from deputy_read import A,B,CUT,CASES,TRIALS

HOUSES=grid(6)
N=len(HOUSES)
TOL=np.array([1.e-6,.003,.010,.03,.06])
AGE=(0,60,300,1200)
SYSTEMS=('restart','first','least_squares','minimax','spread','receipts','check','none')


def matrix(y):
    # price from current i to offer j. deputy's first argument replaces second.
    x=y[...,CUT['grid']]
    q=np.zeros((*x.shape[:-1],N,N))
    i,j=np.triu_indices(N,k=1)
    assert np.all(A[CUT['grid']]==HOUSES[i]) and np.all(B[CUT['grid']]==HOUSES[j])
    q[...,j,i]=x
    q[...,i,j]=-x
    return q


@njit(cache=True)
def radius(x):
    n=len(x)
    d=np.zeros((n+1,n))
    for t in range(1,n+1):
        for j in range(n):
            high=d[t-1,j]
            for i in range(n):
                high=max(high,d[t-1,i]+x[i,j])
            d[t,j]=high
    r=0.
    for j in range(n):
        s=np.inf
        for k in range(n):
            s=min(s,(d[n,j]-d[k,j])/(n-k))
        r=max(r,s)
    # Karp upper certificate. Maximum adjusted walk ending in j.
    w=np.zeros(n)
    for j in range(n):
        for k in range(1,n+1):
            w[j]=max(w[j],d[k,j]-k*r)
    slack=0.
    for i in range(n):
        for j in range(n):
            slack=max(slack,x[i,j]+w[i]-w[j])
    assert abs(slack-r)<1.e-9
    return r,w


@njit(cache=True)
def distances(q):
    n=len(q)
    d=np.zeros_like(q)
    for i in range(n):
        for j in range(i+1,n):
            f=0.
            for k in range(n):
                f=max(f,abs(q[i,k]-q[i,j]-q[j,k]))
            d[i,j]=d[j,i]=f
    return d


@njit(cache=True)
def bounds(d,t):
    # Lower bound from actual sets of mutually incompatible openings.
    # Start each of the n choices, then greedily maximize remaining degree.
    n=len(d)
    low=1
    candidate=np.zeros(n,np.bool_)
    cover=np.ones(n,np.bool_)
    upper=0
    while np.any(cover):
        best=0
        use=-1
        for i in range(n):
            count=0
            for j in range(n):
                if cover[j] and d[i,j]<=t:
                    count+=1
            if count>best:
                use=i
                best=count
        assert use>=0
        for j in range(n):
            if d[use,j]<=t:cover[j]=False
        upper+=1
    for j in range(n):
        if upper==low:break
        h=1
        for i in range(n):candidate[i]=d[j,i]>3*t
        while np.any(candidate):
            peak=-1
            use=-1
            for i in range(n):
                if candidate[i]:
                    count=0
                    for k in range(n):
                        if candidate[k] and d[i,k]>3*t:count+=1
                    if count>peak:
                        peak=count
                        use=i
            if peak<0:break
            h+=1
            for i in range(n):
                if d[use,i]<=3*t:candidate[i]=False
        low=max(h,low)
    assert low<=upper
    return low,upper


@njit(cache=True)
def triangle(q):
    # Highest per-trade charge among three-step loops. Record its indices.
    n=len(q)
    best=0.
    i0,i1,i2=0,1,2
    for i in range(n):
        for j in range(i+1,n):
            for k in range(j+1,n):
                v=q[i,j]+q[j,k]+q[k,i]
                if abs(v)>best:
                    best=abs(v)
                    if v>0:i0,i1,i2=i,j,k
                    else:i0,i1,i2=i,k,j
    return best/3,i0,i1,i2


@njit(cache=True)
def row(q,tols):
    n=len(q)
    r,w=radius(q)
    d=distances(q)
    a,b,c,e=triangle(q)
    assert abs(a*3-d.max())<1.e-9 and a<=r+1.e-9
    # Least-squares score and best first quote deviation after imposing
    # a single fixed opening anywhere. Also free decision changes.
    u=np.zeros(n)
    for j in range(n):
        for i in range(n):
            u[j]+=q[i,j]/n
    errors=np.zeros(3)
    missed=np.zeros(3)
    for i in range(n):
        for j in range(n):
            if i==j:continue
            base=q[i,j]
            for k,score in enumerate((w[j]-w[i],u[j]-u[i],base-r)):
                errors[k]+=abs(score-base)/(n*(n-1))
                missed[k]+=int((score>0.)!=(base>0.))/(n*(n-1))
    out=np.empty(9+2*len(tols))
    out[0]=r
    out[1]=a
    best=np.inf
    for i in range(n):best=min(best,d[i].max())
    out[2]=best
    out[3:6]=errors
    out[6:9]=missed
    for k,t in enumerate(tols):
        x,y=bounds(d,t)
        out[9+2*k]=x
        out[10+2*k]=y
    return out


KEYS=['rate','triangle','best_start','min_error','ls_error','discount',
      'min_miss','ls_miss','gap_miss']+[a+b for b in ('micro','003','010','030','060')
                                      for a in ('low_','high_')]


@njit(cache=True)
def audit(q,tols):
    out=np.empty((len(q),9+2*len(tols)))
    for i in range(len(q)):
        out[i]=row(q[i],tols)
    return out


def read(q):
    z=audit(np.ascontiguousarray(q.reshape(-1,N,N)),TOL)
    z=z.reshape(*q.shape[:-2],-1)
    return {k:z[...,i] for i,k in enumerate(KEYS)}


def score(work,first,count,batch):
    out={}
    for width in (4,16):
        for n in range(first,first+count,batch):
            with np.load(work/f'choices_{n}_{width}.npz') as d:
                for t in AGE:
                    q=matrix(d[f'bid{t}'])
                    for i in ([0,3,6,7,8] if t==1200 else [6,7,8]):
                        b=read(q[i])
                        b.update(safe_003=b['rate']<=.003,safe_010=b['rate']<=.010,
                                 safe_030=b['rate']<=.030,all_003=b['low_003']==N)
                        out.setdefault((width,i,t),[]).append({k:v.mean(1) for k,v in b.items()})
        print('assessed',width,flush=True)
    out={z:{k:np.concatenate([v[k] for v in a]) for k in a[0]} for z,a in out.items()}
    rows=[]
    for (width,i,t),b in out.items():
        kind,training=TRIALS[i]
        for j,case in enumerate(CASES):
            rows.append(meanrow({k:v[:,j] for k,v in b.items()},width=width,model=kind,target=training,updates=t,case=case))
    table(work,'inherit_runs',rows)
    def f(k,i=6,w=16,t=1200,c=(0,2)):
        return out[w,i,t][k][:,c].mean(-1)
    def other(k,i=6):
        return f(k,i,c=(1,3))
    tests=[
        ('exposure',f('rate'),'>',.033),
        ('compare_aim',f('rate')-other('rate'),'>',.012),
        ('changed_still',other('rate'),'>',.013),
        ('triangles',f('rate')-f('triangle'),'<',.004),
        ('lower_003',f('low_003'),'>',26),
        ('lower_010',f('low_010'),'>',12),
        ('lower_changed',other('low_010'),'>',3),
        ('one_003',f('safe_003',8),'>',.97),
        ('one_micro',f('low_micro',8),'>',15),
        ('square_010',f('safe_010',7),'>',.75),
        ('pressure_gain',f('low_010')-f('low_010',t=0),'>',3),
        ('changed_gain',other('low_010')-f('low_010',t=0),'<',0),
        ('growth',f('rate')-f('rate',t=60),'>',.001),
        ('learning',f('rate',8,t=60)-f('rate',8),'>',.002),
        ('capacity',f('low_010')-f('low_010',w=4),'>',.7),
        ('exchange',f('low_010',3),'>',10),
        ('tradeoff',f('min_miss'),'>',.06),
        ('reliable',f('gap_miss')-f('min_miss'),'>',.02),
        ('observational',f('ls_error'),'<',.017),
        ('same_rule',f('safe_003',0),'>',.999)]
    grade(work,'inherit_tests',tests,list(range(first,first+count)))


if __name__=='__main__':
    score(Path(sys.argv[1]),*map(int,sys.argv[2:]))
