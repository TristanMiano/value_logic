"""Do independent chains recover the same direction, strength and decisions?"""
from distill import *
from corners import terms

TRACK = ('input','output','a','b','score','first','cos','last','clear','capture',
         'earn','share','strength','size','difference','same','agree','opposed',
         'negA','negB','disagree','rate','plus','minus','paid','basis','price',
         'tiny','alignment','a_cos','b_cos')


def route(arr,y):
    x=arr[0]
    w=starter(x,y)
    link=np.broadcast_to(np.eye(WIDTH),(len(x),WIDTH,WIDTH))
    for u,v in zip(arr,arr[1:]):
        link=(trans(inner(v))@inner(u))@link
    b,s,t=np.linalg.svd(link,full_matrices=False)
    pre=x@w
    arrive=arr[-1]@(link@w)
    origin=x@t[:,0,:,None]
    end=arr[-1]@b[:,:,:1]
    orientation=t[:,:1,:]@w
    return pre,arrive,origin,end,orientation[:,0],s


def mean(v):
    return v.mean(1)


def similarity(x,y):
    return prod(normal(x),normal(y))*x.shape[1]


def compare(a,b,y,obs,corner):
    f,p,q,w,x,s = a
    g,r,v,z,t,l = b
    I,J=out(f),out(g)
    A,B=out(p),out(r)
    H,K=out(w),out(z)
    delta=out(obs[None,:,28:29])
    signal=similarity(H,delta)
    match=similarity(K,delta)
    sign0=np.sign(signal*x)
    sign1=np.sign(match*t)
    joint=.5+.5*np.sign(A)*np.sign(B)
    in0=sq(inner(p))
    in1=sq(inner(r))
    hit=corner[SEEN:]==1
    plain=corner[SEEN:]==0
    score=(profit(A,y[SEEN:])+profit(B,y[SEEN:]))/2
    former=(profit(I,y[SEEN:])+profit(J,y[SEEN:]))/2
    mixed=.5+.5*np.sign(I)*np.sign(J)
    # A fixed transaction at an independent random sign costs .25
    # initial RMS. Record agreement on paying that cost, and whether
    # either side still offers to pay at least this much.
    cashA=np.sign(A-.25)
    cashB=np.sign(B-.25)
    sale=.5*(A>.25)+.5*(A<-.25)
    sale2=.5*(B>.25)+.5*(B<-.25)
    common=(np.sign(A)==np.sign(B))&(sale>0)&(sale2>0)
    alignment=(s[:,0]**2/(s*s).sum(1)+l[:,0]**2/(l*l).sum(1))/2
    rows=[abs(similarity(out(q),out(v)))[:,0],abs(similarity(H,K))[:,0],
          abs(signal[:,0]),abs(match[:,0]),mean(score),mixed.mean((1,2)),
          mean(similarity(A,B)),joint.mean((1,2)),joint[:,plain].mean((1,2)),
          joint[:,hit].mean((1,2)),mean(former),mean(score-former),
          mean((in0+in1)/2),mean((norm(A)+norm(B))/2),
          mean(sq(A-B)),mean(sign0==sign1),mean((sign0==1)&(sign1==1)),
          mean((sign0==-1)&(sign1==-1)),mean(sign0==-1),mean(sign1==-1),
          mean(sign0!=sign1),.5+prod(cashA,cashB).mean(1)/2,
          mean((sign0==1)|(sign1==1)),mean((sign0==-1)|(sign1==-1)),
          (sale+sale2).mean((1,2)),common.mean((1,2)),
          mean(sq(I-J)),mean((in0<.01)&(in1<.01)),alignment,
          mean(similarity(I,A)),mean(similarity(J,B))]
    assert len(TRACK)==len(rows) and hit.sum()>0
    return np.stack(rows,-1)


def run(folder):
    arr,y,b=data(folder)
    obs,corner=terms(folder)
    # Matched jobs, two sets of six cohorts including distinct founders.
    # The thirteenth cohort is unused. A separate orientation is needed
    # for each chain. Compare also with what one independent pair does.
    stats=[]
    for k in (1,2,6):
        a,b=route(arr[:k],y),route(arr[6:6+k],y)
        stats.append(compare(a,b,y,obs,corner))
    assert np.isfinite(stats).all()
    np.savez(folder/'lineages.npz',out=stats)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        run(Path(sys.argv[1])/'chain'/str(n)/str(k))
        print(v,flush=True)
