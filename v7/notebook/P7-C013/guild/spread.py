"""Paid agreements over a range of interests and opportunities for transfers."""
from again import *
NUM=2048
AMOUNT=[0,30,70,90,115,130,144,160,200,250,300]
MID=V==.48

def choose(w,x,truth):
    n=len(w)
    bids=grade(w,x)[:,:-1]
    law=np.broadcast_to(W,x.shape)
    work=np.broadcast_to(truth,x.shape)
    r=profit(bids,w,x)
    a=profit(bids,law,work)
    separate=COST*(MAPS.max(1)>0)[None,:,None]
    private=(r-separate).argmax(1)
    index=lambda arr:np.take_along_axis(arr,private[:,None,:],axis=1)[:,0]
    own_fore=index(r-separate)
    own=index(a-separate)
    f=r-COST/2
    z=a-COST/2
    prog=f-own_fore[:,None,:]
    i,j,t,best=lottery(prog)
    def mix(s):return t[:,None]*select(s,i)+(1-t[:,None])*select(s,j)
    accept=mix(prog).min(-1)>1e-12
    both=(bids[:,:,:,0]>.20).all(-1)
    base=(index(bids[:,:,:,0])>.20).all(1)
    buy=np.where(accept,t*select(both,i)+(1-t)*select(both,j),base*1.)
    true=np.where(accept[:,None],mix(z),own)
    # Alternative with balanced transfers, then separately no redistribution
    pick=prog.sum(-1).argmax(1)
    margin=select(prog,pick)
    pay=margin.mean(-1)[:,None]-margin
    consent=margin.sum(-1)>1e-12
    fixed=margin.min(-1)>1e-12
    active=np.where(consent[:,None],select(z,pick)+pay,own)
    whole=np.where(fixed[:,None],select(z,pick),own)
    shared_buy=np.where(consent,select(both,pick),base)
    return dict(yes=accept,stable=consent,cash=true,adjusted=active,fix=whole,
                deterministic=fixed,own=own,buy=buy,shared=shared_buy,
                approved=accept&(true>own).all(-1),accepted=consent&(active>own).all(-1))

def means(w,x,share):
    pair=w*MID
    axis=(-2,-1) if share else -1
    pred=(x*pair).sum(axis,keepdims=True)/pair.sum(axis,keepdims=True)
    return np.where(MID,pred,x)

def run(dest):
    dest.mkdir(exist_ok=True,parents=True)
    rng=np.random.default_rng(137401)
    days=np.zeros((NUM,2,4))
    amount=np.zeros_like(days)
    stats=[]
    for n in (2048,262144):
        part=rng.multinomial(n-int(days[0,0].sum()),W,(NUM,2))
        days+=part
        amount+=rng.normal(size=days.shape)*.12*np.sqrt(part)
        w=days/n
        store={}
        for m in AMOUNT:
            v=V.copy()
            v[0,MID[0]]+=m*.001
            x=v[None]+amount/days
            for name,h in [('raw',x),('known',means(w,x,False)),('mistake',means(w,x,True))]:
                r=choose(w,h,v)
                store[name,m]=r
                for label,vals in r.items():
                    if vals.ndim>1:
                        for j in range(2):stats.append([n,m,name,label+str(j),vals[:,j].mean(),vals[:,j].std(ddof=1)])
                    else:stats.append([n,m,name,label,vals.mean(),vals.std(ddof=1)])
        y=lambda m:store['raw',m]
        transfer=y(115)['stable']&~y(144)['stable']&y(200)['stable']
        if n==2048:early=transfer
    trajectory=y(0)['yes']&y(90)['yes']&y(250)['yes']&~y(115)['yes']&~y(144)['yes']&~y(200)['yes']
    flip=y(130)['stable']&y(160)['stable']&y(130)['shared']&~y(160)['shared']
    t=store['known',30]
    f=store['mistake',30]
    higher=t['cash']>f['cash']
    yes=t['yes']&f['yes']
    clash=yes&higher[:,0]&(t['cash'][:,1]<f['cash'][:,1])
    restore=t['deterministic']&(t['fix']>f['cash']).all(1)&f['yes']
    agree=t['stable']&yes&(t['adjusted']>t['cash']).all(1)&(t['adjusted'][:,1]<f['cash'][:,1])
    harm=store['mistake',70]['yes']&(store['mistake',70]['cash']<store['known',70]['own']).any(1)
    trials=[('route',trajectory,.85),('gain',y(90)['approved']&y(250)['approved'],.85),
            ('fall',y(90)['buy']-y(250)['buy'],.80),('narrow',transfer,.85),
            ('switch',flip,.80),('conflict',clash,.85),('restore',restore,.80),
            ('vote',agree,.85),('harm',harm,.80),('precision',transfer*1.-early,.15)]
    scores=[]
    for k,x,goal in trials:
        lo,hi=(exact if x.dtype==bool else error_band)(x,.05/len(trials))
        scores.append([k,x.mean(),lo,hi,goal,int(lo>goal)])
    dump(dest/'votes.csv',['n','milli','fit','test','mean','sd'],stats)
    dump(dest/'cases.csv',[k for k,x,g in trials],np.stack([x for k,x,g in trials],axis=1))
    dump(dest/'checks.csv',['name','mean','lo','hi','goal','clear'],scores)
    print((dest/'checks.csv').read_text())
if __name__=='__main__':
    run(Path(sys.argv[1]))
