"""A single parental message after censoring all food and map labels."""
import time
import numpy as np
from numba import njit, prange, set_num_threads
from banks import habitat, PARENTS
from support import table, save_means, stamp, grade, child

X = np.arange(8)
MESSAGE = np.arange(256)[:,None] >> X & 1
DIET = X%2
PURITY = abs((1-2*MESSAGE)@(1-2*DIET))/8
SENSITIVE = np.mean(MESSAGE[:,0::2]!=MESSAGE[:,1::2],1)
SIZE = MESSAGE.sum(1)
INDEX = np.minimum(np.arange(256),255-np.arange(256))


def scenarios(name,b):
    """Column indexes the public observation (letter, bank)."""
    f,p,o = habitat(name)
    flood = 2*np.arange(4)[:,None] + DIET[None,:]
    trans = np.vstack([f,flood])
    v = 0 if b == "erase" else b
    weight = np.repeat(np.r_[p*(1-v),[v/4]*4]/2,2)
    y = o[:,trans].transpose(1,0,2).reshape(-1,8)
    if b == 'erase':
        # Diet replaced by fair newly observed diet. Old food preference useless.
        # Weight the first bank three times as often as the second.
        weight = np.zeros_like(weight)
        weight[:4]=[.375,.125,.375,.125]
    return weight, y


def voting(k):
    """Probabilities of practice majorities over matches, by threshold.
    Counts index the 8 world states. Axis 1 counts cases labeled 0,
    axis 2 counts cases labeled 1. No matches have vote zero.
    """
    from math import comb
    v=np.zeros((k+1,9,9))
    i,j=np.indices((9,9))/8
    other=np.maximum(0,1-i-j)
    for a in range((k+1)//2):
        for c in range(a+1,k-a+1):
            term=comb(k,a)*comb(k-a,c)*i**a*j**c*other**(k-a-c)
            v[:c-a] += term
    return v


def pay(name,b,k,noise=0,change=False,flex=False):
    """Tables for every sender truth table. Optional resistance gene in 0..k."""
    weight,y=scenarios(name,b)
    masks=(MESSAGE[:,:,None]==np.arange(2)[None,None,:]).astype(np.int32)
    hi=np.einsum('cxm,tx->ctm',masks,y.astype(np.int32))
    lo=masks.sum(1)[:,None,:]-hi
    v=voting(k)
    if not change:
        v=v[:1]
    one,zero=v[:,lo,hi],v[:,hi,lo]
    defer=1-one-zero
    w=weight[None,None,:,None]/8
    dif=(hi-lo)*w
    base=lo*w+dif*(one+defer*noise)
    intercept=base.sum((2,3))
    slope=(dif*defer*(1-2*noise)).reshape(len(v),256,-1)
    full=(np.maximum(lo,hi)*w[0]).sum((1,2))
    if flex:
        return (base.reshape(len(v),256,-1)+np.maximum(0,slope)).max(0).sum(1)
    return intercept,slope,full


def value(name,b,k=0):
    """Fitness of every encoder affine in the inherited responses.
    k independent practice cases per public event. Each result reveals
    the correct binary order. No information about the hidden coordinates.
    """
    weight, y = scenarios(name,b)
    # sign=1 when the actual order should be 1, -1 for 0, 0 for other message
    masks = (MESSAGE[:,:,None]==np.arange(2)[None,None,:]).astype(float)
    freq = np.einsum('cxm,tx->ctm', masks, 2*y.astype(float)-1) / 8
    mass = masks.mean(1)[:,None,:]
    lo = (mass-freq)/2
    hi = (mass+freq)/2
    # For each event the decoder sees k examples unconditioned on message.
    # Sum over more correct 1s than 0s among matched cases. Ties use inheritance.
    win = np.zeros_like(freq)
    tie = np.zeros_like(freq)
    for i in range(k+1):
        for j in range(k+1-i):
            if j<i:
                continue
            from math import comb
            term = comb(k,i)*comb(k-i,j)*lo**i*hi**j*(1-mass)**(k-i-j)
            if i==j:
                tie += term
            else:
                win += term
    w = weight[None,:,None]
    intercept = ((lo+freq*win)*w).sum((1,2))
    slope = (freq*w*tie).reshape(256,-1)
    full = (np.maximum(lo,hi)*w).sum((1,2))
    return intercept,slope,full


@njit(cache=True)
def generation(seed, intercept, slope, per, keep, initial):
    np.random.seed(seed)
    # One sender's truth table (packed byte). 32 public cases x 2 messages.
    n = len(initial)
    states = initial.copy()
    parents = n//4
    learn = intercept.shape[0]>1
    archive = np.empty((len(keep),66),dtype=np.int32)
    fits = np.empty(n)
    rank = np.arange(n)
    ck = 0
    for g in range(keep[-1]+1):
        for a in range(n):
            j = rank[a]
            if g and a >= parents:
                t = rank[np.random.randint(parents)]
                states[j] = states[t]
                while True:
                    if learn and np.random.random()<.1:
                        states[j,65] = np.random.randint(len(intercept))
                    elif np.random.random()<per:
                        states[j,0] ^= 1<<np.random.randint(8)
                    else:
                        states[j,1+np.random.randint(64)] ^= 1
                    if np.random.random()<.5:
                        break
            c = states[j,0]
            u = states[j,65] if learn else 0
            v = intercept[u,c]
            for k in range(64):
                v += slope[u,c,k]*states[j,k+1]
            # Equality of expected returns should not be decided by roundoff.
            fits[j] = np.round(v,12)+1e-14*np.random.random()
        rank = np.argsort(-fits)
        if g == keep[ck]:
            archive[ck] = states[rank[0]]
            ck += 1
    return states, archive


@njit(cache=True,parallel=True)
def evolve(seeds,intercept,slope,per,keep,initial):
    populations=np.empty_like(initial)
    winners=np.empty((len(seeds),len(keep),66),np.int32)
    for i in prange(len(seeds)):
        populations[i],winners[i]=generation(seeds[i],intercept,slope,per,keep,initial[i])
    return populations,winners


def init(seeds,pop=32,k=0):
    ps=[]
    for key in seeds:
        rng=np.random.default_rng([key,33])
        c=rng.integers(2,size=(pop,65),dtype=np.int32)
        c[:,0]=rng.integers(256,size=pop)
        ps.append(np.column_stack([c,rng.integers(0,k+1,size=pop,dtype=np.int32)]))
    return np.stack(ps)


def play(seeds,step,x,h,b,k,keep=(0,100,400),per=1/9,noise=0,change=False):
    vals=pay(h,b,k,noise,change)
    y,c=evolve(np.array([child(i,37,step) for i in seeds]),*vals[:2],per,
               np.array(keep),x)
    return y,c,vals


def measures(c, vals):
    a,s,full=vals
    j=c[:,0]
    u=c[:,65] if len(a)>1 else np.zeros_like(j)
    score=a[u,j]+(s[u,j]*c[:,1:65]).sum(1)
    opt=a+s.clip(min=0).sum(2)
    return dict(threshold=u,pure=(PURITY[j]==1),mixed=(PURITY[j]==0),almost=(PURITY[j]==.75),
                conditional=(PURITY[j]==0)&(SENSITIVE[j]==.5),
                purity=PURITY[j],follows=SENSITIVE[j],success=score,
                potential=full[j],regret=full.max()-score,code_gap=full.max()-full[j],
                read_gap=full[j]-score,ceiling=opt.max()+0.*score,
                best_code=np.isclose(full[j],full.max(),atol=1e-10,rtol=0),
                best=np.isclose(score,opt.max(),atol=1e-10,rtol=0))


def pilot(h='need',base=120,n=96,k=0,gen=600,pop=32,per=1/9):
    t0=time.time()
    seeds=np.arange(base,base+n)
    x=init(seeds,pop)
    for i,b in enumerate([0,.15,.7,0]):
        y,c,v=play(seeds,1+i,x,h,b,k,(0,gen//3,gen),per)
        if i==2:
            x=y
        r=measures(c[:,-1],v)
        print(h,k,b,round(time.time()-t0,1), np.round([r[col].mean() for col in
            'success potential ceiling pure almost mixed purity best_code best'.split()],4),flush=True)


def study(out,seeds,name,flood,k,noise,change,stage,history=None,keep=(0,100,600),per=1/9):
    x=init(seeds,k=k) if history is None else history
    y,c,vals=play(seeds,stage,x,name,flood,k,keep,per,noise,change)
    flex=pay(name,flood,k,noise,True,True)
    tag=f'{name}_{flood}_{k}_{noise}_{int(change)}_{stage}'
    stamp(out,'letter_'+tag,seed=seeds,x=c)
    rows=[]
    for i,g in enumerate(keep):
        genome=c[:,i]
        j=genome[:,0]
        m=measures(genome,vals)
        m['optimal_map']=np.isin(INDEX[j],INDEX[[78,114,216,228]])
        m['bank']=INDEX[j]==INDEX[204]
        m['pure_flex']=np.full(len(seeds),flex[170])
        m['other_flex']=np.full(len(seeds),flex[PURITY<1].max())
        m['best_flex']=np.full(len(seeds),flex.max())
        m['flex_regret']=flex.max()-flex[j]
        m['pure_optimum']=np.full(len(seeds),
                                  (vals[0][:,170]+np.maximum(0,vals[1][:,170]).sum(1)).max())
        for z,seed in enumerate(seeds):
            rows.append(dict(name=name,notice=flood,practice=k,loss=noise,
                             evolving=int(change),phase=stage,gen=g,seed=seed,
                             code=INDEX[j[z]],**{k:float(v[z]) for k,v in m.items()}))
    return y, rows


def book(out,seeds):
    groups=[]
    res={}
    def run(name,b,k=0,noise=0,change=False,stage=1,history=None,keep=(0,100,600)):
        y,rows=study(out,seeds,name,b,k,noise,change,stage,history,keep)
        groups.extend(rows)
        res[(name,b,k,noise,stage)]={key:np.array([r[key] for r in rows[-len(seeds):]])
                                      for key in rows[0]}
        return y
    for name in ['need','loop']:
        run(name,0)
        run(name,.15)
        prior=run(name,.7)
        for n in [0,4,8,16]:
            run(name,.15,n,.2,True)
        run(name,.15,8,0,True)
        run(name,0,stage=2,history=prior,keep=(0,20,100,600,3000))
        run(name,'erase',stage=3,history=prior,keep=(0,20,100,600))
        print(name,'done',flush=True)
    names='name notice practice loss evolving phase gen'.split()
    save_means(out,'couriers',groups,names,omit=['seed','code'])
    table(out/'scratch','courier_logs',groups)

    def col(name,b,k=0,n=0,s=1,m='pure'):
        return res[(name,b,k,n,s)][m]

    tests=[
        ('map',col('need',0,m='optimal_map'),'>',.60,True),
        ('exception',col('need',.15,m='almost'),'>',.50,True),
        ('high_need',col('need',.7),'>',.90,True),
        ('high_loop',col('loop',.7),'>',.90,True),
        ('lose_map',col('need',0,m='optimal_map')>col('need',0,s=2,m='optimal_map'),'>',.55,True),
        ('loop_recover',col('loop',0,s=2,m='best_code'),'>',.8,True),
        ('erased',col('need','erase',s=3,m='bank'),'>',.8,True),
        ('fate',col('need',0,s=2,m='purity')-col('need','erase',s=3,m='purity')>=.5,'>',.65,True)]
    for name in ['need','loop']:
        p=lambda k:col(name,.15,k,.2)
        tests.extend([
            (name+'_practice',p(4)>p(0),'>',.70,True),
            (name+'_return',p(4)>p(16),'>',.70,True),
            (name+'_depend',p(8)>col(name,.15,8),'>',.65,True),
            (name+'_soft',col(name,.15,8,0,m='threshold')-
                          col(name,.15,8,.2,m='threshold')>=5,'>',.65,True),
            (name+'_rise',col(name,.15,16,.2,m='success')-
                          col(name,.15,4,.2,m='success')>.006,'>',.80,True)])
    grade(out,'courier_tests',tests,seeds)


if __name__=='__main__':
    from argparse import ArgumentParser
    from pathlib import Path
    p=ArgumentParser()
    p.add_argument('out',type=Path)
    p.add_argument('--base',type=int,default=201000)
    p.add_argument('--n',type=int,default=384)
    p.add_argument('--workers',type=int,default=10)
    args=p.parse_args()
    set_num_threads(args.workers)
    book(args.out,np.arange(args.base,args.base+args.n))
