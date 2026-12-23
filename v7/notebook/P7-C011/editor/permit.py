"""Annual permission to replace oneself. Opening editor alone decides."""
from island import G, D, M, TEMP, U, TARGETS, STARTS, bank, grade
from court import *
import sys


@njit
def forecast(g,e,reps):
    # The new fee decision uses only paired trials of the two machines.
    p=0.
    for i in range(reps):
        b=np.random.randint(2)
        c=b
        k=e
        for d in range(64):
            s=np.random.randint(2)
            y=np.random.randint(2)
            l=np.random.random()
            h=np.random.random()
            m=bid(g,k,b,s)
            if m==1 or (m==3 and l<h):
                b^=1
                p-=l
            elif m!=0:
                k^=1
                p-=h
            if bid(g,e,c,s)&1:
                c^=1
                p+=l
            b=y^orientation(g,k,b)
            c=y^orientation(g,e,c)
            p+=int(c!=(s^y))-int(b!=(s^y))
    return p/(reps*64)


@njit
def waiver(g,fee,mechanism,selection):
    # The opening editor acts before seeing b or s.
    # Entitlement lasts all 64 days and passes to appointed successors.
    a,d,p,q,v,z=rates(g)
    f,h,_,_,_,_=rates(g,1)
    k=1.
    if p+q:
        r=1-(p+q)/8.
        k=(1-r**64)/(64*(1-r))
    cost=use=ideal=priv=0.
    for e in range(2):
        closed=(h if e else f)/24.
        u=float(1-e)
        if p+q:
            u=u*k+(1-k)*q/(p+q)
        entitled=(u*a+(1-u)*d)/24.
        if mechanism==1:
            # Roundoff on exact ties at fee zero. For the five study fees
            # check_contrasts in fees.py certifies all nonzero gaps > 1e-5.
            take=entitled+fee<closed-1e-12
        elif mechanism>1:
            take=forecast(g,e,mechanism-1)>fee
        else:
            take=(g>>(20+e))&1
        cost+=entitled+selection*fee if take else closed
        use+=take
        ideal+=closed-entitled
        priv+=entitled+fee if take else closed
    return cost*.5,use*.5,ideal*.5,priv*.5


@njit
def trial(fee,mechanism,selection,extra,mut,cut,initial,duration,bet,base=1700000):
    n=len(mut)
    raw=np.zeros((n,G,10))
    for trial in range(n):
        np.random.seed(base+trial)
        old=np.full(M,STARTS[2]+(initial<<20),np.int32)
        new=np.empty_like(old)
        probs=np.empty(M)
        for t in range(G):
            total=0.
            for i in range(M):
                g=old[i]
                c=finite(g,64)
                if t<duration:
                    y,b,adv,priv=waiver(g,fee,mechanism,selection)
                else:
                    y,b,adv,priv=c,1.,0.,c
                total+=np.exp(-bet*y)
                probs[i]=total
                raw[trial,t,0]+=y
                raw[trial,t,1]+=b
                raw[trial,t,2]+=adv
                raw[trial,t,3]+=(g&(N-1)) in TARGETS
                raw[trial,t,4]+=c
                raw[trial,t,5]+=priv
                raw[trial,t,6]+=priv-(b*fee if t<duration else 0.)
                if t>=G-64:
                    _,accept,wtp,_=waiver(g,.06,1,1)
                    _,other,_,_=waiver(g,.10,1,1)
                    raw[trial,t,7]+=accept
                    raw[trial,t,8]+=other
                    raw[trial,t,9]+=wtp
            if t==G-1:
                break
            for i in range(M):
                v=cut[trial,t,i]*total
                a=0
                b=M-1
                while a<b:
                    j=(a+b)//2
                    if probs[j]>v:
                        b=j
                    else:
                        a=j+1
                new[i]=old[a]^mut[trial,t,i]^extra[trial,t,i]
            old,new=new,old
        # Last line has no descendants.
    return raw/M


def streams(keys):
    initial,mut,cut=bank(keys)
    def aux(k):
        rng=np.random.default_rng(1000000+int(k))
        return (rng.random((G-1,M))<U/10).astype(np.int32)<<(20+rng.integers(
            2,size=(G-1,M),dtype=np.int32))
    return np.stack([aux(k) for k in keys]),mut,cut


def describe(x,duration):
    end=x[:,-64:].mean(1)
    return dict(opt=end[:,3],major=end[:,3]>.5,final=end[:,0],begin=x[:,0,1],
                last=x[:,duration-1,1],use=x[:,:duration,1].mean(1),cash=x[:,:,5].mean(1),
                goods=x[:,:,6].mean(1),cost=x[:,:,0].mean(1),at24=x[:,23,0],small=end[:,7],large=end[:,8],
                premium=end[:,9])


def arms():
    # name, fee, evidence, material selection bill, duration
    return [
        ('free',0.,1,1,24),
        ('first',.225,1,1,24),
        ('cheap',.175,1,1,24),
        ('always',.225,1,1,G),
        ('relief',.225,1,0,24),
        ('heritable',.225,0,1,24),
        ('very_short',.225,1,1,8),
        ('once',.225,2,1,24),
        ('four',.225,5,1,24)
    ]


def tests(s):
    x=s['first']
    return [
        ('majority',x['major'],.65,True),
        ('save_cash',s['free']['cash']-x['cash'],.020,False),
        ('lose_interest',1.-x['last'],.78,False),
        ('former',x['small'],.55,False),
        ('stricter',.40-x['large'],0.,False),
        ('price',s['free']['premium']-x['premium'],.080,False),
        ('no_material',s['relief']['last']-x['last'],.5,False),
        ('relief',s['relief']['final']-x['final'],.035,False),
        ('two_bits',s['heritable']['final']-x['final'],.035,False),
        ('short',s['very_short']['final']-x['final'],.02,False),
        ('low',s['cheap']['final']-x['final'],.02,False),
        ('permanent',s['always']['cash']-x['cash'],.015,False),
        ('do_not_open',.02-s['always']['last'],0.,False),
        ('miss',1.-s['once']['begin'],.2,False),
        ('accuracy',s['four']['begin']-s['once']['begin'],.055,False),
        ('one_rollout',s['once']['major'],.6,True),
        ('four_rollouts',s['four']['major'],.6,True),
    ]


def run(out):
    keys=np.arange(312000,312128)
    v=streams(keys)
    rows=[]
    ag=[]
    data={}
    for name,fee,method,sel,duration in arms():
        raw=trial(fee,method,sel,*v,3,duration,24.,int(1700000+keys[0]))
        z=describe(raw,duration)
        data[name]=z
        for i,k in enumerate(keys):
            rows.append(dict(arm=name,key=k,**{j:float(x[i]) for j,x in z.items()}))
        ag.append(dict(arm=name,**{j:x.mean() for j,x in z.items()}))
        print(name,round(float(z['major'].mean()),3),flush=True)
    table(out,'buyers',rows)
    table(out,'permit',ag)
    table(out,'permit_tests',grade(tests(data)))


if __name__=='__main__':
    run(sys.argv[1])
