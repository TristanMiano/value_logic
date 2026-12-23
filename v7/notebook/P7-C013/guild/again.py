"""Minority shares, repeated decisions and the price of a lottery. Codex (GPT-6)."""
from grades import *
from vote import Path,dump,exact,error_band,sys
M=4096
STEPS=[1024,4096,16384,65536,262144]
REG=['apart','common','linked']
W,V=population('four')
BAND=(.15,.25)

def panels():
    rng=np.random.default_rng(137201)
    days=np.zeros((M,2,4))
    forecast=np.zeros_like(days)
    shared=np.zeros_like(days)
    for j,n in enumerate(STEPS):
        inc=n-(STEPS[j-1] if j else 0)
        count=rng.multinomial(inc,W,size=(M,2))
        drift=rng.normal(size=count.shape)*.12
        days+=count
        forecast+=np.sqrt(count)*drift
        shared+=np.sqrt(count[:,:1])*drift
        assert np.all(days>0)
        for name,h,e in [('apart',days,forecast),
                         ('common',days[:,[0,0]],shared),
                         ('linked',days[:,[0,0]],shared[:,[0,0]])]:
            yield n,name,h/n,V[None]+e/h

def vote(n,name,rate,v):
    b=grade(rate,v)[:,:-1]
    profit_fit=profit(b,rate,v)
    true=profit(b,np.broadcast_to(W,rate.shape),np.broadcast_to(V,rate.shape))
    whole=COST*(MAPS.max(1)>0)[None,:,None]
    priv=(profit_fit-whole).argmax(1)
    own=lambda a:np.take_along_axis(a,priv[:,None,:],axis=1)[:,0]
    solo=own(profit_fit-whole)
    actual=own(true-whole)
    no_grade=np.take_along_axis(b,priv[:,None,:,None],axis=1)[:,0]
    net=profit_fit-COST/2-solo[:,None,:]
    cash=true-COST/2-actual[:,None,:]
    i,j,t,det=lottery(net)
    def mix(z):return t[:,None]*select(z,i)+(1-t[:,None])*select(z,j)
    yes=mix(net).min(1)>1e-12
    better=mix(net).min(1)-np.maximum(0,det)
    gain=mix(cash)
    pays=(b[:,:,:,0]>.20).all(-1)
    both=t*select(pays,i)+(1-t)*select(pays,j)
    rare=1-np.where(yes,both,(no_grade[:,:,0]>.20).all(1))
    full=(b[:,:,:,0]>.25).all(-1)
    robust=select(full,i)&select(full,j)&yes
    # Alternate judgments favoring A or B pool the ordinary type with
    # specialty B or A, respectively.
    ident=np.zeros(M,int)
    for tool in (10,12):
        ident[yes&((i==tool)|(j==tool))&(i!=j)]=tool
    # A component can be blocked after learning which was drawn.
    ok=net.min(-1)>=0
    can=ok.any(1)
    keep=np.where(ok[:,:,None],net,-1.)
    u,vv,x,_=lottery(keep)
    abstain=can&(u==vv)&select(full,u)
    # Instead maximize total, divide the estimated gains equally by a
    # fixed balanced transfer. Test the heaviest condition in real income.
    arg=net.sum(-1).argmax(1)
    mg=select(net,arg)
    true_gain=select(cash,arg)
    transfer=mg.mean(1)[:,None]-mg
    physical=true_gain+transfer
    improvement=true_gain.sum(1)-gain.sum(1)
    change=(mg.sum(1)>0)&(gain.min(1)>0)&(physical.min(1)>0)&(improvement>0)&yes
    # Chance of at least one actual exception, given the training log.
    def over(h):
        return -np.expm1(h*np.log1p(-np.minimum(rare,1.-1.e-16)))
    result=dict(rare=rare,small=over(int(np.sqrt(n))),many=over(n),
                scale=rare*(n if name=='linked' else np.sqrt(n)),
                present=(rare>0),lottery=yes&(t<1),all=robust,join=yes,
                paid=better>.003/np.sqrt(n),strict=abstain&yes&(i!=j)&(rare>0),
                control=change,improve=improvement,advantage=better,
                transfer=abs(transfer[:,0]),cash=gain.mean(1),
                share=(i==4)*t+(j==4)*(1-t),benefit=(gain.min(1)>0)&yes)
    return ident,result

def run(dest):
    dest.mkdir(parents=True,exist_ok=True)
    prior={}
    store={}
    rows=[]
    for n,name,r,v in panels():
        now,d=vote(n,name,r,v)
        if name in prior:
            old=prior[name]
            d['turn']=(old!=now)&(now!=0)&(old!=0)
        prior[name]=now
        store[name]=d
        for k,y in d.items():
            assert np.isfinite(y).all()
            rows.append([n,name,k,y.mean(),y.std(ddof=1)])
    dump(dest/'paths.csv',['n','arm','outcome','mean','sd'],rows)
    tests=[]
    def add(k,low,high):
        for name,lo,hi in zip(REG,low,high):tests.append([name,k,lo,hi])
    add('scale',[.86231,.46739,.24728],[1.00231,.58739,.31728])
    add('small',[.480,.327,-1],[.560,.407,.01])
    tests.append(['linked','many',.181,.241])
    add('turn',[p-.055 for p in (1/3,1/3,4/9)],[p+.055 for p in (1/3,1/3,4/9)])
    add('paid',[.439,.171,-1],[.549,.281,.01])
    tests.extend([['apart','strict',.95,2],['apart','control',.96,2]])
    assert len(tests)==15
    observed=[]
    comparisons=[]
    for arm,k,lo,hi in tests:
        x=store[arm][k]
        a,b=(exact if x.dtype==bool else error_band)(x,.05/15)
        comparisons.append([arm,k,x.mean(),a,b,lo,hi,int(a>lo and b<hi)])
        observed.append(x)
    dump(dest/'tests.csv',['arm','metric','mean','low','high','goal_low','goal_high','clear'],comparisons)
    dump(dest/'workers.csv',[s[0]+'_'+s[1] for s in tests],np.array(observed).T.astype(float))
    print((dest/'tests.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]))
