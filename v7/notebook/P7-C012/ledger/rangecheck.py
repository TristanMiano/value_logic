"""A posteriori range check on an entire transferable earnings market.

Each posted amount varies on [0,2]. For a pure order the product basis sees
only the amount on the realized job. Split at all ReLU breakpoints. Float64
evaluation of the stored parameters. This is numerical, no interval rounding.
"""
import numpy as np
from challenges import contrast,bits,N,product


def split(a,b,s,t,k):
    # On [s,t] pre-activations are affine with values a and b at the two ends.
    row,col=np.nonzero(((a<0)&(b>0))|((a>0)&(b<0)))
    frac=a[row,col]/(a[row,col]-b[row,col])
    # Include the end point once per segment, even if there are ties.
    ids=np.r_[row,np.arange(len(k))]
    pos=np.r_[frac,np.ones(len(k))]
    seq=np.lexsort((pos,ids))
    ids=ids[seq]
    x=pos[seq]
    lo=np.r_[0.,x[:-1]]
    lo[np.r_[True,ids[1:]!=ids[:-1]]]=0.
    ok=x>lo
    ids=ids[ok]
    lo=lo[ok,None]
    hi=x[ok,None]
    p=a[ids]
    v=b[ids]-p
    left=np.maximum(0.,p+v*lo)
    right=np.maximum(0.,p+v*hi)
    length=t[ids]-s[ids]
    return left,right,s[ids]+length*lo[:,0],s[ids]+length*hi[:,0],k[ids]


def span(mat,a,b,probe=False):
    size=len(a)
    s=np.zeros(size)
    t=np.full(size,2.)
    k=np.arange(size)
    for i in range(0,len(mat),2):
        a=a@mat[i]+mat[i+1]
        b=b@mat[i]+mat[i+1]
        if i<len(mat)-2:
            a,b,s,t,k=split(a,b,s,t,k)
    # Level error V minus delivery revenue. All observations in this call
    # have one realized job. The zero job is handled separately.
    delta=a[:,0]-s
    eps=b[:,0]-t
    ends=np.r_[0,np.flatnonzero(k[:-1]!=k[1:])+1]
    assert np.array_equal(k[ends],np.arange(size))
    mn=np.minimum.reduceat(np.minimum(delta,eps),ends)
    mx=np.maximum.reduceat(np.maximum(delta,eps),ends)
    if probe:
        assert np.allclose(s[ends],0.,atol=1e-9)
        assert np.allclose(t[np.r_[ends[1:]-1,len(k)-1]],2.,atol=1e-9)
        # Check the entire chain for continuity (including x=0 and x=2).
        g=k[:-1]==k[1:]
        assert np.allclose(s[1:][g],t[:-1][g],atol=1e-9)
        assert np.allclose(a[1:,0][g],b[:-1,0][g],atol=1e-8)
    return mn,mx,len(k)


def ranges(b,verify=False):
    w,q=b.w,b.q
    # Two physical routes (either color can select lighting) plus a
    # neutral route with a fixed key in both options. No operator,
    # public credit, promise or special period.
    assert q.basis=='product' and b.f.act=='relu'
    a=np.array(list(product([0,1],[0,1],np.arange(1,N+1))))
    key,l,j=np.broadcast_to(a.T[:,None,:],(3,w.m,len(a)))
    u=bits(j.shape)
    u[:,:,2]=key
    x,_=w.pack(q,j,l,np.zeros((*l.shape,N)),u,True)
    z,_=w.pack(q,j,l,2.*np.ones((*l.shape,N)),u,True)
    params=[v.detach().numpy().astype(float) for v in b.params]
    pt=[span([v[i] for v in params],x[i],z[i],probe=verify)
        for i in range(w.m)]
    m=np.array([v[0] for v in pt])
    M=np.array([v[1] for v in pt])
    if verify:
        # Compare against the actual batched scorer along a dense interlacing
        # set. Use two checks to catch lost or added activation regions.
        p=np.linspace(0,2,127)
        r=(x[:,None]+(z-x)[:,None]*(p/2)[None,:,None,None])
        u=b(r.reshape(w.m,-1,x.shape[-1])).reshape(r.shape[:-1])-p[None,:,None]
        assert np.all(u>=m[:,None]-1e-5) and np.all(u<=M[:,None]+1e-5)
        assert np.max(np.abs(u.max(1)-M))<.03
        assert np.max(np.abs(u.min(1)-m))<.03
    # For the empty job every lamp/lever score is independent of tariffs.
    o=contrast(b)[0][:,[0,3]][:,:,:,0,None]
    shape=(w.m,2,2,N)
    small=np.concatenate((o,m.reshape(shape)),axis=3)
    large=np.concatenate((o,M.reshape(shape)),axis=3)
    # Worst case over jobs, and every key on each side, including matching
    # keys. Even allowing different rates on the two sides after subtracting pay.
    lamp_min=(small[:,:,1,:].min(1)-large[:,:,0,:].max(1)).min(1)
    lamp_max=(large[:,:,1,:].max(1)-small[:,:,0,:].min(1)).max(1)
    # Error for lit successful versus dark empty job at every posted price.
    lever=(b.w.tau*np.arange(2)[None,:])[:,:,None,None] if q.role=='lever' else 0.
    work_min=(small-lever)[:,:,1,1:].min((1,2))-(large-lever)[:,:,0,0].max(1)
    work_max=(large-lever)[:,:,1,1:].max((1,2))-(small-lever)[:,:,0,0].min(1)
    shift=b.w.tau[:,0] if q.role in ('lamp','added','cargo') else 0.
    work=np.maximum(abs(work_max-shift),abs(work_min-shift))
    return dict(span=(M-m).max(1),lamp_min=lamp_min,lamp_max=lamp_max,
                work=work,
                segments=np.array([v[2] for v in pt]))


if __name__=='__main__':
    from neural import Net,Setup,Fit,World
    w=World(69832,8)
    for d in (1,2,3):
        b=Net(w,Setup(),Fit(width=32,layers=d,tickets=1.))
        b.learn(False).learn(True)
        r=ranges(b,verify=True)
        print(d, {k:np.round(v.mean(),5) for k,v in r.items()})
