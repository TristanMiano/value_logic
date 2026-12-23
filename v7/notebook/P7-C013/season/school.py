"""P7-C013. Unpaid and paid evidence for hiring a teacher.
Run python school.py DEST [WORKERS].
"""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sys
import csv
from itertools import product
import numpy as np
from scipy.stats import beta, t
from college import g, V0, V1, HALF

ART=32768
FEE=.00022
THRESH=(V1+V0)/2
CLASSES=np.arange(ART)
BASE=(1-np.bitwise_count(CLASSES).astype(float)/8)**3
u,v,w=np.indices((16,)*3).reshape(3,-1)
IS=(w==(g(u)^g(v)^v))
STATE=np.array([16**-12,1/256])


def signs(x):
    # Character of the parity mask, f(15)=0 for complement symmetry.
    a=np.bincount(x,minlength=ART).astype(float)
    for i in range(15):
        b=a.reshape(-1,2,1<<i)
        u,v=b[:,0],b[:,1]
        q=u-v
        u+=v
        v[:]=q
    return a/len(x)


def idx(history):
    x,y,z=history
    return 256*x+16*y+z


def sample(rng,types):
    a,b,c=rng.integers(16,size=(3,len(types)),dtype=np.int32)
    return a,b,np.where(types,g(a)^g(b)^b,c)


def mask(coding,h):
    x,y,z=h
    return coding[x]^coding[y]^coding[z]


def choose(rng,vec):
    return int(rng.choice(np.flatnonzero(vec==np.max(vec))))


def cov(x,y):
    return signs(x^y)-signs(x)*signs(y)


def priced(x,hits):
    if not hits.any():
        return np.zeros(ART)
    return (1.2*hits.mean())*(signs(x[hits])-signs(x))


def outcomes(rng,n,code,truth):
    kind=rng.integers(2,size=n)
    x,y=[mask(code,sample(rng,kind)) for _ in range(2)]
    agreed=choose(rng,cov(x,y))
    shuffled=choose(rng,cov(x,rng.permutation(y)))
    premised=HALF/2*(signs(x)-BASE)
    aware=choose(rng,abs(premised))

    clients=rng.integers(2,size=n)
    spread=sample(rng,clients)
    h=mask(code,spread)
    hit=rng.random(n)<STATE[clients]
    private=priced(h,hit)
    direct=choose(rng,abs(private))
    mp=n//2
    split=choose(rng,abs(priced(h[:mp],hit[:mp])))
    fresh=priced(h[mp:],hit[mp:])
    own=int(code[0]) or ART-1
    line=int(code[[0,4,8,12]].sum())
    if code[[0,4,8,12]].min()==0:
        line^=ART-1
    assert np.isclose(abs(truth[own]),HALF*15/2048)
    assert np.isclose(abs(truth[line]),HALF*3/32)
    raw=idx(spread)
    weight=np.bincount(raw,minlength=4096)
    count=np.bincount(raw[hit],minlength=4096)
    choose_raw=(2.4*count>THRESH*weight)
    cash=.5*HALF*(choose_raw[IS].mean()-choose_raw.mean())
    rows={}
    for label,key,bid in (('agreement',agreed,private),('shuffled',shuffled,private),
                          ('independence',aware,premised),('income',direct,private),
                          ('split',split,fresh),('line',line,private),('job',own,private)):
        sign=np.sign(bid[key])
        hire=abs(bid[key])>FEE
        value=truth[key]
        perfect=abs(value)
        top=np.isclose(perfect,HALF*3/32,atol=1.e-12,rtol=0)
        pay=hire*(value*sign-FEE)
        rows[label]=[key,top,hire,sign*value>0,abs(bid[key]),pay,max(0.,perfect-FEE),cash,hit.sum()]
    return rows


def district(job):
    district,n=job
    rg=np.random.default_rng([713555,district,n])
    code=(1<<rg.permutation(16))&(ART-1)
    truth=HALF/4*(signs(mask(code,(u[IS],v[IS],w[IS])))-BASE)
    assert np.isclose(abs(truth).max(),HALF*3/32)
    out=[]
    records=[outcomes(np.random.default_rng([713555,district,n,j+1]),n,code,truth)
             for j in range(2)]
    for rule in records[0]:
        a,b=[r[rule] for r in records]
        metrics=[(x+y)/2 for x,y in zip(np.array(a[1:],float),np.array(b[1:],float))]
        out.append([n,district,rule,a[0],b[0],int(a[1] and b[1]),
                    int(a[1] and b[1] and (a[0]==b[0])),int(a[5]>0 and b[5]>0),*metrics])
    return out


def write(file,header,rows):
    with file.open('w',encoding='utf8',newline='') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(header)
        wr.writerows(rows)


def summary(dest,rows):
    head='n district rule first second both same positive top hire direction estimate net ideal raw hits'.split()
    data=np.array(rows,dtype=object)
    write(dest/'district.csv',head,rows)
    result=[]
    vec={}
    for n,rule in product((512,8192,65536),dict.fromkeys(data[:,2])):
        z=data[(data[:,0]==n)&(data[:,2]==rule),5:].astype(float)
        vec[n,rule]=z
        result.append([n,rule,*z.mean(0)])
    write(dest/'summary.csv',['n','rule']+head[5:],result)
    panel=lambda s:vec[65536,s]
    normal=panel('agreement')
    shuf=panel('shuffled')
    a=.05/20
    tests=[]
    for x,m,side,binary in [
         (normal[:,0],.90,1,1),(normal[:,1],.20,-1,1),(normal[:,2],.65,1,1),
         (normal[:,7],.00010,1,0),(normal[:,7]-panel('income')[:,7],.00008,1,0),
         (panel('job')[:,7],0,-1,0),(shuf[:,0],.10,-1,1),
         (vec[512,'agreement'][:,0],.30,-1,1),(vec[8192,'independence'][:,7],.00015,1,0),
         (normal[:,7]-normal[:,9],0,1,0)]:
        n=len(x)
        assert n==256
        s=x.sum()
        if binary:
            lo,hi=(0 if s==0 else beta.ppf(a,s,n-s+1)),(1 if s==n else beta.isf(a,s+1,n-s))
        else:
            delta=t.isf(a,n-1)*x.std(ddof=1)/n**.5
            lo,hi=x.mean()-delta,x.mean()+delta
        tests.append([len(tests)+1,x.mean(),lo,hi,side,m,int(lo>m if side==1 else hi<m)])
        print(*tests[-1])
    write(dest/'tests.csv','i estimate low high direction margin pass'.split(),tests)


if __name__=='__main__':
    dest=Path(sys.argv[1])
    dest.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[2]) if len(sys.argv)>2 else 6) as pool:
        jobs=product(range(256),(512,8192,65536))
        rows=[row for r in pool.map(district,jobs,chunksize=2) for row in r]
    summary(dest,rows)
