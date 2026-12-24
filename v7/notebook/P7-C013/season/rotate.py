"""Learning three compatible daily teaching objectives. python rotate.py DEST 6"""
import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import numpy as np
from scipy.stats import beta,t

N=512
TS=(1,2,4,6,8,16)
COST=.00022/(1.2*(16**-2-16**-12))


def triple(a,b):
    x=a^b
    return b^((x<<1)&42)^(((x>>1)&21)*3)


class Lessons:
    def __init__(self,m):
        self.rows={0:1,m:1<<m}
        self.size=m
        self.need=3*m-(m.bit_length()-1)
        self.full=None
        self.first=None
        self.first_at=0

    def update(self,a,b,c):
        m=self.size
        x=(1<<a)+(1<<(b+m))+(1<<(c+2*m))
        while x:
            j=x.bit_length()-1
            if j not in self.rows:
                self.rows[j]=x
                break
            x ^= self.rows[j]

    def propose(self,step):
        if len(self.rows)!=self.need:
            self.full=None
        elif self.full is None:
            r=self.rows
            sol=[]
            for free in range(self.size*3):
                if free in r:continue
                z=1<<free
                for j,x in sorted(r.items()):
                    z |= ((z&x).bit_count()%2)<<j
                sol.append(z)
            self.full=sol
            if self.first is None:
                self.first=sol
                self.first_at=step


def evaluate(q,m,names):
    if q is None:return 0,0,0.
    a,b=np.indices((m,m))
    c=triple(a,b)
    true=True
    gain=None
    for item in q:
        x,y,z=np.array([(item>>j)&1 for j in range(3*m)],dtype=np.int8).reshape(3,m)[:,names]
        buy=1-(x[a]^y[b]^z[c])
        if not buy.all():true=False
        if gain is None:
            free=(1+(1-2*x.mean())*(1-2*y.mean())*(1-2*z.mean()))/2
            gain=.5*(buy.mean()-free)-COST
    if true:
        assert np.isclose(gain,.25-COST)
    return 1,int(true),gain


def cache(m,rows,cycle):
    if cycle:rows=np.concatenate([np.roll(rows,i,axis=1) for i in range(3)])
    a,b,c=np.unique(rows,axis=0).T
    return .5*((c==triple(a,b)).sum()/m**2-len(a)/m**3)


def district(job):
    k,j=job
    m=1<<k
    rng=np.random.default_rng([713574,k,j])
    names=rng.permutation(m)
    n=0
    points=[]
    for h in TS:
        new=2*h*m**3
        n+=rng.binomial(new-(2*TS[TS.index(h)-1]*m**3 if h!=1 else 0),(m**-2+m**-12)/2)
        points.append(n)
    old,other,random=rng.integers(m,size=(3,n))
    flag=rng.random(n)
    natural=rng.random(n)<1/(1+m**10)
    out=[]
    for noise in (0,.005):
        last=np.where(natural|(flag<noise),random,triple(old,other))
        actual=np.column_stack((old,other,last))
        jobs=names[actual].tolist()
        for cycle in (False,True):
            f=Lessons(m)
            begin=0
            for h,limit in zip(TS,points):
                for i in range(begin,limit):
                    if len(f.rows)>f.need: break
                    a,b,c=jobs[i]
                    f.update(a,b,c)
                    if cycle:
                        f.update(b,c,a)
                        f.update(c,a,b)
                    f.propose(i+1)
                begin=limit
                out.append([k,j,noise,int(cycle),h,limit,*evaluate(f.full,m,names),
                            f.first_at,*evaluate(f.first,m,names),cache(m,actual[:limit],cycle)])
    return out


def write(file,header,rows):
    with file.open('w',encoding='utf8',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(header)
        out.writerows(rows)


def main(dest,workers):
    dest.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        results=pool.map(district,product((4,6),range(N)),chunksize=4)
        rows=[row for group in results for row in group]
    header='k j noise cyclic t hits fitted exact gain first_at retained valid income table'.split()
    write(dest/'study.csv',header,rows)
    data=np.array(rows)
    vec={}
    means=[]
    for k,z,r,h in product((4,6),(0,.005),(0,1),TS):
        a=data[(data[:,0]==k)&(data[:,2]==z)&(data[:,3]==r)&(data[:,4]==h)]
        assert np.array_equal(a[:,1],np.arange(N))
        vec[k,z,r,h]=a
        means.append([k,z,r,h,*a[:,5:].mean(0)])
    write(dest/'means.csv',['k','noise','cyclic','t']+header[5:],means)
    x,y,b=vec[4,0,1,6],vec[6,0,1,6],vec[6,0,0,6]
    u,w,v=vec[4,0,1,16],vec[4,.005,1,16],vec[6,.005,1,16]
    tests=[]
    for a,margin,d,rate in [(x[:,7],.94,1,1),(y[:,7],.94,1,1),(b[:,7],.8,-1,1),
                  (y[:,7]-b[:,7],.20,1,0),(y[:,8]-y[:,13],.05,1,0),
                  (u[:,13]-u[:,8],.15,1,0),(v[:,7],.10,-1,1),(v[:,12]-v[:,8],.035,1,0),
                  (w[:,11],.50,1,1),(v[:,10]-v[:,11],.10,1,1)]:
        s=int(a.sum())
        p=.05/20
        if rate:
            lo=0 if s==0 else beta.ppf(p,s,N-s+1)
            hi=1 if s==N else beta.isf(p,s+1,N-s)
        else:
            delta=t.isf(p,N-1)*a.std(ddof=1)/N**.5
            lo,hi=a.mean()-delta,a.mean()+delta
        tests.append([len(tests)+1,a.mean(),lo,hi,margin,d,int(lo>margin if d==1 else hi<margin)])
        print(*tests[-1])
    write(dest/'tests.csv','i estimate low high margin direction pass'.split(),tests)


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]))
