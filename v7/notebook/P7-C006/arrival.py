"""When holding the opening fixed matters. Exact delegation vs no changes."""
from support import meanrow,table,grade,np
from inherit import matrix,HOUSES,N,TRIALS,CASES
from deeds import TOLLS,TERM,UPFRONT
from minority_fit import profiles
from pathlib import Path
import sys

# One rule keeps the allocation. The other adopts the opening
# as a permanent reference for any number of subsequent offers.
def value(q,h,toll=TOLLS,steps=TERM,fee=UPFRONT):
    # n agents, n_0 starts, i existing assignment, j target
    # utility condition q(start,j)-q(start,i) > change H + toll
    a=q-h[:,None,:]
    adj=(a[:,:,None,:]-a[:,:,:,None]>toll)/N
    moves=adj.sum(-1)
    trans=adj+np.eye(N)*(1-moves[...,None])
    law=np.broadcast_to(np.eye(N),a.shape).copy()
    weights=np.zeros(a.shape[:2])
    out=[]
    t=0
    for step in steps:
        # Accumulate expected number of trades across 1, 8, 64, 256 offers.
        rem=step-t
        p=trans
        count=moves
        while rem:
            if rem%2:
                weights+=np.sum(law*count,axis=-1)
                law=(law[...,None,:]@p)[...,0,:]
            rem//=2
            if not rem:break
            count=count+(p@count[...,None])[...,0]
            p=p@p
        t=step
        assert np.max(abs(law.sum(-1)-1))<1.e-8
        # The old consequence is just the opening with zero cost.
        spent=(law*(h[:,None,:]-h[:,:,None])).sum(-1).mean(-1)+toll*weights.mean(-1)
        joint=(law*q).sum(-1).mean(-1)-spent
        unlinked=(law.mean(1)*q.mean(1)).sum(-1)-spent
        lost=joint-unlinked
        assert joint.min()>-1.e-9
        out.append(dict(linked=joint,scramble=unlinked,gap=lost,fee=spent,
            use=weights.mean(-1),buy=joint>fee,independent_buy=unlinked>fee,
            flip=(joint>fee)&(unlinked<fee),reverse=(unlinked>fee)&(joint<fee),
            strict=(joint>fee+.002)&(unlinked<fee-.002),
            both=(joint>fee+.002)&(unlinked>fee+.002),
            opposites=(joint>.002)&(unlinked<-.002)))
    return {k:np.stack([d[k] for d in out],axis=-1) for k in out[0]}


def old(work,first,count,batch):
    data={}
    for n in range(first,first+count,batch):
        with np.load(work/f'choices_{n}_16.npz') as d:
            p=d['world']@HOUSES.T
            for i in [6,0]:
                y=matrix(d['bid1200'])[i,:,0]
                q=y.reshape(-1,N,N)
                f=p.mean(-2).reshape(-1,N)
                for h,market in [(f,'posted'),(f*0,'level')]:
                    z=value(q,h)
                    for j,c in enumerate(CASES):
                        data.setdefault((i,c,market),[]).append({k:a[j::len(CASES)] for k,a in z.items()})
    rows=[]
    for (i,c,m),v in data.items():
        record={key:np.concatenate([d[key] for d in v]) for key in v[0]}
        for j,t in enumerate(TERM):
            rows.append(meanrow({key:a[:,j] for key,a in record.items()},case=c,model=TRIALS[i][0],
                                market=m,steps=t))
    table(work,'arrival',rows)


def new(seed,n):
    core,tails=profiles(seed,n)
    p=core@HOUSES.T
    x=p[:,:,None,:]-p[:,:,:,None]
    q=np.median(x,axis=1)
    f=p.mean(1)
    v=q.mean(1)
    return {label:value(q,h) for label,h in [('level',f*0),('posted',f),('projection',v)]}


def sample(work,seed,count,batch):
    data=[]
    for i in range(seed,seed+count,batch):
        a=new(i,batch)
        obj=a['projection']
        assert np.max(abs(obj['scramble']+TOLLS*obj['use']))<1.e-8
        data.append(a)
    z={k:{key:np.concatenate([a[k][key] for a in data]) for key in data[0][k]} for k in data[0]}
    rows=[]
    for market,obj in z.items():
        for j,t in enumerate(TERM):
            rows.append(meanrow({key:v[:,j] for key,v in obj.items()},steps=t,market=market))
    table(work,'arrival_population',rows)
    def x(k,label='posted',i=-1):return z[label][k][:,i].astype(float)
    tests=[
        ('value',x('linked'),'>',.025),
        ('difference',x('gap'),'>',.021),
        ('significant_flip',x('strict'),'>',.55),
        ('opposite',x('opposites'),'>',.10),
        ('quick',x('strict',i=1),'>',.50),
        ('floor',x('strict','level'),'<',.14),
        ('contrast',x('strict')-x('strict','level'),'>',.46),
        ('targeted',x('strict','projection'),'>',.85),
        ('controlled',x('opposites','projection'),'>',.90)]
    grade(work,'arrival_tests',tests,list(range(seed,seed+count)))


if __name__=='__main__':
    fun=dict(old=old,new=sample)[sys.argv[1]]
    fun(Path(sys.argv[2]),*map(int,sys.argv[3:]))
