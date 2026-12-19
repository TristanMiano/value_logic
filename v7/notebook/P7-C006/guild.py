"""Two-age membership economies with three services. No transfers across fees."""
from support import np
from numba import njit
B=1.36
ROLES=3


@njit(cache=True)
def meeting(p,form,role):
    # Two randomly matched offers, with independent draws between beneficiaries.
    a=p[(role+1)%3]
    b=p[(role+2)%3]
    if form==0:
        return a*b
    if form==1:
        return a+b-a*b
    if form==2:
        return (a+b)*.5
    return p[role]*p[role]


@njit(cache=True)
def simulate(seed,n,learn,form,watch,start,design,shift,budget,limit,b,slow=False,audit=None):
    # At t, use past service to price membership. Record realized elder
    # opportunity conditional on new enrollments. No service label for membership.
    np.random.seed(seed)
    chance=np.ones(3)*start
    past=np.ones(3,dtype=np.int32)*int(n*start)
    p=np.zeros(3)
    price=np.zeros(3)
    fitness=np.zeros(3)
    private=np.zeros(3)
    record=np.zeros((len(budget),3,11))
    for t in range(len(budget)):
        for i in range(3):
            rate=b[i]*chance[i]
            # Two interest types, normal or maximal. Concentration fraction
            # exact in expectation. Whole-role treatments need no mixture.
            mass=0.
            extra=budget[t]
            if design==1:
                mass=budget[t]
                extra=0.
            if design==2:
                extra=budget[t]*3 if i==0 else 0.
            if design==3:
                extra=budget[t]*1.5 if i>0 else 0.
            if design==4:
                extra=budget[t]*3 if i==t%3 else 0.
            if design==5:
                extra=budget[t]*1.5 if i!=t%3 else 0.
            # Publicly affordable price in units of a young member's cost.
            x=min(1.,rate+extra)
            adoption=mass+(1-mass)*x
            paid=.5*(mass+(1-mass)*x*x)
            price[i]=adoption*limit[t,i]
            fitness[i]=paid*limit[t,i]
            private[i]=(mass+(1.-mass)*x*extra)*limit[t,i]
            p[i]=np.random.binomial(n,price[i])/n
            record[t,i,0]=p[i]
            record[t,i,1]=chance[i]
            record[t,i,2]=rate+extra+mass
            record[t,i,3]=fitness[i]
            record[t,i,4]=private[i]
            record[t,i,5]=price[i]
        for i in range(3):
            service=meeting(p,form,i)*shift[t,i]
            # 0 ledger of actual invitations, 1 prospect sampled for all,
            # 2 full information, 3 synthetic ledger randomly thinned to 1/16
            seen=past[i] if watch==0 else n
            if watch==3:seen=n//16
            if audit is not None:seen+=int(audit[t,i])
            outcome=0.
            if seen:
                outcome=service if watch==2 else np.random.binomial(seen,service)/seen
            record[t,i,6]=service
            record[t,i,7]=outcome
            record[t,i,8]=seen
            if seen:
                weight=learn if not slow else learn*(seen/n)
                chance[i]+=(outcome-chance[i])*weight
            record[t,i,9]=chance[i]
            record[t,i,10]=past[i]*b[i]*service/n
            past[i]=int(p[i]*n+.5)
    return record


def history(seed,n=512,learn=.5,form=0,watch=0,start=0.,design=0,
            d=.22,span=40,rest=128,loss=None,b=None,slow=False,test=None):
    length=span+rest
    budget=np.r_[np.full(span,d),np.zeros(rest)]
    shift=np.ones((length,3))
    limit=np.ones((length,3))
    if loss:
        age,time,left,nroles,style=loss
        mat=shift if style=='access' else limit
        mat[age:age+time,:nroles]=left
    if b is None:b=np.full(3,B)
    audit=np.zeros((length,3),np.int32)
    if test:
        when,duration,role,samples=test
        if role<0:audit[when:when+duration,:]=samples
        else:audit[when:when+duration,role]=samples
    return simulate(seed,n,learn,form,watch,start,design,shift,budget,limit,b,slow,audit)


def numbers(v,span=40):
    # Service is material, measured in the senior year for the young in each row.
    money=v[1:,:,10]-v[:-1,:,3]
    active=(np.min(v[:,:,0],axis=1)>.96)
    full=(np.min(v[:,:,1],axis=1)>.995)
    enroll=v[:,:,0].mean(-1)
    late=money[-16:].mean()
    residual=(v[-16:,:,2]-B*v[-16:,:,1]).mean()
    t=np.where(full)[0]
    saturation=np.where(active)[0]
    k=min(span,len(money))
    return dict(initial=enroll[0],reach=float(active.any()),final=enroll[-16:].mean(),
                each=enroll[-1],high=float(full[-1]),
                last=float(active[-1]),score=late,
                rescue=enroll[min(len(v)-1,span+4)],
                release=enroll[min(len(v)-1,span)],
                source=enroll[max(span-1,0)],volume=v[:k,:,3].sum(axis=0).mean(),
                direct=v[:k,:,4].sum(axis=0).mean(),
                loss=np.maximum(-money[:k],0).sum(axis=0).mean(),
                material=money[:k].sum(axis=0).mean(),full_age=t[0] if len(t) else len(v),
                first=saturation[0] if len(saturation) else len(v),
                post_price=v[-16:,:,2].mean(),residual=residual)


def practical(label):
    return {'uniform':0,'enthusiasts':1,'one':2,'two':3,'rotate':4,'omit':5}[label]
