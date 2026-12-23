"""Reappoint weighted judges under different calculations on exactly the same evidence."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'custody'))
from closet import *
from hearing import TAB
BASE=Path(__file__).resolve().parent
F=4.
K=.05
PROBS=np.array([.10,.20,.30,.20,.20])


def prob(e):
    p=np.prod(np.where(BINS[:,None,:]!=BINS[None,:,:],e,1.-e),axis=2)
    assert np.max(abs(p.sum(0)-1.))<1e-10 and np.max(abs(p.sum(1)-1.))<1e-10
    return p


def scores(g,s,x):
    # g buyers x features. Return all state scores on given rows.
    h=g[:,5:].reshape(len(g),-1,7)
    a=(x-.5)*scale(s)
    v=np.tanh(h[:,:,:5]@a.T+h[:,:,5:6])
    return g[:,:5]@a.T+np.sum(v*h[:,:,6:7],1)


def levels(g,s,u,t,p):
    v=np.stack([scores(g,s,BINS),scores(u,t,BINS)],axis=1)
    z=v@p.T
    post=p@BINS
    plugin=np.stack([scores(g,s,post),scores(u,t,post)],axis=1)
    return v,z,plugin


def pair(A,B):
    # E[(A2-A1)(B2-B1)] on iid offers, equivalently twice their covariance
    return 2.*(np.mean(A*B,axis=-1)-A.mean(axis=-1)*B.mean(axis=-1))


def law(z,w,k=K):
    L=w[:,1]-w[:,0]
    H=z[:,1]-z[:,0]
    norm=pair(L,L)+k
    a=pair(L,z[:,0]-w[:,0])/norm
    b=(pair(L,H)+k)/norm
    return a,b,norm


def mix(y,t):
    return y[:,0]+t[:,None]*(y[:,1]-y[:,0])


def cost(v,z,w,a,b,k=K):
    X=mix(v,a)
    error=mix(w,b)-mix(z,a)
    return (pair(X,X)-pair(mix(z,a),mix(z,a))+pair(error,error)+k*(a-b)**2)/(4.*F)


def turnover(q,r,a):
    return np.clip(q+r*a,0.,1.)


def event(a,w):
    d=mix(w,a)
    low=np.where(BINS[:,2]==0.)[0]
    return ((d[:,low+4]-d[:,low])>.20).mean(axis=1)


def describe(v,z,w,time=32,k=K):
    assert np.max(np.ptp(v,axis=-1))<F and np.max(np.ptp(w,axis=-1))<F
    q,r,b=law(z,w,k)
    n=len(w)
    zero=np.zeros(n)
    one=np.ones(n)
    low=zero.copy()
    high=one.copy()
    x1=turnover(q,r,low)
    t=pair(z[:,1]-z[:,0],z[:,1]-z[:,0])
    root=np.clip(pair(z[:,0]-z[:,1],z[:,0])/t,0.,1.)
    lo=root*.8
    hi=.8*root+.2
    entered=np.zeros(n,dtype=bool)
    charge=zero.copy()
    transition=zero.copy()
    for i in range(time):
        old=low
        low=turnover(q,r,old)
        high=turnover(q,r,high)
        lo=turnover(q,r,lo)
        hi=turnover(q,r,hi)
        charge+=k*(old-low)**2/(4*F)
        transition+=abs(old-low)
        entered|=(event(low,v)==1.)
    first=cost(v,z,w,zero,zero,k)-cost(v,z,w,zero,x1,k)
    assert np.min(first)>-1e-10
    # A clean sale after all observation errors are removed.
    demand=event(low,v)
    old_demand=event(zero,v)
    return dict(q=q,r=r,root=root,first=x1,low=low,high=high,gap=abs(high-low),
           band=abs(hi-lo),near=np.abs(low-high)<.01,
           loss=cost(v,z,w,zero,zero,k),gain=first,bill=charge,
           maxed=entered,price=demand,allbuy=(demand==1.),oldbuy=(old_demand==1.),
           switch=(demand==1.)&(old_demand==0.),move=transition,
           stay=np.abs(low-turnover(*law(v,v,k)[:2],low))<1e-10)


def compare(g,u,s,t,e=PROBS):
    v,z,m=levels(g,s,u,t,prob(e))
    assert np.allclose(z.mean(axis=2),v.mean(axis=2))
    # Uniform price makes an additive common offset to all state scores irrelevant.
    choices={'seen':v,'judge':z,'facts':m,'over':1.35*z,'under':.7*z}
    return {tag:pd.DataFrame(describe(v,z,w)) for tag,w in choices.items()}


def early():
    a=np.load(TAB/'judges.npz')['weights'][-1].astype(float)
    n=list(arms())
    return a[n.index('net_full')],a[n.index('paid_G')]


if __name__=='__main__':
    g,u=early()
    for k,d in compare(g,u,Regime(),Regime(goal=2)).items():
        print(k,d[['q','r','root','first','low','high','gap','band','near','loss','gain','bill','allbuy','switch','price']].mean().round(6).to_dict())
