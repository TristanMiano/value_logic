"""Which surviving directions are shared across different original incentives?"""
from distill import *
from itertools import cycle,islice


def mixed(*order):
    return list(islice(cycle(map(NAMES.index,order)),HOPS+1))


ROUTES = dict(**{goal:[k]*(HOPS+1) for k,goal in enumerate(NAMES)},
              opposite=mixed('win','lose'),
              trade=mixed('win','process','broad','corner','lose','space'),
              interference=mixed('win','joint','flips','balance','permuted','untrained'),
              relay=[0]+[9]*HOPS,
              restart=[9]+[0]*HOPS,
              outside=mixed('win','joint'))
FIELDS = ('scale','effective','corner','match','weight','error','gain','agree',
          'clear_gain','capture_gain','both_gain','exposure','unclear','tied',
          'clear_agree','capture_agree','fraction','multiply','main','opposite',
          'alt','signal','slope','rotation','plain','one')
CUTS = ('all','security','perimeter','immediate','scramble','random','axis',
        'head','clear','hold','stale','effect')


def terms(folder):
    with np.load(folder/'probe.npz') as h:
        a=h['a']
        n=h['y'].shape[-1]
        u=np.isin(a,[0,n-1,n*(n-1),n*n-1]).sum(1)
        gate=(u==1).astype(float)
        b=h['b'][:,0]-h['b'][:,1]
        assert np.array_equal(gate,abs(b[:,28]))
        return b.astype(float),u


def intervention(arr,b,u,seed):
    rng=np.random.default_rng(seed)
    idx=np.arange(SEEN)
    clear=(u[:SEEN]==0).astype(float)
    random=rng.permutation(clear)
    primary=b[:SEEN,28]
    other=rng.permutation(primary)
    clean=arr[0]
    x=inner(clean)
    source=np.stack([b[:SEEN,28],b[:SEEN,26],b[:SEEN,22],other],axis=1)
    matrices=[]
    for i in range(1,len(arr)):
        now=arr[i]
        p=inner(now)
        # Transfer within the full archive, after subtracting one direction
        # throughout, or using just a subset of cases for factual comparison.
        relation=trans(p)@x
        block=trans(p)@source
        rand=rng.normal(size=(1,WIDTH,1))
        rand=np.broadcast_to(rand,(len(p),WIDTH,1))
        principal=np.zeros_like(rand)
        principal[:,-1,0]=1
        vec=normal(np.concatenate([block,rand,principal],-1))
        plane=vec.transpose(2,0,1)
        delete=relation[None]-plane[...,None]*(plane[:,:,None,:]@relation[None])
        head=plane[0]
        exclusive=head[:,:,None]*(head[:,None,:]@relation)
        drop=[]
        for keep in (clear,random):
            t=p*keep[:,None]
            coeff=np.linalg.pinv(trans(t)@p,rcond=1.e-8,hermitian=True)
            drop.append(coeff@(trans(t)@x))
        current=np.concatenate([relation[None],delete,exclusive[None],np.stack(drop)],0)
        if i==1:
            step=current
        else:
            step=current@step
        x=p
    # Same axes learned initially, or the endpoint teacher and only raw
    # current-corner readout. The latter uses no future rollout labels.
    to=arr[-1]
    px=normal((trans(inner(to))@primary[:,None]))
    direct=(trans(inner(to))@inner(clean))
    only=px@(trans(px)@direct)
    stack=np.concatenate((step,direct[None],only[None]),0)
    assert len(stack)==len(CUTS)
    return stack


def score(K,A,B,weight,y,b,u):
    end=B@(K@weight)
    start=A@weight
    v=out(end)
    f=out(start)
    money=profit(v,y[SEEN:])
    variants=[]
    for j in (0,1,2):
        part=(u[SEEN:]==j)[:,None]
        variants.append(profit(v,y[SEEN:]*part))
    np.testing.assert_allclose(sum(variants),money,atol=1.e-10)
    top,s,z=np.linalg.svd(K,full_matrices=False)
    axis=out(B)@top[:,:,:1]
    response=b[SEEN:,28:29]
    match=abs((normal(axis)*normal(response)).sum(1))
    earlier=out(A)@trans(z[:,:1])
    old=abs((normal(earlier)*normal(response)).sum(1))
    survive=((normal(earlier)*normal(axis)).sum(1))
    dominant=(z[:,:1]@weight)[:,0]
    p=np.sign(dominant)
    balance=np.abs(p.mean(1))
    # Oriented signs relative to simple corner claim
    attachment=(normal(axis)*normal(response)).sum(1)
    choose=np.sign(attachment*dominant)
    count_positive=(choose>0).mean(1)
    count_negative=(choose<0).mean(1)
    active,clear=(u[SEEN:]==1)[:,None],(u[SEEN:]==0)[:,None]
    cross=np.sign(v)*np.sign(f)
    def coincide(flag):
        return (.5+.5*(flag*cross).sum(1)/max(1,flag.sum())).mean(1)
    plain=(normal(f)*normal(v)).sum(1)
    power=s*s
    yield_rate=sq(inner(end)).mean(1)
    size=power.sum(1)
    row=[s[:,0],size**2/np.maximum((power*power).sum(1),1.e-60),
         match[:,0],old[:,0],yield_rate,sq(f-v).mean(1),
         money.mean(1),.5+.5*cross.mean((1,2)),
         *(m.mean(1) for m in variants),
         *[np.full(len(A),np.mean(u[SEEN:]==j)) for j in (1,0,2)],
         coincide(clear),coincide(active),
         power[:,0]/np.maximum(size,1.e-30),size, balance,count_negative,count_positive,
         survive[:,0],(normal(v)*normal(response)).sum(1).mean(1),
         (plain<0).mean(1),plain.mean(1),
         ((normal(axis)*normal(response)).sum(1)**2)[:,0]]
    assert len(row)==len(FIELDS)
    return np.stack(row,-1)


def run(folder,n,k):
    channels,y,basis=data(folder)
    b,u=terms(folder)
    assert np.max(abs(basis-b))<1.e-5
    arr=[x[[p[i] for p in ROUTES.values()]] for i,x in enumerate(channels)]
    weight=starter(arr[0],y)
    stack=intervention(arr,b,u,[700394,n,k])
    all_scores=np.stack([score(link,arr[0],arr[-1],weight,y,b,u) for link in stack])
    assert np.isfinite(all_scores).all()
    np.savez(folder/'corners.npz',out=all_scores)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        run(Path(sys.argv[1])/'chain'/str(n)/str(k),n,k)
        print(v,flush=True)
