"""P7-C012 · Codex GPT-6. Numerical checks and constructive experiments.
Supports arbitrary finite priors and benefits. The transport identity
requires identical benefits. All LP values are floating point checks.
"""
import numpy as np
from scipy.optimize import linprog

def solve(objective,**kw):
    x=linprog(-np.asarray(objective),method='highs',**kw)
    if not x.success:raise ValueError(x.message)
    return x.x,-x.fun


def match(p,q,b,c=None):
    """If no price is given, jointly optimize the price on each partition."""
    if np.ptp(b)==0:return (0.,b[0] if c is None else c,[])
    if c is None:
        u=np.unique(b)
        bins=zip(u[:-1],u[1:])
    else:bins=[(c,c)]
    r=p/q
    best=(0.,b.min() if c is None else c,[])
    for lo,hi in bins:
        s=np.sign(b-(lo+hi)/2.)
        edges=[(i,j) for i in np.where(s>0)[0] for j in np.where(s<0)[0]]
        if not edges:continue
        a=np.zeros((len(p),len(edges)+1))
        a[:,-1]=s*q
        for h,(i,j) in enumerate(edges):
            a[i,h]=a[j,h]=1.
        z,value=solve([abs(r[i]-r[j]) for i,j in edges]+[0.],
                      A_ub=a,b_ub=s*q*b,bounds=[(0.,None)]*len(edges)+[(lo,hi)])
        if value>best[0]:
            best=(value,z[-1],[(int(i),int(j),t) for (i,j),t in zip(edges,z[:-1])
                               if t>1.e-11 and abs(r[i]-r[j])>1e-11])
    return best


def independent(p,q,b,c):
    """A different upper bound that sees no pairing. Four statewise
    fractions (old decision, new decision) must sum to 1. Use weak
    obedience for the old groups and for each fine report.
    """
    n=len(p)
    qi=q*(b-c)
    pi=p*(b-c)
    m=np.eye(4)
    keep=np.vstack([m[0]+m[1],-m[2]-m[3],m[0],-m[1],m[2],-m[3]])
    obj=np.kron([0.,-1.,1.,0.],pi)
    return solve(obj,A_ub=np.kron(keep,qi),b_ub=np.zeros(6),
                 A_eq=np.tile(np.eye(n),(1,4)),b_eq=np.ones(n))[1]


def schedule(p,q,b,c,edges,e):
    """Two row-stochastic channels written state by message. Consecutive
    pairs of fine columns pool into a single coarse column.
    """
    assert 0.<e<1./3.
    n=len(p)
    r=p/q
    cap=q*abs(b-c)
    cells=[]
    for i,j,t in edges:
        h,l=(i,j) if r[i]>r[j] else (j,i)
        main,extra=np.zeros((2,n))
        main[h]=(1.-3.*e)*t/cap[h]
        main[l]=(1.-2.*e)*t/cap[l]
        extra[h]=2.*e*t/cap[h]
        cells.extend([main,extra])
    rem=np.ones(n)-np.sum(cells,axis=0)
    assert rem.min()>-1e-8
    for x in np.diag(rem.clip(min=0.)):
        cells.extend([x,np.zeros(n)])
    fine=np.array(cells).T
    assert np.allclose(fine.sum(1),1.)
    return fine[:,::2]+fine[:,1::2],fine


def bid(prob,benefit,k):
    a=prob@k
    x=(prob*benefit)@k
    return np.divide(x,a,out=np.zeros_like(x),where=a>0)


def bill(p,b,k,x,c,width=0.):
    """Expected net income with deterministic price, or uniform c±width."""
    if width==0:
        pay=(x>c).astype(float)
        return (p*(b-c))@k@pay
    z=x.clip(c-width,c+width)
    pay=(z-(c-width))/(2.*width)
    return (p*b)@k@pay-p@k@(pay*(c-width+z)*.5)


def gain(p,q,b,c,channels,width=0.):
    u,v=[bill(p,b,k,bid(q,b,k),c,width) for k in channels]
    return u-v


def audit():
    gen=np.random.default_rng(740531)
    err=np.zeros(4)
    for j in range(180):
        n=2+j%8
        p,q=gen.dirichlet(np.ones(n)*2,size=2)
        b=gen.random(n)
        if j%4==1:b=np.arange(n)%2+0.
        h,c,edges=match(p,q,b)
        err[0]=max(err[0],abs(h-independent(p,q,b,c)))
        if n==2:
            err[1]=max(err[1],abs(h-np.ptp(b)*abs(p[0]-q[0])))
        for price in [q@b,gen.uniform(b.min(),b.max()),c]:
            m,_,edges=match(p,q,b,price)
            err[2]=max(err[2],abs(m-independent(p,q,b,price)),m-h)
            ch=schedule(p,q,b,price,edges,1.e-5)
            err[3]=max(err[3],abs(gain(p,q,b,price,ch)-m))
            assert gain(q,q,b,price,ch)<1.e-7
    assert max(err[:3])<1.e-6 and err[-1]<4.e-5
    print('Maximum errors above oracle and limit gaps',err)
    b=np.array([1.,1.,0.,0.])
    p=np.array([.45,.05,.45,.05])
    q=np.full(4,.25)
    h,c,edges=match(p,q,b)
    assert np.isclose(h,.4) and np.isclose(c,.5)
    print('Four states: e, loss at price .50 and bands .01 .05 .15 .50, successor gain at .5')
    for e in [.0001,.01,.04,.1,.16,.21,.25,.29]:
        ch=schedule(p,q,b,c,edges,e)
        print(e,*[round(gain(p,q,b,c,ch,w),6) for w in [0.,.01,.05,.15,.5]],
              round(-gain(q,q,b,c,ch),6))


if __name__=='__main__':audit()
