"""Exact likelihood aggregation and price bounds for an observed service decision."""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np
from school import save

# Probability of an observation of each magnitude and either sign under Z=+1
# has denominator 300. The reverse experiment reflects all four signs.
NUM=(40,10,33,67)
DIRS=[(tuple(s if i==j else 0 for i in range(4)),n+s*9)
      for j,n in enumerate(NUM) for s in (-1,1)]


def update(data):
    new=defaultdict(int)
    for (i,j,k,l),p in data.items():
        for (x,y,z,w),weight in DIRS:
            new[i+x,j+y,k+z,l+w]+=weight*p
    return new


def curve(data,m):
    den=2*300**m
    hist=defaultdict(int)
    for (i,j,k,l),p in data.items():
        q=data[-i,-j,-k,-l]
        hist[F(p-q,p+q)]+=p+q
    assert sum(hist.values())==den
    assert all(hist[-z]==p for z,p in hist.items())
    whole=sum(float(z)**2*(p/den) for z,p in hist.items())
    # Take forced switches in decreasing order of posterior. A rebate larger
    # than .004 admits negative posteriors and is dominated by the reflected
    # cut. The last positive cut excludes zero by tie convention.
    mass=0
    joint=F(0)
    out=[]
    for z,w in sorted(hist.items(),reverse=True):
        if z<=0:
            break
        mass+=w
        joint+=z*w
        q=mass/den
        r=float(joint/den)
        assert q<=.5+1.e-13
        out.append((float(z),q,r*r/(q*(1-q))))
    return np.asarray(out).T,whole,len(hist)


def results():
    data={(0,0,0,0):1}
    for m in range(1,17):
        data=update(data)
        if m not in (1,2,4,8,16):
            continue
        (z,p,r),full,count=curve(data,m)
        for d in (.20,.15,.10,.05):
            value=.0018*d*d*r
            fee=.004-.018*d*z
            cash=fee*p
            ratio=cash/value
            low=(.004-.018*d)/(.0036*d*d)
            assert (ratio>low-1.e-10).all()
            smallest=ratio.argmin()
            best=(16*value-cash).argmax()
            yield dict(m=m,d=d,posteriors=count,limit=low,
                necessary=ratio[smallest],fee=fee[smallest],participate=p[smallest],
                useful=value[smallest],direct=.0018*d*d*full,
                max4=max(0.,(4*value-cash).max()),
                max16=max(0.,(16*value-cash).max()),
                max128=max(0.,(128*value-cash).max()),
                best16=fee[best] if (16*value-cash)[best]>0 else 0.)


if __name__=='__main__':
    save(Path(sys.argv[1])/'induce.csv',results())
