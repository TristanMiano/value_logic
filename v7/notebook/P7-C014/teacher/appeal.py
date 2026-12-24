"""P7-C014. Can a buyer voluntarily design two reviews with similar prices
and opposite effects? Run python -B appeal.py OUT 2. One BLAS thread.
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import numpy as np

from regatta import generator,dump,interval
from vote import course,appointment,old_vote,replay,sample,FREQUENCY,PRIZE,K

N=96
AGES=[16,128]
TEST=32
AVERAGE=(.11,.30)
TOP=.01
SHOCK=.001


def repeat(rows):
    p=np.array([1.])
    for f in rows:
        x=np.dot(f,f)
        p=np.convolve(p,[1-x,x])
    return p


MASS=np.stack((repeat(np.full_like(FREQUENCY,1/12)),repeat(FREQUENCY)))
assert np.allclose(MASS.sum(1),1)
TAIL=MASS[:,::-1].cumsum(1)[:,::-1]
RULES=np.arange(1,K+1)


def branch(pilot,earn,law,rng,train):
    history=sample(rng,law,16)
    race=appointment(pilot,earn,history)[0]
    raw=int(np.sum(history[:,0::2]==history[:,1::2])>=16)
    if train:
        check=sample(rng,law,2)
        count=np.sum(check[:,0]==check[:,1])
        u=replay(race,sample(rng,law,64))/(K*64*PRIZE)
    else:
        count=-1
        u=(race*law).sum(axis=2).mean(axis=1)/PRIZE
    return count,raw,u[0],u[1]-u[0]


def selected(k,s,train):
    needed=AGES[-1] if train else TEST
    cases=[]
    # Disjoint blocks from vote.py and each other. Rejection uses only
    # the old regime and old receipts, never continuation data.
    segment=((k*2+s)*2+int(train))
    for z in range(10000):
        i=3000000+segment*10000+z
        label,base,prob=course(i)
        earn=PRIZE-base if s else base
        rng=generator(81,i)
        old=int(rng.integers(2))
        if old_vote(label,earn,prob[old],rng):
            continue
        row=[]
        for alarm in (0,1):
            regime=old^alarm
            a=branch(label,earn,prob[regime],generator(82,i),train)
            row.append([regime,*a])
        cases.append(row)
        if len(cases)==needed:
            return np.array(cases)
    raise RuntimeError("Too few pooled buyers")


def average(v,q):
    return ((1-q)*v[:,0]+q*v[:,1]).mean(axis=0)


def quote(data,q,bonus=0,force=None):
    # Data columns are regime, repeat count, raw cue, pooled net, net gap.
    gap=data[:,:,4]+bonus
    d=average(gap,q)
    keep=int(d>0)
    benefit=average((data[:,:,1,None]>=RULES)*gap[:,:,None],q)
    j=np.argmax(benefit) if force is None else force-1
    bid=max(0.,benefit[j]-keep*d)
    return keep,RULES[j],bid,min(1.,bid/TOP)


def case(data,test,q):
    yes,t,b,p=quote(data,q)
    fix,u,price,buy=quote(data,q,force=2)
    assert fix==yes
    tax=quote(data,q,-SHOCK)[2]
    subsidy=quote(data,q,SHOCK)[2]
    r=test[:,:,0].astype(int)
    gap=test[:,:,4]
    base=test[:,:,3]
    prob=TAIL[r,t]
    d=average(gap,q)
    gross=average((prob-yes)*gap,q)
    plain=average(base,q)+d*yes
    perfect=average(base+r*gap,q)
    raw=average(base+test[:,:,2]*gap,q)
    net=plain+p*gross-TOP*p*p/2
    fixed=plain+buy*average((TAIL[r,u]-yes)*gap,q)-TOP*buy*buy/2
    return [b,p,yes,p*(1-yes)*prob[:,1].mean(),p*yes*(1-prob[:,0]).mean(),
            subsidy-tax,net-fixed,t==3,net-plain,net,plain,raw,perfect,
            gross,price,buy,fixed,t,prob[:,1].mean(),(1-prob[:,0]).mean(),
            average(prob,q),p*average(prob,q)+(1-p)*yes,subsidy,tax,d,
            r[:,0].mean(),average(np.where(r==0,-gap,0.),q),
            average(np.where(r==1,gap,0.),q),average(r,q),p*p*TOP/2]


FIELDS=('price pay local overrule restore slope fixed_gap three free_gap net no_test '
        'raw regime gross fixed_price fixed_pay fixed threshold sens spec tested_local '
        'final_local subsidy tax gap old_local common_gain local_gain new_local cost')


def career(k):
    scores=[]
    choices=[]
    for sign in (0,1):
        history=selected(k,sign,True)
        test=selected(k,sign,False)
        y=np.array([[case(history[:n],test,q) for q in AVERAGE] for n in AGES])
        scores.append(y)
        choices.append(y[:,:,17].astype(int))
    return np.mean(scores,axis=0),np.array(choices)


def main(dest,jobs):
    dest.mkdir(parents=True,exist_ok=True)
    assert 1<=jobs<=3
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        s,c=map(np.stack,zip(*pool.map(career,range(N))))
    a,b=s[:,-1,0],s[:,-1,1]
    x=np.column_stack((b[:,0]-a[:,0],b[:,1]-a[:,1],b[:,2]-a[:,2],
                       a[:,3]-b[:,3],b[:,4]-a[:,4],a[:,5],b[:,5],
                       a[:,6],a[:,7],(a[:,8]+b[:,8])/2))
    bounds=[.0015,.15,.70,.45,.45,.00010,-.00070,.00040,.5,.0015]
    tests=[]
    for j,bound in enumerate(bounds):
        v=x[:,j]
        lo,hi=interval(v)
        ok=(lo>-bound and hi<bound if j<2 else hi<bound if j==6 else lo>bound)
        tests.append([j+1,v.mean(),lo,hi,bound,int(ok)])
        print(*tests[-1])
    dump(dest/'appeal.csv','age warning '+FIELDS,
         [[age,q,*rec] for age,body in zip(AGES,s.mean(0)) for q,rec in zip(AVERAGE,body)])
    dump(dest/'appeal_tests.csv','test mean lower upper margin pass',tests)
    dump(dest/'appeal_pairs.csv','pair '+' '.join('test'+str(i+1) for i in range(10)),
         [[i,*rec] for i,rec in enumerate(x)])
    dump(dest/'thresholds.csv','age warning '+' '.join('t'+str(i) for i in RULES),
         [[age,q,*np.bincount(c[:,:,i,j].ravel(),minlength=11)[1:]]
          for i,age in enumerate(AGES) for j,q in enumerate(AVERAGE)])


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]))
