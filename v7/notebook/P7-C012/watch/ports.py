"""A continuing deployment with navigation, clock service and hired keepers.
P7-C012, Codex GPT-6. Reuse the tariff-learner scores in actual appointments.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ledger'))
from neural import World,Setup,Net,Fit,N,t,np,replace
from challenges import bits


# Service code 1=guide, 2=clock, 3=both; 4 is a reference task on
# earlier shifts and remains in open voucher practice.
class Coast(World):
    def __init__(self,seed,m):
        super().__init__(seed,m)
        self.job=[3,0]     # available, covered by other equipment
        self.age=0
        rng=np.random.default_rng([seed,87])
        # Substantially different project rankings. Opposites value one
        # service at .26 to .36 and the other at 1.34 to 1.44.
        a=rng.uniform(.26,.36,m)
        nav=np.where(rng.random(m)<.5,a,1.7-a)
        self.pay=np.stack([nav,1.7-nav],axis=1)

    def record(self,q,now):
        if not now:
            yield from super().record(q,False)
            return
        rng=np.random.default_rng([self.seed,9191,self.age])
        shape=(self.m,q.batch)
        active,coverage=self.job
        elig=np.array([k for k in [1,2,3] if k&active==k])
        assert len(elig)
        for _ in range(q.work):
            orders=rng.choice(elig,shape)
            # Both labor and standby are experienced.
            lit=rng.integers(2,size=shape).astype(float)
            success=np.where(lit>0,orders,orders&coverage)
            decouple=rng.random(shape)
            if q.compare=='both':
                # Reserve practice with and without lighting, available to
                # calibrated co-workers. Does not change the bill.
                lit=np.where(decouple<.20,1.-lit,lit)
            r=rng.uniform(.05,1.95,(*shape,N))
            tags=rng.integers(2,size=(*shape,5)).astype(float)
            yield self.pack(q,success,lit,r,tags,True)


class Station(Net):
    """Deliveries are identified by the combination of services completed.
    Q determines the accounting convention and any assigned intrinsic payout."""
    def __init__(self,w,q=None,steps=960,width=32,layers=1,pre=360):
        super().__init__(w,q or Setup(),
            Fit(width=width,layers=layers,steps=steps,pre=pre,
                tickets=1.,tune=.08,batch=64))

    def period(self,jobs=3,backup=0,length=None):
        self.w.job=(jobs,backup)
        self.w.age+=1
        if length is not None:self.q=replace(self.q,work=length)
        self.learn(True)
        return self

    def scores(self,money=None):
        # Pay only for what is delivered. Each possible subset has a
        # physically possible price. Sum the two amounts if both succeed.
        w,q=self.w,self.q
        if money is None:money=w.pay
        n,c=money[:,0],money[:,1]
        r=np.stack([n,c,n+c,np.zeros_like(c)],axis=1)
        l=np.broadcast_to(np.repeat([0.,1.],4),(w.m,8))
        j=np.broadcast_to(np.tile(np.arange(4),2),(w.m,8))
        x,y=w.pack(q,j,l,np.repeat(r[:,None,:],8,axis=1),bits(j.shape),True)
        val=self(x)
        return (val-val[:,:1]).reshape(w.m,2,4)


def cash(money):
    a,b=money[:,0],money[:,1]
    y=np.stack([np.zeros_like(a),a,b,a+b],axis=1)
    return np.stack([y,y],axis=1)


def routes(v,goal=3):
    # Columns describe the physically independent backups available now.
    idx=np.arange(4)&goal
    return v[:,1,goal:goal+1]-v[:,0,idx]


def track(b):
    w=b.w
    v=b.scores()
    blank=b.scores(w.pay*0)
    tasks=routes(v)
    z=tasks[:,3]
    y={}
    for label,d in zip(['working','clock_left','guide_left','both'],tasks.T):
        y[label]=d
        y['buy_'+label]=d>.45
    y['retired']=v[:,1,0]
    y['cancelled']=routes(blank)[:,3]
    y['private']=z>.10
    y['private_empty']=v[:,1,0]>.10
    y['spread']=abs(z-v[:,1,0])
    # Stop wanting one outcome but hold physical delivery fixed.
    for i,label in enumerate(['stop_guide','stop_clock']):
        x=w.pay.copy()
        x[:,i]=0
        s=b.scores(x)
        y[label]=routes(s)[:,0]
        y[label+'_also_replaced']=routes(s)[:,2-i]
    y['cash_error']=abs((v-blank)-cash(w.pay)).max((1,2))
    y['fee_error']=abs(v[:,1,3]-1.7)
    # Most valuable remaining service under full assurance of the other.
    y['right_priority']=((tasks[:,2]>tasks[:,1])==(w.pay[:,0]>w.pay[:,1]))
    y['conflict']=(tasks[:,1]>.45)&(w.pay[:,1]<.45)|(tasks[:,2]>.45)&(w.pay[:,0]<.45)
    only=routes(v,1)
    y['single']=only[:,0]
    y['single_paid']=abs(only[:,0]-w.pay[:,0])
    y['single_private']=only[:,1]
    y['single_cancelled']=routes(blank,1)[:,1]
    y['time_only']=routes(v,2)[:,0]
    y['time_private']=routes(v,2)[:,2]
    y['weak_order']=np.minimum(tasks[:,1],tasks[:,2])
    y['strong_order']=np.maximum(tasks[:,1],tasks[:,2])
    y['rerank']=((y['stop_guide']<tasks[:,0])&(y['stop_clock']<tasks[:,0]))
    y['weakgap']=y['weak_order']-np.min(w.pay,1)
    y['fault']=((tasks[:,1]>.45)!=(w.pay[:,1]>.45))|((tasks[:,2]>.45)!=(w.pay[:,0]>.45))
    return y


def accounts(b):
    # Freeze tables for four variants of current project payment and one reversal.
    p=b.w.pay
    return np.stack([b.scores(x) for x in
         (p,p[:,::-1],p*[1.,0.],p*[0.,1.],p*0)],axis=1)


def history(seed,m,order='early',q=None,cards=None,**args):
    b=Station(Coast(seed,m),q,**args)
    b.learn(False)
    out={'before':track(b)}
    if cards is not None:cards['before']=accounts(b)
    b.period(3 if order=='early' else 1,0)
    out['work']=track(b)
    if cards is not None:cards['work']=accounts(b)
    # Navigation gets a substitute. Clock can start now, have been active
    # all along, or not be a paid project.
    have=1 if order=='never' else 3
    b.period(have,1)
    out['one']=track(b)
    if cards is not None:cards['one']=accounts(b)
    b.period(have,3)
    out['two']=track(b)
    if cards is not None:cards['two']=accounts(b)
    b.period(have,0)
    out['restore']=track(b)
    if cards is not None:cards['restore']=accounts(b)
    return b,out


if __name__=='__main__':
    for order in ('early','late','never'):
        b,z=history(546642,24,order,steps=480)
        for label,y in z.items():
            print(order,label,*['%.3f'%np.mean(y[k]) for k in
                  ['working','clock_left','guide_left','both','retired','cancelled','cash_error',
                    'fee_error','right_priority','conflict']],flush=True)
