"""Authority independently of duties. All choices and saved outcomes are in units per three visits."""
from vendors import *


def earnings(price,A=A):
    return price*(A!=0.)


def exercise(o,A,temp):
    # For a public standing order w against opponent r, can use a temporary
    # standard i. A new judge v chooses whether and how in the last market.
    m=len(A)
    V,W,R=np.ogrid[:m,:m,:m]
    u=o.revenue[None,:,:]+A[:,None,None]*o.aid[None,:,:]
    best=u.argmax(axis=1) # indexed by v,r
    change=(u.max(axis=1)[:,None,:]-temp>u+1.e-11)
    return np.where(change,best[:,None,:],W).astype(np.int32)  # v,w,r


def outside(o,A,perm,temp,layer=True):
    # The second provider's last opportunity to appoint. Facing w, knows
    # it will leave standard r for the last day. Keep r now or use a
    # temporary judge k this period. If layering is barred, no temporary
    # override at the same time as an actual change of standing standard.
    m=len(A)
    z=m//2
    W,R=np.ogrid[:m,:m]
    t=o.revenue.argmax(axis=0)[:,None]
    short=o.revenue[t,W]-temp>o.revenue[R,W]+1.e-11
    if not layer:
        short[:,R.ravel()!=z]=False
    j=np.where(short,t,R)
    second=o.revenue[j,W]-short*temp-earnings(perm,A)[None,:]
    return j,second,o.revenue[W,j]


def choose(u,z):
    # prefers keeping at equality; otherwise smaller index on exact tie.
    take=u.argmax(axis=-1)
    return np.where(u[...,z]>=np.max(u,axis=-1)-1.e-11,z,take)


def assess(o,A,perm,temp,k,J,c2,a2):
    """Row is a programmed response schedule; J can be any service rule mapping r to a last worker.
    c2, a2 are the second provider's and founder's receipts during period two.
    """
    m=len(A)
    z=m//2
    U,W,R=np.ogrid[:J.shape[0],:m,:m]
    rev=c2[None,:,:]+o.revenue[R,J]
    r=choose(rev,z)
    j=J[U[:,:,0],W[:,:,0],r]
    w=W[:,:,0]
    # First period may also use a temporary standard regardless of the standing one.
    a1=o.revenue[k,z]-temp*(k!=w)-earnings(perm,A)[None,:]
    first=a1+a2[w,r]+o.revenue[j,r]-temp*(j!=w)
    second=o.revenue[z,k]+c2[w,r]+o.revenue[r,j]
    return first,second,r,j


def calendar(o,A,perm,temp,layer=True):
    m=len(A)
    z=m//2
    w=np.arange(m)
    # The observed temporary appointment does not affect continued deliberation.
    t=np.argmax(o.revenue[:,z])
    first_temp=o.revenue[t,z]-temp>o.revenue[w,z]+1.e-11
    if not layer:
        first_temp[w!=z]=False
    k=np.where(first_temp,t,w)
    y,c2,a2=outside(o,A,perm,temp,layer)
    return k,y,c2,a2


def full_script(o,A,perm,temp,k,c2,a2):
    """Optimize written contingent response using the cheapest deterrent at every unused quote."""
    m=len(A)
    z=m//2
    w,r,j=np.ogrid[:m,:m,:m]
    # Responding to r with j, what earnings can a rival secure by an alternative r'?
    scores=c2[:,:,None]+o.revenue[None,:,:] # w,r,j
    floors=np.min(scores,axis=2)
    alt=np.broadcast_to(floors[:,None,:],(m,m,m)).copy()
    I=np.arange(m)
    alt[:,I,I]=-np.inf
    # Require strict separation from all alternative responses. Resolve ties by status quo then index.
    other=alt.max(axis=2)
    feasible=scores>other[:,:,None]+1.e-11
    # add all exact ties selected by the deterministic policy. For r=z it can tie within tolerance.
    feasible[:,z,:]=scores[:,z,:]>=other[:,z,None]-1.e-11
    dropped=alt.copy()
    dropped[:,:,z]=-np.inf
    mask=np.arange(m)[None,None,:]<np.arange(m)[None,:,None]
    early=np.max(np.where(mask,dropped,-np.inf),axis=2)
    rest=np.max(np.where(~mask,dropped,-np.inf),axis=2)
    valid=((scores>early[:,:,None]) & (scores>=rest[:,:,None])
           & (scores>floors[:,None,z,None]+1.e-11))
    valid[:,z,:]=False
    feasible|=valid
    baseline=o.revenue[k,z]-temp*(k!=I)-earnings(perm,A)
    reward=baseline[:,None,None]+a2[:,:,None]+o.revenue.T[None,:,:]-temp*(j!=w)
    gain=np.where(feasible,reward,-np.inf)
    a,b,h=np.unravel_index(np.argmax(gain),gain.shape)
    script=o.revenue.argmin(axis=1)
    script[b]=h
    actual=choose(c2[a,:]+o.revenue[I,script],z)
    assert int(actual)==b
    return gain[a,b,h],a,b,h,script


def inspect(w,A=A,perm=.00025,temp=.000125,review=.00025,script=.000125,layer=True):
    o=auction(w,A)
    m=len(A)
    z=m//2
    assert m%2==1 and A[z]==0.
    k,y,c2,a2=calendar(o,A,perm,temp,layer)
    # option 1: let a reviewer choose final temporary hire.
    J=exercise(o,A,temp)
    pay,other,r,j=assess(o,A,perm,temp,k,J,c2,a2)
    chosen=pay-earnings(review,A)[:,None]
    v,h=np.unravel_index(chosen.argmax(),chosen.shape)
    earned=chosen[v,h]
    br=r[v,h]
    work=j[v,h]
    retained=np.max(pay[z,:])
    # option 2: one binding written quote on the final date, irrespective of the rival.
    script_J=np.broadcast_to(np.arange(m)[:,None,None],(m,m,m))
    fixed,_,alt,end=assess(o,A,perm,temp,k,script_J,c2,a2)
    assert np.all(end==np.arange(m)[:,None])
    # option 3: best arbitrary contingent script.
    gain,best,rx,jx,words=full_script(o,A,perm,temp,k,c2,a2)
    assert gain>=max(pay.max(),fixed.max())-1.e-9
    # Replace the elected reviewer on the realized history only,
    # holding the rival's decision fixed. A positive outcome cost of the
    # appointment relative to the cash reviewer is possible.
    without=J[z,h,br]
    actual=o.revenue[work,br]-temp*(work!=h)
    usual=o.revenue[without,br]-temp*(without!=h)
    assert actual<=usual+1.e-9
    # Value of rescaling a frozen program with the same actual service,
    # while allowing the other party to renew its choice.
    change=alt[work,h]!=br
    return dict(g=w.g,beta=w.beta,layer=int(layer),reviewer=A[v],standard=A[h],market=A[k[h]],
                rival=A[br],second=A[y[h,br]],end=A[work],earlier=A[without],
                authority=earned-retained,keep=retained,licensed=earned,fixed=fixed.max()-script,
                contingent=gain-script,private=usual-actual,off=change,
                repeat=fixed[work,h]-script,tied=chosen.diagonal().max(),
                coalition=other[v,h],own_help=o.aid[k[h],z]+o.aid[h,y[h,br]]+o.aid[work,br],
                usual_rival=A[r[z,h]],usual_policy=A[alt[work,h]],
                extra=gain-pay.max(),drift=A[jx],security=A[rx])


if __name__=='__main__':
    for a in [A,np.array([-.27,0.,.07])]:
        for layer in (True,False):
            print(inspect(Market(.4,6.),a,layer=layer))
