"""Relay schools. C010. Run once per independent block. See plan.md."""
import sys
from itertools import combinations_with_replacement
from pathlib import Path

import numpy as np
from numba import njit

sys.path.append(str(Path(__file__).resolve().parents[2] / "P7-C005"))
from book import grade, table

BT=(2,4,16)
STEPS=128
SIZE=32
ELITE=8
BUDGET=(STEPS+1)*SIZE
HEATS=512
REPS=4
MONO=np.array(list(combinations_with_replacement(range(5),8)),np.int32)
RESET=np.array([1,3,0,4]*2)
METHODS=('evolved','blind','monotone','expected','sampled','inverse','reset','counts')
SNAPS=(0,1,4,8,16,32,64,128)


def rng(key,*indices):
    return np.random.default_rng([key,*indices,204408])


def levels(key):
    q=rng(key,1).uniform(.075,.125,4)
    return np.array([[q[0],1-q[1]],[q[2],1-q[3]]])


def field(key,idx,n):
    gen=rng(key,2,*idx)
    p=levels(key)[np.arange(2),gen.integers(2,size=(n,2))]
    return p,gen.random(n)


def qualify(gen,p,h):
    x,y=p.T
    cond=np.array([1.-x,x,1.-y,y]).T*.5
    probs=np.concatenate([cond*(1.-h[:,None]),cond*h[:,None]],axis=1)
    counts=gen.multinomial(HEATS,probs).astype(np.int32)
    assert (counts.sum(1)==HEATS).all()
    return counts


def random_awards(gen,n):
    return gen.integers(5,size=(n,8),dtype=np.int32)


def estimate(gen,p):
    # At 16 matches tied on H and W, the standby wins half in expectation.
    return np.ascontiguousarray(.25*(gen.binomial(16,p)/16.-.5))


@njit(cache=True)
def fitness(tables,laps,benefit,bins,weight):
    n=len(laps)
    scores=np.empty(len(tables))
    credit=np.empty((bins,2))
    for k in range(len(tables)):
        credit[:,:]=0.
        for i in range(n):
            raw=0
            for j in range(8):
                raw+=tables[k,j]*laps[i,j]
            b=min(raw*bins//(4*HEATS),bins-1)
            credit[b,0]+=benefit[i,0]
            credit[b,1]+=benefit[i,1]
        total=0.
        for b in range(bins):
            total+=weight*max(credit[b,0],0.)+(1.-weight)*max(credit[b,1],0.)
        scores[k]=total/n
    return scores


@njit(cache=True)
def breed(laps,benefit,bins,weight,fresh,p1,p2,sex,fixed,mix,more):
    """An entry is resampled from 0:5. It may equal its parent."""
    elites=np.zeros((ELITE,8),np.int32)
    score=np.full(ELITE,-1.)
    work=np.empty((ELITE+SIZE,8),np.int32)
    prices=np.empty(ELITE+SIZE)
    archive=np.empty((STEPS+1,8),np.int32)
    for g in range(STEPS+1):
        work[:ELITE]=elites
        prices[:ELITE]=score
        for i in range(SIZE):
            k=g*SIZE+i
            for j in range(8):
                if g==0 or i>=SIZE-4 or j==fixed[k] or more[k,j]:
                    v=fresh[k,j]
                else:
                    a=p2[k] if sex[k] and mix[k,j] else p1[k]
                    v=elites[a,j]
                work[ELITE+i,j]=v
        prices[ELITE:]=fitness(work[ELITE:],laps,benefit,bins,weight)
        for m in range(ELITE):
            a=np.argmax(prices)
            if prices[a]<0.:
                raise RuntimeError('Not enough distinct tables')
            score[m]=prices[a]
            elites[m]=work[a]
            for j in range(SIZE+ELITE):
                if prices[j]!=score[m]:
                    continue
                same=True
                for u in range(8):
                    same &= work[j,u]==work[a,u]
                if same:
                    prices[j]=-1.
        archive[g]=elites[0]
    return archive


def evolve(gen,laps,y,bins,w):
    return breed(laps,y,bins,w,random_awards(gen,BUDGET),
                 gen.integers(ELITE,size=BUDGET),gen.integers(ELITE,size=BUDGET),
                 gen.random(BUDGET)<.5,gen.integers(8,size=BUDGET),
                 gen.random((BUDGET,8))<.5,gen.random((BUDGET,8))<.10)


def schools(key,club):
    gen=rng(key,3,club)
    p,h=field(key,(0,club),512)
    laps,y=qualify(gen,p,h),estimate(gen,p)
    blind=random_awards(gen,BUDGET)
    w=(.6,.4)[club]
    elite=[]
    history=[]
    for b in BT:
        trace=evolve(rng(key,4,club,b),laps,y,b,w)
        def best(bank):
            return bank[np.argmax(fitness(bank,laps,y,b,w))]
        elite.append(np.stack([trace[-1],best(blind),best(MONO),np.zeros(8),np.zeros(8),
                               np.zeros(8),RESET,np.zeros(8)]).astype(np.int32))
        history.append(trace[list(SNAPS)])
    return np.stack(elite),np.stack(history)


def encode(laps,gen,bank):
    """bank has shape (precisions,methods,8). Return one row per code."""
    mult=np.array(BT)[:,None,None]
    school=np.minimum(((bank@laps.T)*mult)//(4*HEATS),mult-1)
    step=np.arange(8)
    def repeated(credits,d):
        return np.minimum((mult*credits)//d,mult-1)[:,0]
    school[:,3]=repeated(laps@step,7*HEATS)
    school[:,4]=repeated(gen.binomial(laps,step/7.).sum(1),HEATS)
    school[:,5]=repeated(laps@(7-step),7*HEATS)
    # Always two bits, independent of scalar precision. On a missing
    # discipline (only possible in practice at probability 2^-512)
    # the empirical sign is zero.
    d=laps[:,:4]+laps[:,4:]
    school[:,7]=2*(d[:,1]>d[:,0])+(d[:,3]>d[:,2]).astype(int)
    assert (school>=0).all() and (school<max(BT)).all()
    return school.reshape(-1,len(laps))


def decode(z,y,slots=16):
    labels=(z+slots*np.arange(len(z))[:,None]).ravel()
    n=len(z)*slots
    counts=np.bincount(labels,minlength=n)
    sums=np.stack([np.bincount(labels,weights=np.tile(a,len(z)),minlength=n)
                   for a in y.T],-1)
    return (sums/np.maximum(counts[:,None],1)).reshape(len(z),slots,2)


def use(read,z):
    return read[np.arange(len(z))[:,None],z]


def trace_summary(trace,laps,y,fresh,p):
    rows=[]
    for i,b in enumerate(BT):
        def signal(counts):
            return ((trace[i]@counts.T)*b//(4*HEATS)).clip(0,b-1)
        reader=decode(signal(laps),y)
        act=use(reader,signal(fresh))>0.
        rows.append((act*(p-.5)*.25).mean((1,2)))
    return np.array(rows)


def rights(route,bank):
    """Ideal class decoder's performance from the school bin under
    the exact conditional mean, integrating over the start lottery."""
    x,y=np.meshgrid(*route,indexing='ij')
    p=.5*np.column_stack([1.-x.ravel(),x.ravel(),1.-y.ravel(),y.ravel()])
    out=[]
    for j,b in enumerate(BT):
        t=bank[j,0]
        ends=p@t.reshape(2,4).T*b/4.
        lo,hi=ends.min(1),ends.max(1)
        bins=np.arange(b)
        mass=np.maximum(0.,np.minimum(hi[:,None],bins+1)-np.maximum(lo[:,None],bins))
        same=hi==lo
        mass[same]=bins==np.minimum(np.floor(lo[same]),b-1)[:,None]
        mass/=mass.sum(1,keepdims=True)
        out.append(.25*mass.max(0).sum())
    return np.array(out)


def pupil(key,club,rep,bank,trace):
    gen=rng(key,5,club,rep)
    p,h=field(key,(1,club,rep),512)
    train=qualify(gen,p,h)
    y=estimate(gen,p)
    read=decode(encode(train,gen,bank),y)
    p,h=field(key,(2,rep),1024)
    trial=qualify(gen,p,h)
    act=(use(read,encode(trial,gen,bank))>0.).reshape(len(BT),len(METHODS),1024,2)
    trace_gains=trace_summary(trace,train,y,trial,p)
    gain=(act*(p-.5)*.25).mean(-2)
    np.testing.assert_allclose(gain[:,0].mean(-1),trace_gains[:,-1],atol=1.e-12)
    players=act[:,0]
    # The exact same reader is now used for certain scores, with no new benefit.
    cert=HEATS*np.eye(8,dtype=np.int32)
    bids=use(read,encode(cert,gen,bank)).reshape(len(BT),len(METHODS),8,2)
    fixed=np.stack([bids[:,:,1:5,0],bids[:,:,3:7,1]],-1)
    # 12 ordered distinct offers. Both options produce a victory with chance .5.
    diff=fixed[:,:,:,None,:]-fixed[:,:,None,:,:]
    pay=(diff>.05).sum((2,3))/12.
    # Respondent declining an expensive extra keeps the original fixed score.
    loss=.05*pay
    perfect=(.25*np.maximum(0,p-.5)).mean(0)
    awards=[]
    for i in (0,1):
        q,h=field(key,(3,club,rep,i),512)
        offered=qualify(gen,q,h)
        quote=use(read,encode(offered,gen,bank)).reshape(len(BT),len(METHODS),512,2)
        # A common tied-practice panel for all methods in the same offer.
        earned=.25*(gen.binomial(1,q)-gen.binomial(1,.5,q.shape))
        awards.append(((quote>0)*earned).mean(2))
    awards=np.stack(awards)
    buy=awards[:,:,0]-.01>awards[:,:,2]
    switch=awards[0,:,0]-.01>np.maximum(awards[0,:,2],awards[0,:,7]-.004)
    advantage=gain[:,0]-gain[:,2]-.01
    prices=np.stack([buy[0],buy[1],buy.all(0),switch,advantage,buy[0]*advantage,
                     (advantage>0)&buy[0],(advantage<=0)&buy[0]],0)
    return gain,pay,loss,perfect,players,prices,trace_gains


def one(key):
    learned=[schools(key,c) for c in range(2)]
    banks,traces=map(np.stack,zip(*learned))
    pop=[pupil(key,c,rep,banks[c],traces[c]) for c in range(2) for rep in range(REPS)]
    gain,pay,loss,perfect,players,prices,trace_gains=map(np.stack,zip(*pop))
    falls=(np.diff(banks[:,:,0],axis=-1)<0).any(-1)
    # Pair the two schools by role, repetition, and held-out route.
    common=(players[:REPS]==players[REPS:]).mean((0,2,3))
    exact=np.stack([rights(levels(key),b) for b in banks])
    return dict(gain=gain.mean(0),pay=pay.mean(0),loss=loss.mean(0),ceiling=perfect.mean(0),
                common=common,prices=prices.mean(0),history=trace_gains.mean(0),
                both=falls.all(0),recovery=exact.mean(0),ceiling_recovery=exact.min(0)>.9999999,
                tables=banks)


def evaluate(out,keys,d):
    g=d['gain'].mean(-1)[:,1]
    evolve=g[:,0]
    p=d['prices'][:,:,1].mean(-1)
    checks=[
        ('learn',evolve,'>',.030),
        ('victory',evolve-g[:,3],'>',.015),
        ('monotone',evolve-g[:,2],'>',.010),
        ('blind',evolve-g[:,1],'>',.002),
        ('capacity',evolve-d['gain'][:,0,0].mean(-1),'>',.010),
        ('design',g[:,6]-evolve,'<',.010),
        ('counts',evolve-g[:,7],'<',.003),
        ('invert',d['both'][:,1],'>',.80,True),
        ('agree',d['common'][:,1],'>',.85),
        ('twice',p[:,2],'>',.55),
        ('displace',p[:,0]-p[:,3],'>',.30),
        ('ceremony',d['pay'][:,1,0].mean(-1),'>',.15)]
    grade(out,'relay_tests',checks,keys)
    rows=[]
    trades=[]
    time=[]
    for j,b in enumerate(BT):
        for i,m in enumerate(METHODS):
            gain=d['gain'][:,j,i]
            pay=d['pay'][:,j,i]
            rows.append(dict(bins=b,method=m,win0=gain[:,0].mean(),win1=gain[:,1].mean(),
                             extra=gain.mean(),shortfall=(d['ceiling']-gain).mean(),
                             pay0=pay[:,0].mean(),pay1=pay[:,1].mean(),
                             spend=d['loss'][:,j,i].mean()))
        prices=d['prices'][:,:,j].mean((0,2))
        labels=('buy','renew_offer','twice','with_direct','net','realized','buy_benefit','buy_harm')
        trades.append(dict(bins=b,agree=d['common'][:,j].mean(),both_fall=d['both'][:,j].mean(),
                           identify=d['recovery'][:,j].mean(),both_exact=d['ceiling_recovery'][:,j].mean(),
                           **dict(zip(labels,prices))))
        for u,stamp in enumerate(SNAPS):
            gain=d['history'][:,j,u]
            time.append(dict(bins=b,generation=stamp,extra=gain.mean(),
                             p10=np.quantile(gain,.10),p90=np.quantile(gain,.90)))
    table(out,'relay',rows)
    table(out,'purchases',trades)
    table(out,'development',time)
    table(out,'champions',[dict(key=k,**{f'b{b}club{c}':''.join(map(str,d['tables'][i,c,j,0]))
                                        for j,b in enumerate(BT) for c in range(2)})
                           for i,k in enumerate(keys)])


def run(out,first=610000,n=128):
    keys=np.arange(first,first+n)
    (out/'scratch').mkdir(parents=True,exist_ok=True)
    batches=[]
    for i,k in enumerate(keys):
        if i%16==0:
            print('block',k,flush=True)
        x=one(int(k))
        batches.append(x)
    d={k:np.stack([item[k] for item in batches]) for k in batches[0]}
    for x in d.values():
        assert np.isfinite(x).all()
    np.savez(out/'scratch'/'relay.npz',keys=keys,**d)
    evaluate(out,keys,d)


if __name__=='__main__':
    run(Path(sys.argv[1]),*map(int,sys.argv[2:]))
