"""After the main comparison, make temporary services available at every decision."""
from trace import *

PRICE=.18


@njit(cache=True)
def evaluate_menu(key,slot,pop,version,large):
    c,_=deal(key,slot,pop)
    np.random.seed((86910000 if large else 83610000)+key*256+slot)
    st=np.full(2,3.)
    val=np.zeros((2,8,18,2))
    n=8192 if large else 128
    for t in range(n):
        u=np.random.random(4)
        day=np.random.random((DAY,9))
        offers(day)
        for r in range(8):
            pa=.75 if r%4>=2 else .25
            pb=.75 if r%2 else .25
            wa=succeeded(succeeded(0.,pa,u[0]),pa,u[1])
            wb=succeeded(succeeded(0.,pb,u[2]),pb,u[3])
            va,vb=prices(r<4,st)
            mean=(va+vb)/2
            for m in range(18):
                prefix=m%3
                cash=m%6>=3 or m>=12
                show=(6<=m<12 or m>=15)
                blue=va if m>=12 else mean if cash else -1.
                gold=vb if m>=12 else mean if cash else -1.
                for j in range(1 if cash else 2):
                    net=c[version] if j else c[0]
                    w=vary(net,day,wa,wb,pa,pb,prefix,show,blue,gold)
                    w[0]=w[4]+va*w[1]+vb*w[2]+1.1*w[8]
                    val[j,r,m,0]+=w[0]
                    val[j,r,m,1]+=10.*grade(pop[slot,1],w,va,vb,0.)
    for m in range(18):
        if m%6>=3 or m>=12:
            val[1,:,m,:]=val[0,:,m,:]
    return val/n


@njit(cache=True, parallel=True)
def full(keys,pops,large):
    y=np.zeros((len(keys),2,8,18,2))
    for z in prange(len(keys)):
        a,j,v=keys[z,0],keys[z,1],keys[z,2]
        y[z]=evaluate_menu(a,j,pops[a-4310],v,large)
    return y


def audit(val,k,base_only):
    cost=np.full(18,PRICE)
    cost[[0,6]]=0.
    if base_only:
        indices=np.array([0,1,2,6,7,8])
    else:
        indices=np.arange(18)
    fees=val-cost[None,None,:]
    unknown=fees.mean(axis=1)
    plain=indices[indices<6]
    c0=unknown[:,plain].max(-1)
    a,b=c0
    # Fold all available services into the pre- and post-information values.
    # The pre-information service is selected on its expected score.
    chosen=np.array([plain[unknown[j,plain].argmax()] for j in range(2)])
    basic=np.stack([fees[j,:,chosen[j]] for j in range(2)])
    high=np.take(fees,indices,axis=2).max(-1)
    assert (high>=basic-1.e-10).all()
    d=decision(np.stack([basic,high],axis=-1),FEE,QUOTE)
    is_event=d['gift']>EPS and d['shed'][k]>EPS and d['first']>EPS
    assert abs(a-basic[0].mean())<1.e-10 and abs(b-basic[1].mean())<1.e-10
    return (int(is_event),min(d['gift'],d['shed'][k],d['first']),d['gift'],
            d['shed'][k],chosen[0],chosen[1])


def assess(root):
    events=pd.read_csv(HERE/'tables'/'events.csv')
    with np.load(root/'founders'/'flex.npz') as f:
        pop=f['cov']
    with np.load(root/'catalog.npz') as f:
        old=f['val']
    tasks=np.array([(r.key,r.slot,KINDS.index(r.source)+1) for r in events.itertuples()])
    unique,rev=np.unique(tasks,axis=0,return_inverse=True)
    tests=full(unique,pop,False)
    rows=[]
    for pos,case in enumerate(events.itertuples()):
        m,r=SCORE.index(case.office),rev[pos]
        k,j,v=tasks[pos]
        assert np.max(abs(old[k-4310,j,2,[0,v],:,:,:]-tests[r][:,:,[0,6],:]))<1.e-8
        z=tests[r,...,m]
        guard=audit(z,case.role,True)
        broad=audit(z,case.role,False)
        rows.append(dict(key=k,slot=j,office=case.office,source=case.source,role=case.role,
                         prefix=guard[0],prefix_margin=guard[1],broad=broad[0],margin=broad[1],
                         gift=broad[2],shed=broad[3],pre_a=broad[4],pre_b=broad[5],
                         rank=case.diff,base_repeat=int(case.validation>EPS)))
    # Only re-test surviving cases under the expanded menu on the existing second bank.
    ids=np.flatnonzero([row['broad'] for row in rows])
    if len(ids):
        reduced,indices=np.unique(tasks[ids],axis=0,return_inverse=True)
        broad=full(reduced,pop,True)
        for j,pos in enumerate(ids):
            row=rows[pos]
            m=SCORE.index(row['office'])
            larger=audit(broad[indices[j],...,m],row['role'],False)
            row.update(extended=larger[0],extended_margin=larger[1])
    f=pd.DataFrame(rows)
    f.to_csv(HERE/'tables'/'services.csv',index=False,float_format='%.10g',lineterminator='\n')
    print(f.groupby('office')[['prefix','broad','extended']].sum())
    print(f[f.key.isin([4386,4365,4418])].to_string(index=False))


if __name__=='__main__':
    assess(Path(sys.argv[1]))
