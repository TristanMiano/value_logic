"""Buy a rule for one's successors. Rollouts with common opportunities.
All policy comparisons are on balances, not foreknowledge of others' goals.
"""
from market import np, HOUSES, CASES, TRIALS, matrix, N, prices, meanrow, table, grade
from inherit import njit,radius
from pathlib import Path
import sys

NAMES=('restart','delegate','least','safety','ledger','first_only','retire','minimax')
K=len(NAMES)
TOLLS=.003
TERM=(1,8,64,256)
YEARS=('posted','level','floating','mixed')
UPFRONT=.01
JUDGES=['relative','ownership','process','constituents','average']
# The five authorities see comparisons of successors, gains from the opening,
# each local surplus, client votes on total outcomes or mean returns.


def agendas(seed,count,episodes):
    g=np.random.default_rng([716337,seed])
    starts=g.integers(N,size=(count,episodes))
    offers=g.integers(N,size=(count,episodes,TERM[-1]))
    rates=g.uniform(-.10,.10,(count,episodes,TERM[-1],3))@HOUSES.T
    return starts,offers,rates


@njit(cache=True)
def install(q):
    u=np.zeros(N)
    for j in range(N):
        for i in range(N):u[j]+=q[i,j]/N
    r,w=radius(q)
    return u,r,w


@njit(cache=True)
def simulate(q,u,r,w,market,start,offer,rates,field,toll,terms):
    b=len(start)
    ends=np.empty((len(terms),b,K),np.int64)
    cost=np.empty_like(ends,dtype=np.float64)
    flow=np.empty_like(cost)
    counts=np.empty_like(cost)
    for e in range(b):
        initial=start[e]
        for k in range(K):
            loc=initial
            cash=0.
            gain=0.
            count=0
            ledger=np.full(N,np.inf)
            ledger[loc]=0.
            offset=0
            for t in range(len(offer[e])):
                j=offer[e,t]
                charge=toll
                if market==0:charge+=field[j]-field[loc]
                if market==2:charge+=rates[e,t,j]-rates[e,t,loc]
                now=q[loc,j]
                bid=now
                if k==1:bid=q[initial,j]-q[initial,loc]
                if k==2:bid=u[j]-u[loc]
                if k==3:bid=now-r
                if k==4:bid=min(now,ledger[j]-cash)
                if k==5 and count>0:bid=-np.inf
                if k==6:bid=-np.inf
                if k==7:bid=w[j]-w[loc]
                if bid>charge:
                    count+=1
                    gain+=now-charge
                    loc=j
                    cash+=charge
                    if k==4:
                        assert cash<ledger[j]
                        ledger[j]=cash
                if t+1==terms[offset]:
                    ends[offset,e,k]=loc
                    cost[offset,e,k]=cash
                    flow[offset,e,k]=gain
                    counts[offset,e,k]=count
                    offset+=1
    return ends,cost,flow,counts


def judgments(q,persons,start,end,cost,surplus):
    # ...t e i is the current default, j is the challenger
    ledgers=cost.mean(-2)
    difference=ledgers[..., :,None]-ledgers[...,None,:]
    paired=q[end[..., :,None],end[...,None,:]].mean(-3)+difference
    anchor=q[start[:,None],end].mean(-2)-ledgers
    flows=surplus.mean(-2)
    def gaps(v):return v[...,None,:]-v[...,:,None]
    owners=(persons[:,end]-persons[:,None,start,None]).mean(-2)-ledgers
    direct=np.stack((paired,gaps(anchor),gaps(flows),np.median(gaps(owners),axis=0),
                     gaps(owners.mean(0))),axis=1)
    assert np.max(abs(direct+direct.swapaxes(-1,-2)))<1.e-8
    return direct,owners,anchor,flows


def advice(x,charge=UPFRONT):
    # Choose the best pairwise improvement on the *current* institution.
    # That does not require transitivity among alternatives.
    fee=np.full(K,charge)
    fee[0]=0.
    net=x-fee[None,:]+fee[:,None]
    gain=net[...,0,:]
    choice=np.argmax(gain,axis=-1)
    favor=net>1.e-10
    cycle=((favor.astype(float)@favor)>0)&favor.swapaxes(-1,-2)
    top=~favor.any(-1)
    return gain,choice,cycle.any((-1,-2)),top.any(-1),net


def selected(v,choice):
    return np.take_along_axis(v,choice[...,None],axis=-1)[...,0]


def enterprise(q,person,agenda,market):
    # Cases share simulated opportunities. First and second halves independent.
    start,offer,rates=agenda
    n=len(start)//2
    cost_price=person.mean(0)
    end,cost,flow,count=simulate(q,*install(q),market,start,offer,rates,cost_price,TOLLS,np.array(TERM))
    sets=[]
    for s in (slice(0,n),slice(n,None)):
        diff,owners,anchor,flows=judgments(q,person,start[s],end[:,s],cost[:,s],flow[:,s])
        sets.append((diff,owners,anchor,flows))
    return sets,(count[:,n:].mean(1),cost[:,n:].mean(1))


def union(a,b):
    # Constituents vote on ex ante gains over both markets.
    avg=[]
    for x,y in zip(a[0],b[0]):
        m=tuple((u+v)/2 for u,v in zip(x,y))
        owners=m[1]
        m[0][:,3]=np.median(owners[...,None,:]-owners[..., :,None],axis=0)
        avg.append(m)
    return avg,tuple((x+y)/2 for x,y in zip(a[1],b[1]))


def evaluate_data(data,charge=UPFRONT):
    (train,held),(moves,paid)=data
    points,choice,cycle,winner,margin=advice(train[0],charge)
    gains,best,_,_,net=advice(held[0],charge)
    # Re-use selected contract. Held offer schedules never entered its selection.
    net_return=selected(gains,choice)
    panel=dict(pre_pay=points.max(-1),buy=choice!=0,stable=choice==best,
               future=net_return,benefit=net_return>1.e-10,harm=net_return< -1.e-10,
               regret=gains.max(-1)-net_return,cycle=cycle,winner=winner,
               relative_chosen=selected(gains,choice[:,:1]),
               client_return=selected(np.broadcast_to(gains[:,3:4],gains.shape),choice),
               account_return=selected(np.broadcast_to(gains[:,1:2],gains.shape),choice),
               rolling_return=selected(np.broadcast_to(gains[:,2:3],gains.shape),choice))
    # Distinguish default superiority from endorsement after reassignment
    # allowing all alternatives, including the original for free.
    row=np.take_along_axis(net,choice[...,None,None],axis=-2)[...,0,:]
    # Multiple contenders with significant margins, and individual endorsement.
    strong=margin>.001
    panel['cycle_001']=((strong.astype(float)@strong>0)&strong.swapaxes(-1,-2)).any((-1,-2))
    panel['challenged']=row.max(-1)>1.e-10
    panel['back']=row[...,0]>1.e-10
    panel['agree_relative']=choice==choice[:,:1]
    for j,k in enumerate(NAMES):
        panel[k]=choice==j
        panel['gain_'+k]=gains[...,j]
    laws=dict(trades=moves,payments=paid,relative=gains[:,0],
              average=held[1].mean(0),ownership=held[2],process=held[3],
              harm=(held[1]<0).mean(0),clients=gains[:,3])
    return panel,laws


def evaluate(q,person,agenda,charge=UPFRONT):
    systems=[enterprise(q,person,agenda,i) for i in range(3)]
    systems.append(union(systems[0],systems[2]))
    return [evaluate_data(d,charge) for d in systems]


def rollout(f,seed,indices=(6,7,8,0),cases=(0,2,1,3),episodes=192):
    p=f['world']@HOUSES.T
    d=matrix(f['bid1200'])
    tests=agendas(seed,len(p),episodes)
    out={}
    for i in indices:
        for c in cases:
            folders=[]
            for row in range(len(p)):
                agenda=[t[row] for t in tests]
                reps=[evaluate(q,p[row,c],agenda) for q in d[i,row,:,c]]
                fields=[]
                for family in [0,1]:
                    fields.append({k:np.asarray([[a[family][k] for a in v] for v in reps]).mean(0)
                                   for k in reps[0][0][family]})
                folders.append(fields)
            for family in [0,1]:
                out[i,c,family]={k:np.stack([z[family][k] for z in folders]) for k in folders[0][family]}
    return out


def score(work,first,count,batch):
    data=[]
    for n in range(first,first+count,batch):
        with np.load(work/f'choices_{n}_16.npz') as d:
            data.append(rollout(d,n))
        if (n-first)%(3*batch)==0:print(n,flush=True)
    values={key:{k:np.concatenate([d[key][k] for d in data]) for k in data[0][key]} for key in data[0]}
    for family,name in enumerate(['votes','contracts']):
        rows=[]
        for (i,c,k),bundle in values.items():
            if k!=family:continue
            for m,market in enumerate(YEARS):
                for t,h in enumerate(TERM):
                    for j,judge in enumerate([JUDGES,NAMES][family]):
                        rows.append(meanrow({key:a[:,m,t,j] for key,a in bundle.items()},
                              model=TRIALS[i][0],target=TRIALS[i][1],case=CASES[c],
                              authority=judge,years=h,market=market))
        table(work,'deeds_'+name,rows)
    def x(j,k,market=0,trial=6,slots=(0,2),h=-1,family=0):
        return np.stack([values[trial,c,family][k][:,market,h,j] for c in slots]).mean(0)
    tests=[
        ('voluntary',x(0,'buy'),'>',.9),
        ('gains',x(0,'future'),'>',.18),
        ('short',x(0,'buy',h=1),'<',.6),
        ('timing',x(0,'buy',h=2),'>',.8),
        ('competence',x(3,'future'),'>',.18),
        ('agents_agree',x(0,'client_return'),'>',.18),
        ('all_retain',x(2,'buy'),'<',.10),
        ('missed',x(0,'rolling_return'),'<',-.55),
        ('ownership',x(1,'delegate'),'>',.8),
        ('disagreement',x(1,'agree_relative'),'<',.30),
        ('procedural',x(0,'cycle'),'>',.10),
        ('level',x(0,'buy',1),'<',.15),
        ('overfit',x(0,'harm',2),'>',.05),
        ('adaptability',x(1,'gain_delegate',2),'<',-.06),
        ('flexible',x(0,'gain_ledger',3),'>',.05),
        ('viable',x(0,'ledger',3),'>',.12),
        ('multiple',x(0,'future',3),'>',.04),
        ('specific',x(0,'buy',slots=(1,3)),'<',.60),
        ('scalar',x(0,'cycle',trial=0),'<',.01),
        ('one_client',x(0,'buy',trial=8),'<',.10),
        ('no_extra',x(0,'gain_retire',h=0),'<',0),
        ('toll',x(4,'retire'),'>',.95)]
    grade(work,'deeds_tests',tests,list(range(first,first+count)))


if __name__=='__main__':
    score(Path(sys.argv[1]),*map(int,sys.argv[2:]))
