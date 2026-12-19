"""Neutral posted prices, iid uniform destinations and unchanged reservation prices."""
from pathlib import Path
import sys
from inherit import np, N, HOUSES, matrix, CASES, TRIALS, table, grade, meanrow

COSTS=np.array([.0001,.003,.010,.020,.030,.050])
MARKETS=['flat','average','third','local','private','varied']
KEY=['cycle','possible','ongoing','volume','leak','exits','moves128','moves2048','late','late_spend']


def prices(person,bank):
    # person shape block x case x client x assignment
    truth=person[...,None,:]-person[...,None]
    opt=np.median(truth,axis=2)
    average=person.mean(2)
    h=bank@HOUSES.T
    zeros=np.zeros_like(average)
    return np.stack((zeros,average,average/3,opt.mean(-2),person[:,:,1],np.broadcast_to(h[:,None],zeros.shape)),2)


def chain(a):
    """Batched exact reachability. Solve two finite linear systems for asymptotic
    means, excluding self-proposals from the tally of actual changes.
    """
    n=a.shape[-1]
    eye=np.eye(n)
    p=a.astype(float)/n
    move=p.sum(-1)
    p+=(1-move)[...,None]*eye
    # Boolean path closure. Positive probability, including staying put.
    z=(p>0).astype(float)
    length=1
    while length<n-1:
        z=(z@z>0).astype(float)
        length*=2
    comm=(z*z.swapaxes(-1,-2))
    size=comm.sum(-1)
    recurrent=z.sum(-1)==size
    active=(size>1)&recurrent
    cycle=(size>1).any(-1)
    possible=active.any(-1)
    exits=cycle&~possible
    # T averages inside each recurrent class, zero elsewhere.
    # B=I-P+T. For Bx=r, averaging against the stationary law in
    # class C gives mean_C(x)=pi_C r. Solve By=Tx for its harmonic
    # extension onto all starts. Then y holds asymptotic rates.
    t=comm*(recurrent/size)[...,None]
    b=eye-p+t
    r=np.stack([active,move],axis=-1)
    y=np.linalg.solve(b,t@np.linalg.solve(b,r))
    assert y.min()>-1.e-7 and y.max()<1+1.e-7
    assert np.max(abs(y-p@y))<1.e-7
    ongoing,volume=y.mean(-2).T
    assert (volume>=ongoing/n-1.e-7).all()
    assert (volume<=ongoing+1.e-7).all()
    return p,move,cycle,possible,ongoing,volume,exits


def evaluate(q,h,c):
    # q: (...,n,n), h:(...,n), c:(...,). Caller sends flat batches.
    a=q>h[...,None,:]-h[...,None]+c[...,None,None]
    assert not (a&a.swapaxes(-1,-2)).any()
    p,v,cycle,possible,ongoing,volume,exits=chain(a)
    g=v[...,None]
    for j in range(11):
        g=g+p@g
        p=p@p
        if j==6:early=g.mean((-1,-2))
    long=g.mean((-1,-2))
    late=np.mean(p@v[...,None],(-1,-2))
    return np.stack([cycle,possible,ongoing,volume,c*volume,exits,early,long,late,c*late],axis=-1)


def batches(q,h,c,limit=256):
    u,v,w=np.broadcast_arrays(q[...,0,0],h[...,0],c)
    out=[]
    x=np.broadcast_to(q,u.shape+q.shape[-2:]).reshape(-1,N,N)
    y=np.broadcast_to(h,u.shape+h.shape[-1:]).reshape(-1,N)
    f=w.reshape(-1)
    for i in range(0,len(x),limit):
        j=i+limit
        out.append(evaluate(x[i:j],y[i:j],f[i:j]))
    return np.concatenate(out).reshape(*u.shape,-1)


def sample(d,seed,index,steps=1200,slots=(0,2,1,3,4,5),markets=tuple(range(6)),tolls=COSTS):
    person=d['world']@HOUSES.T
    base=np.random.default_rng([6812,seed]).uniform(-.08,.08,(len(person),3))
    h=prices(person,base)[:,slots][:,:,markets]
    q=matrix(d['bid'+str(steps)][index])[:,:,slots]
    z=batches(q[...,None,None,:,:],h[:,None,:,:,None,:],tolls)
    return z.mean(1)


def score(work,first,count,batch):
    data={}
    indices=(6,7,8,3,0)
    for n in range(first,first+count,batch):
        with np.load(work/f'choices_{n}_16.npz') as d:
            for i in indices:
                data.setdefault(i,[]).append(sample(d,n,i,slots=tuple(range(6))))
        if (n-first)%(4*batch)==0:print(n,flush=True)
    data={k:np.concatenate(a) for k,a in data.items()}
    rows=[]
    for i,a in data.items():
        for k,label in enumerate(CASES):
            for j,market in enumerate(MARKETS):
                for t,c in enumerate(COSTS):
                    rows.append(dict(case=label,model=TRIALS[i][0],target=TRIALS[i][1],
                                market=market,cost=c,**dict(zip(KEY,a[:,k,j,t].mean(0)))))
    table(work,'market_runs',rows)
    def x(h,i=6,measure='ongoing',t=1,c=(0,2)):
        return data[i][:,c,MARKETS.index(h),t,KEY.index(measure)].mean(-1)
    def alt(h,i=6,**kw):return x(h,i,c=(1,3),**kw)
    tests=[
        ('flat_cycles',x('flat',measure='cycle'),'>',.90),
        ('flat_transient',x('flat',measure='exits'),'>',.90),
        ('flat_end',x('flat'),'<',.04),
        ('offset',x('average'),'>',.90),
        ('velocity',x('average',measure='volume'),'>',.25),
        ('charge',.003*x('average',measure='moves2048'),'>',1.5),
        ('offset_partial',x('average')-x('third'),'>',.8),
        ('identity',x('average')-alt('average'),'>',.8),
        ('orthogonal',alt('local'),'>',.78),
        ('private',x('private'),'<',.15),
        ('varied',x('varied'),'>',.03),
        ('durable',x('average',t=2),'>',.32),
        ('credible_cost',x('average',t=3),'<',.08),
        ('unscaled',x('average',3),'>',.80),
        ('scalar',x('average',0),'<',.005),
        ('one',x('private',8),'<',.01),
        ('one_tiny',x('private',8,t=0),'>',.10),
        ('error',x('average',7),'>',.07),
        ('match',x('average',7)-x('third',7),'>',.07),
        ('repair',x('average',7,t=2),'<',.03)]
    grade(work,'market_tests',tests,list(range(first,first+count)))


if __name__=='__main__':
    score(Path(sys.argv[1]),*map(int,sys.argv[2:]))
