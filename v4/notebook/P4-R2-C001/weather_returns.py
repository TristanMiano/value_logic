"""Hold out old temperature classes while successor schools compare reports."""
import argparse
from collections import defaultdict
from pathlib import Path

import numpy as np

from station_data import MANIFEST,YEARS,digest_station
from weather_cadence import calendar


def load_windows(directory):
    cut=calendar(20200101)
    train,test=[],[]
    for station,expected in (l.split() for l in MANIFEST.read_text().splitlines()):
        assert digest_station(directory,station)[1]==expected
        days={}
        by_month=defaultdict(list)
        for year in YEARS:
            name=f"CRND0103-{year}-{station}.txt"
            for line in (directory/name).read_text().splitlines():
                row=line.split()
                d=int(row[1])
                month=d//100%100
                vals=np.array([float(row[i]) for i in (5,8,7)])
                if min(vals)<-900:
                    continue
                n=calendar(d)
                days[n]=(month,vals)
                if n<cut:
                    by_month[month].append(vals)
        bins=[3,4,9]
        cuts={mo:[np.quantile(np.array(vals)[:,j],np.arange(1,k)/k)
                    for j,k in enumerate(bins)] for mo,vals in by_month.items()}
        symbols={d:tuple(np.searchsorted(cuts[mo][j],v[j]) for j in range(3))
                 for d,(mo,v) in days.items()}
        for d in sorted(days):
            if d-1<cut<=d+4 or any(d+i not in symbols for i in range(-1,5)):
                continue
            sequence=[symbols[d+i] for i in range(-1,5)]
            (train if d<cut else test).append((station,sequence))
    return train,test


def arrays(records):
    return np.array([s for site,s in records],dtype=int)


def table(a,b,n,m):
    return np.bincount(n*m*0+m*a+b,minlength=n*m).reshape(n,m)/len(a)


def old_returns(data):
    old=data[:,:,2]//3
    joints=[table(old[:,1],old[:,1+l],3,3) for l in range(1,4)]
    return np.array([np.mean(np.diag(x)/x.sum(1)) for x in joints])


def markov_prediction(state,old,groups):
    n=int(state.max())+1
    joints=table(state[:,1],state[:,2],n,n)
    trans=np.divide(joints,joints.sum(1,keepdims=True),out=np.zeros_like(joints),
                    where=joints.sum(1,keepdims=True)>0)
    first=table(old[:,1],state[:,1],3,n)
    first/=first.sum(1,keepdims=True)
    return np.array([np.diag(first@np.linalg.matrix_power(trans,l)@groups).mean()
                     for l in range(1,4)])


def assess(training,testing,verbose=False):
    a=training[:,1,0]
    c=[table(a,training[:,1+i,1],3,4) for i in range(5)]
    base=c[1]
    inverse=np.linalg.pinv(base)
    operator=c[2]@inverse
    equal=np.eye(3)
    test=old_returns(testing)
    old=training[:,:,2]//3
    fine=training[:,:,2]
    # A six-state model records whether yesterday was in a lower old class.
    prev=np.concatenate((old[:,:1],old[:,:-1]),axis=1)
    trend=2*old+(old>prev)
    preds={
        "three equal unrelated modes":np.full(3,1/3),
        "two-lag value":np.array([np.trace(np.linalg.matrix_power(operator,i))/3 for i in range(1,4)]),
        "targeted lag":np.array([np.trace(c[1+i]@inverse)/3 for i in range(1,4)]),
        "synchronous reference":np.array([np.trace(c[i]@np.linalg.pinv(c[0]))/3 for i in range(1,4)]),
        "labeled three-state":markov_prediction(old,old,equal),
        "labeled nine-state":markov_prediction(fine,old,equal[np.arange(9)//3]),
        "labeled with trend":markov_prediction(trend,old,equal[np.arange(int(trend.max())+1)//2]),
        "labeled direct by lag":old_returns(training)
    }
    if verbose:
        print("singular values lag 0/1",np.linalg.svd(c[0],compute_uv=False),
              np.linalg.svd(c[1],compute_uv=False))
        print("held-out true uniformized returns",test)
        print("three-lag prediction total variation residual",
              np.sum(abs(operator@operator@base-c[3]))/2)
        for label,x in preds.items():
            print(label,x.round(5),"mean price regret per 1000",
                  round(500*np.mean((np.clip(x,0,1)-test)**2),3))
        z=old[:,1]
        ca=table(a,z,3,3)
        cb=table(training[:,1,1],z,4,3)
        ca/=ca.sum(0)
        cb/=cb.sum(0)
        for l in (1,2,3):
            zz=table(z,old[:,1+l],3,3)
            print("labeled conditional factorization residual lag",l,
                  np.sum(abs(c[l]-ca@zz@cb.T))/2)
    return preds["two-lag value"]-test,preds["targeted lag"]-test


def main(directory):
    training,testing=load_windows(directory)
    a,b=arrays(training),arrays(testing)
    print("eligible training / held-out windows",len(a),len(b))
    assess(a,b,True)
    names=[np.array([n for n,s in rows]) for rows in (training,testing)]
    impacts=[assess(a[names[0]!=s],b[names[1]!=s]) for s in sorted(set(names[0]))]
    impacts=np.array(impacts)
    print("leave-one-station-out signed errors at lag 3 (power,targeted)",
          np.min(impacts[:,:,2],axis=0),np.max(impacts[:,:,2],axis=0))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    main(parser.parse_args().directory)
