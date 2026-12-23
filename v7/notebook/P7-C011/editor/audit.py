"""Compare the simulation to exact local enumeration and direct daily iteration."""
from pathlib import Path
import csv
import sys
import numpy as np
from numba import njit
from verify import one, require
from court import rates, finite, N
from island import stats, tests, grade
from permit import tests as permit_tests


def lookup():
    # Encode the other seat's decoder in the top two bits of this local record.
    table=np.empty((2,4096,4),np.int32)
    for e in (0,1):
        for i in range(4096):
            g=((i&1023)<<(10*e))+((i>>10)<<(10*(1-e)))
            a,p=one(g,e)
            worker=sum((0,2,0,1)[(i>>(2+2*j))&3] for j in range(4))
            table[e,i]=a,p,worker,0
    return table


@njit
def sweep(table):
    err=0.
    n=0
    for g in range(N):
        for gate in range(1,4):
            half=3+340*gate
            m=g&(half+(half<<10))
            a,p,v,_=table[0,m&4095]
            d,q,z,_=table[1,(m>>10)+((m&3)<<10)]
            ac,dc,pc,qc,vc,zc=rates(g,gate)
            if a!=ac or d!=dc or p!=pc or q!=qc or v!=vc or z!=zc:
                raise ValueError("local mismatch")
            x=.5
            days=0.
            for _ in range(64):
                days+=x
                x=x*(8-p)/8+(1-x)*q/8
            days/=64
            cost=(days*a+(1-days)*d)/24
            editors=(days*p+(1-days)*q)/8
            workers=(days*v+(1-days)*z)/8
            actual,edit,hire=stats(g,64,gate)
            err=max(err,abs(cost-actual),abs(edit-editors),abs(hire-workers),
                    abs(finite(g,64,gate)-cost),abs(finite(g,1,gate)-(a+d)/48))
            if gate==3 and cost<.17:
                if g!=248589 and g!=799986 and cost<=(1/6+1e-12):
                    raise ValueError("unexpected optimum")
                n+=int(cost<=(1/6+1e-12))
    return err,n


def results(src,observed,evidence,make_tests):
    series={}
    with (src/(observed+'.csv')).open(encoding='utf8') as f:
        for line in csv.DictReader(f):
            arm=series.setdefault(line['arm'],{})
            for field,value in line.items():
                if field!='arm':
                    arm.setdefault(field,[]).append(float(value))
    for arm in series.values():
        for name in arm:
            arm[name]=np.array(arm[name],dtype=(bool if name in ('majority','major') else float))
        require(len(np.unique(arm['key']))==128)
        require(np.all(arm['key']==next(iter(series.values()))['key']))
    with (src/(evidence+'.csv')).open(encoding='utf8') as f:
        saved=list(csv.DictReader(f))
    rebuilt=grade(make_tests(series))
    require(len(saved)==len(rebuilt))
    for x,y in zip(saved,rebuilt):
        for key in x:
            if key in ('test','method'):
                require(x[key]==y[key])
            else:
                require(abs(float(x[key])-float(y[key]))<1e-8)
    print(len(rebuilt),"bounds reproduced from",observed)


if __name__=="__main__":
    src=Path(sys.argv[1])
    err,n=sweep(lookup())
    require(err<1e-12 and n==2)
    print(3*N,"gate/program pairs checked, largest absolute discrepancy",err)
    results(src,'worlds','bounds',tests)
    results(src,'buyers','permit_tests',permit_tests)
