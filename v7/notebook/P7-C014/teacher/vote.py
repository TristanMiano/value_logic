"""Who wants the right to question their previous decision? P7-C014.
Run python -B vote.py OUT 2. Use one BLAS thread per worker.
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import numpy as np
from one import middle,reports,estimate,OFFERS
from regatta import generator,interval,dump

N,TEST = 96,8
AGES = [16,128,384]
K=10
PRIZE=100
FEE=3
OFFER=.02
CHOICES=OFFERS[4][0]
LEGAL=np.array([[b in group for b in range(4)] for group in CHOICES])
FREQUENCY=np.zeros((10,12))
for i in range(60):
    FREQUENCY[i//6,i//5]+=1/6
FREQUENCY=.85*FREQUENCY+.15/12
assert np.allclose(FREQUENCY.mean(axis=0),1/12)

# 0 and 1 in all vote arrays are pooled and local methods respectively.
# Contracts use "stay with old decision" and "switch to its rival" as
# the first two columns. Other columns contain absolute choice labels
# learned or dictated at the time of the new report.
CONTRACTS = {
    'free':([0,1],[]),
    'ordinary':([0,1],[2,3]),
    'binding':([0,1],[6,7]),
    'hostile':([0,1],[4]),
    'bind_hostile':([0,1],[8]),
    'raw':([0,1,5],[2,3]),
    'trial':([0,1],[2]),
    'reuse':([0,1],[3])
}


def course(i):
    ticks,rank = middle(i)
    pilot,order = list(reports(ticks,rank))[-1]
    q = generator(61,i)
    p = FREQUENCY[q.permutation(K)][:,q.permutation(12)]
    return pilot,rank[:,order[:4]]*20,np.stack((np.full_like(p,1/12),p))


def sample(rng,law,n):
    u=rng.random((K,n,1))
    return (u>np.cumsum(law,axis=1)[:,None,:-1]).sum(axis=-1)


def appointment(pilot,earn,draw):
    # Full boat outcomes are visible during practice. The legal menu
    # restricts final action only. All cash arithmetic is in cents.
    obs = np.eye(12,dtype=int)[draw].sum(axis=1)
    bybit = np.einsum('jt,tb,tr->jrb',obs,earn,np.eye(2,dtype=int)[pilot])
    pooled = np.broadcast_to(bybit.sum(axis=0),bybit.shape)
    grades = np.stack((pooled,bybit))
    grades = np.where(LEGAL[None,:,None,:],grades,-1)
    unseen = grades.sum(axis=2)
    bid = grades.max(axis=-1).sum(axis=2)-unseen.max(axis=-1)
    count=draw.shape[1]*np.array([[K],[1]])
    paid=bid>FEE*count
    acts=np.where(paid[:,:,None],grades.argmax(axis=-1)[:,:,pilot],
                  unseen.argmax(axis=-1)[:,:,None])
    net=earn[np.arange(12),acts]-FEE*paid[:,:,None]
    hostile=PRIZE-earn[np.arange(12),acts]-FEE*paid[:,:,None]
    return net,hostile,bid,count


def replay(cash,draw):
    return cash[:,np.arange(K)[:,None],draw].sum(axis=(1,2))


def old_vote(pilot,earn,law,rng):
    earlier = sample(rng,law,16)
    prior = appointment(pilot,earn,earlier)[0]
    s = replay(prior,sample(rng,law,64))
    return int(rng.integers(2)) if s[0]==s[1] else int(s[1]>s[0])


def signals(pilot,earn,law,rng,archive=True):
    record = sample(rng,law,16)
    race,other,bid,count = appointment(pilot,earn,record)
    audit = sample(rng,law,2)
    own = replay(race,audit)
    hostile = replay(other,audit)
    reuse = np.sum(audit[:,0]==audit[:,1])
    raw = np.sum(record[:,0::2]==record[:,1::2])
    cue = [int(own[1]>own[0]),int(reuse>=2),int(hostile[1]>hostile[0]),int(raw>=16)]
    if archive:
        return cue, replay(race,sample(rng,law,64))
    u = (race*law).sum(axis=2).mean(axis=1)/PRIZE
    h = estimate((2*bid+count)//(2*count),4)
    assert abs(h[0])<=1
    return cue,u,h


def archive(k,sign):
    prior=[]
    stream = generator(62,k,sign)
    for z in range(AGES[-1]):
        index=1000000+(k*2+sign)*AGES[-1]+z
        report,gains,prob = course(index)
        earnings = PRIZE-gains if sign else gains
        before=stream.integers(2)
        after=before^int(stream.random()<.25)
        vote=old_vote(report,earnings,prob[before],stream)
        info,settled=signals(report,earnings,prob[after],stream)
        prior.append([vote,*info,*settled])
    return np.array(prior,dtype=int)


def train(data):
    # Split policy fitting and fee evaluation.
    first,holdout=np.split(data,2)
    policy=np.zeros((2,4,2),dtype=int)
    pay=np.zeros((2,9))
    for old in (0,1):
        d=first[first[:,0]==old]
        for j in range(4):
            for signal in (0,1):
                y=d[d[:,j+1]==signal,-2:].sum(axis=0)
                policy[old,j,signal]=old if y[0]==y[1] else y.argmax()
        h=holdout[holdout[:,0]==old]
        if not len(h):
            continue
        act=actions(policy,h[:,0],h[:,1:5])
        pay[old]=h[:,-2:][np.arange(len(h))[:,None],act].mean(axis=0)/(K*64*PRIZE)
    return policy,pay


def actions(policy,old,cue):
    learned=policy[old[:,None],np.arange(4),cue]
    return np.column_stack((old,1-old,learned,cue[:,:3]))


def tests(k):
    rows=[]
    for j in range(TEST):
        report,earn,prob=course(2000000+TEST*k+j)
        for before in (0,1):
            previous=[old_vote(report,PRIZE-earn if s else earn,prob[before],
                               generator(63,k,j,before,s)) for s in (0,1)]
            for change in (0,1):
                for s in (0,1):
                    cue,u,h=signals(report,PRIZE-earn if s else earn,prob[before^change],
                                    generator(64,k,j,before,s),False)
                    rows.append([j,before,change,s,previous[s],*cue,*u,*h])
    return np.array(rows)


def buy(test,policy,pay):
    act=actions(policy,test[:,4].astype(int),test[:,5:9].astype(int))
    old=test[:,4].astype(int)
    pricing=pay[old]
    allresults=[]
    for name,(free,paid) in CONTRACTS.items():
        default=np.array(free)[pricing[:,free].argmax(axis=1)]
        i=np.arange(len(test))
        if paid:
            requested=np.array(paid)[pricing[:,paid].argmax(axis=1)]
        else:
            requested=default
        p=np.clip((pricing[i,requested]-pricing[i,default])/OFFER,0.,1.)
        initial=act[i,default]
        final=act[i,requested]
        a=(1-p)*initial+p*final
        net=(1-a)*test[:,9]+a*test[:,10]-p*p*OFFER/2
        flips=(1-p)*(initial!=old)+p*(final!=old)
        reversal=p*((initial==old)&(final!=old))
        missed=p*((initial!=old)&(final==old))
        # At a .02 price, strict positive interest would beat the fee.
        # Also record ties and the magnitude of spurious estimates.
        hpaid=a*(test[:,12]>2)
        tie=a*(test[:,12]==2)
        err=((1-a)*np.abs(test[:,11])+a*np.abs(test[:,12]))/100
        allresults.append(np.column_stack([
            net,p,(p*p)*OFFER/2,a,flips,reversal,missed,hpaid,tie,err,
            requested,p*(requested==2),p*(requested==3),p*(initial==old),
            p*(final!=old),p*(initial!=final)]))
    return np.stack(allresults,axis=1)


def career(k):
    test=tests(k)
    indexes=test[:,1:4].astype(int)
    old=test[:,4].astype(int)
    i=np.arange(len(test))
    payoff=test[:,9:11]
    controls=np.column_stack([old,payoff,payoff[i,old],payoff.max(axis=1),
                              test[:,11:13], test[:,12]>2, test[:,12]==2,
                              test[:,5:9]])
    examples=[archive(k,sign) for sign in (0,1)]
    rows=[]
    for age in AGES:
        a,b=[buy(test[s::2],*train(examples[s][:age])) for s in (0,1)]
        both=np.minimum(a[:,:,1],b[:,:,1])
        shared=(a[:,:,10]==b[:,:,10])*both
        joint=np.stack((both,shared),axis=-1)
        joined=np.concatenate(((a+b)*.5,joint),axis=-1)
        rows.append(joined.reshape(TEST,2,2,*joined.shape[1:]).mean(axis=0))
    assert np.array_equal(indexes[:8],np.array(list(np.ndindex(2,2,2))))
    return np.array(rows),controls.reshape(TEST,2,2,2,-1).mean(axis=(0,3))


def summary(scores,controls):
    # scores axes career, age, old regime, switch, offer, variable.
    idx={a:j for j,a in enumerate(CONTRACTS)}
    last=scores[:,-1].mean(axis=1)
    always=controls.mean(axis=1)[:,:,3]@np.array([.75,.25])
    x,y=controls[:,0,0],controls[:,1,1]  # common after
    c,d=controls[:,1,0],controls[:,0,1]  # local after
    ordinary=last[:,:,idx['ordinary']]
    final=.75*last[:,0]+.25*last[:,1]
    first=scores[:,0].mean(axis=1)
    initial=.75*first[:,0]+.25*first[:,1]
    table = np.stack((
        (x[:,1]-x[:,2]+y[:,1]-y[:,2])*.5,
        (c[:,2]-c[:,1]+d[:,2]-d[:,1])*.5,
        final[:,idx['ordinary'],0]-always,
        final[:,idx['ordinary'],0]-final[:,idx['free'],0],
        ordinary[:,1,4]-ordinary[:,0,4],
        ordinary[:,1,5],
        final[:,idx['ordinary'],-1],
        final[:,idx['hostile'],1]-final[:,idx['bind_hostile'],1],
        final[:,idx['ordinary'],1]-final[:,idx['raw'],1],
        final[:,idx['ordinary'],0]-initial[:,idx['ordinary'],0]
    ),axis=1)
    return table


def main(folder,jobs):
    folder.mkdir(parents=True,exist_ok=True)
    assert 1<=jobs<=3
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        scores,control=map(np.stack,zip(*pool.map(career,range(N))))
    measures=summary(scores,control)
    cuts=[.005,.050,.003,.002,.20,.15,.20,.15,.20,.004]
    tests=[]
    for j,bound in enumerate(cuts):
        z=measures[:,j]
        lo,hi=interval(z)
        tests.append([j+1,z.mean(),lo,hi,bound,int(lo>bound)])
        print(*tests[-1])
    dump(folder/'vote_tests.csv','test mean lower upper margin pass',tests)
    dump(folder/'careers.csv','career '+' '.join('test'+str(i+1) for i in range(len(cuts))),
         [[i,*v] for i,v in enumerate(measures)])
    dump(folder/'votes.csv','age previous change contract net pay fee local switch overrule restore false tie err self reuse back paid_flip changed both same',
         [[age,p,c,plan,*item[:10],*item[11:]] for age,body in zip(AGES,scores.mean(axis=0))
          for p,block in enumerate(body) for c,group in enumerate(block)
          for plan,item in zip(CONTRACTS,group)])
    dump(folder/'conditions.csv','previous change old_local pooled separate keep hindsight h_common h_local false tie self reuse hostile raw',
         [[p,c,*x] for p,block in enumerate(control.mean(axis=0)) for c,x in enumerate(block)])


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]))
