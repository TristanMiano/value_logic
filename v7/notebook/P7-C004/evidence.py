"""Recover what matters from different forms of observed judgment. Buy a test."""
from locator import *
from hearing import PANEL,LIMIT,TRIALS
from math import comb

TRAINING=(32,128,512,1024)
BUDGET=(1,4,16,32)
SOURCES=('decision','scale','opposites','five','average','axis','language',
         'physical','shallow','moderate','high','stack','independent','pruned',
         'wrong','supplied','blind','occupied','random')
COUNTS=('found','guarantee','correct','unsafe','act','detect','detail','decide',
        'detail_paid','possible','wrong','negative','issued','buy_detail','evidence')


def inventory(d,n,k,network,pred,obs,report,secret,blind):
    # Always use scores from exchange teachers. Students do not know
    # whether the scores refer to the physical board or a separate record.
    signal_=pred[0,0,5:10].T
    output=pred[:,:,5:10].mean((0,1)).T
    first=network[0,5:10,:,-1].T
    _,_,term,_=signal(network[:,5:10])
    fact=term[:,:,0].T
    readings=(np.sign(signal_[:,0:1]),signal_[:,:1],np.sign(signal_[:,:2]),
              np.sign(signal_),output[:,:1],first[:,:1],fact[:,:1],report[:,5:6])
    # A single bit per new position. Vary the posted price sign
    # independently of the offer instead of revealing actual magnitudes.
    rng=np.random.default_rng([99157,n,k])
    unit=rng.choice([-1.,1.],(len(signal_),1))
    probes=[np.sign(signal_[:,:1]-u*unit) for u in (.08,.30,.70)]
    # Keep the total number of decisions fixed also for repeated requests
    # with three posted price levels or three independent students.
    prices=np.array([-.30,0.,.30])
    separate=np.sign(pred[0,:3,5].T)
    extra=tuple([*probes,np.sign(signal_[:,:1]-prices),separate,np.sign(signal_[:,:1])])
    readings=(*readings,*extra)
    assert len(readings)==len(SOURCES)-5
    where=np.arange(n*n).reshape(n,n)[1:-1,1:-1].ravel()
    mid=[(n//2+j)*n+n//2+i for i in (-1,0) for j in (-1,0)]
    valid=np.isin(np.arange(n*n),where[~np.isin(where,mid)])
    scores=[]
    for count in TRAINING:
        facts=[]
        for key,q in zip(SOURCES,readings):
            # Signed decisions and arbitrary score units are both usable.
            # No centering. Take magnitudes before pooling teachers.
            use=count//3 if key in ('stack','independent') else count
            s=obs[:use]
            raw=q[:use]
            if key=='stack':
                raw=raw.mean(1,keepdims=True)
            z=raw/np.maximum(np.linalg.norm(raw,axis=0),1.e-12)
            coef=np.linalg.solve(s.T@s+np.eye(s.shape[1]),s.T@z)
            score=abs(coef).mean(1)
            if key=='pruned':
                score[~valid]=-1
            facts.append(np.argsort(-score,kind='stable')[:4])
        facts.extend([blind,secret,blind,blind,blind])
        scores.append(facts)
    return np.stack(scores)


def bounds(y,where):
    h=y[...,where]
    return (h==1).sum(-1),4-(h==-1).sum(-1)


def generic(y,corners,n):
    # Probability that the two intervals would be disjoint under a
    # uniformly sampled set of eligible hidden locations. Hypergeometric.
    pos=np.arange(n*n).reshape(n,n)[1:-1,1:-1].ravel()
    mid=[(n//2+j)*n+n//2+i for i in (-1,0) for j in (-1,0)]
    where=pos[~np.isin(pos,mid)]
    low,hi=bounds(y,corners)
    x=(y[...,where]==1).sum(-1)
    z=(y[...,where]==-1).sum(-1)
    def value(a):
        return np.array([comb(q,a)*comb(len(where)-q,4-a)/comb(len(where),4)
                         for q in range(len(where)+1)])
    probability=0.
    for j in range(5):
        h=value(j)
        probability+=h[x]*(j>hi)+h[z]*(4-j<low)
    assert (probability<=1+1.e-10).all() and (probability>=0).all()
    return probability


def inspect(y,corners,secret,which,outcome,detail,n):
    y=y.reshape(PANEL,2*LIMIT,-1)
    lo,hi=bounds(y,corners)
    a,b=bounds(y,secret)
    safe=np.maximum(a-hi,lo-b)>0
    visible=((outcome<lo[...,None])|(outcome>hi[...,None])).mean(-1)
    partial=detail.mean(-1)
    assert np.all(visible[safe]==1) and (visible<=partial).all()
    base=generic(y,corners,n)
    acc=[]
    for group in which:
        row=[]
        for key,proposed in zip(SOURCES,group):
            p,q=bounds(y,proposed)
            gap=np.maximum(p-hi,lo-q)
            # Prefer the largest claimed separation, then largest expected
            # excess using half credit for unknown cells. Ties choose first.
            margin=np.maximum(.5*(p+q)-hi,lo-.5*(p+q))
            order=gap*10+margin
            guard=gap>0
            score=len(np.intersect1d(proposed,secret))/4.
            if key in ('blind','occupied','random'):
                order={'blind':base,'occupied':lo-(hi-lo)*10,'random':np.zeros_like(p)}[key]
                guard=np.zeros_like(safe)
                score=0.
            choices=[]
            for size in BUDGET:
                j=np.argmax(order[:,:2*size],1)
                ids=(np.arange(PANEL),j)
                looks=guard[ids]
                assured=safe[ids]
                yes,full=visible[ids],partial[ids]
                # Only ask if rule can be certified, or always ask.
                # An affirmative response is impossible under the ordinary
                # board, even if the proposed set is wrong.
                vals=[score,looks,looks&assured,looks&~assured,assured,yes,full,yes*looks,
                      full*looks,safe[:,:2*size].any(1),(1.-yes)*looks,1.-yes,
                      (base[ids]>0),full*(base[ids]>0),base[ids]]
                choices.append([np.mean(v) for v in vals])
            row.append(choices)
        acc.append(row)
    data=np.array(acc)
    assert data.shape==(len(TRAINING),len(SOURCES),len(BUDGET),len(COUNTS))
    return data


def study(d,n,k):
    with np.load(d/'hearing.npz') as h:
        y,corners,secret=[h[q] for q in ['y','outer','labels']]
        outcome=h['result'][1].reshape(PANEL,2*LIMIT,TRIALS)
        detail=h['detail'][1].reshape(PANEL,2*LIMIT,TRIALS)
    obs,cash,goal,orig,actual=get(d)
    assert np.array_equal(orig,corners) and np.array_equal(secret,actual)
    arr,pred=bases(d)
    blind=slots(n,k+643)[1]
    nom=inventory(d,n,k,arr[:,1,-1],pred,obs,goal,secret,blind)
    result=inspect(y,corners,secret,nom,outcome,detail,n)
    np.savez(d/'evidence.npz',out=result,picks=nom)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        study(Path(sys.argv[1])/'tunnel'/str(n)/str(k),n,k)
        print(v,flush=True)
