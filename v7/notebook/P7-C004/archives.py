"""Markets for a successor's evidence. Generate actual outcomes, independent receipts."""
from pathlib import Path
import sys
import numpy as np
from invoices import N,H,MOMENTS,C
from curriculum import unit

OFFERS = ('keep','squares','light','middle','heavy','one_side','tags','third','record')
USES = ('six','two','same','own')
KINDS = ('opposite','normal','joint','reverse','intense')
COST = np.array([0,.10,.12,.17,.25,.38,.18,.29,.48])
SHIFT = np.array([.15,.4,.7,1.]) # twice first share minus one, either orientation
OUTCOMES = ('common','opposed','both','top','bottom')
EYE = np.eye(N)
STAR = np.eye(N)-1/N
V = np.linalg.eigh(STAR)[1][:,1:]


def solve(x,w,lam=1.e-9):
    xc = x-x.mean(1,keepdims=True)
    u = w-w.mean(1,keepdims=True)
    # Solve for several unknown contrasts; in small samples the null constant
    # is removed on output by the callers.
    q = xc.transpose(0,2,1).copy()
    g = q@xc
    return np.linalg.solve(g+lam*np.eye(q.shape[1]),q@u[:,:,None])[:,:,0]


def data(k,kind,sgn,batch=48,count=256,repeat=0):
    r = np.random.default_rng([76504,k,KINDS.index(kind),int(sgn>0),repeat])
    feats = r.normal(size=(3,batch,N))
    a,b,e = unit(feats-feats.mean(2,keepdims=True))*np.sqrt(N)
    if kind=='opposite':
        a = 1.45*sgn*b+.6*a
    if kind=='intense':
        a = .9*sgn*b+.85*a
    if kind=='joint':
        b *= .15
    f = a+b
    g = a-b
    rk = r.random((batch,count,N)).argsort(axis=2).argsort(axis=2)
    pairs = r.random((batch,count,N)).argsort(axis=2)[:,:,:3]
    r0 = np.take_along_axis(rk,pairs,2)
    active = np.take_along_axis(pairs[:,:,:2],r0[:,:,:2].argsort(2),2)
    shifted = np.take_along_axis(pairs,r0.argsort(2),2)
    i,j = active[:,:,1],active[:,:,0]
    i3,j3 = shifted[:,:,2],shifted[:,:,0]
    w = np.arange(batch)[:,None]
    first = f[w,i]
    last = g[w,j]
    sigma = .25
    eps = r.normal(size=(batch,count))
    var = np.full(first.shape,sigma**2)
    if kind=='reverse':
        d = (a[w,i]+a[w,j])*(b[w,i]-b[w,j])
        var += abs(d)-d
    if kind=='intense':
        var += .50**2
    noise = np.sqrt(var)*eps
    tilt = r.choice([-1.,1.],size=first.shape)
    z = r.choice([-1.,1.],size=rk.shape)
    t = np.arange(count)[None,:]
    W = .5*(first+last)+noise
    return dict(rk=rk,W=W,first=first,last=last,z=z,tilt=tilt,
                three=.5*(f[w,i3]+g[w,j3])+noise,
                Y=W+H*.5*(z[w,t,i]-z[w,t,j]),i=i,j=j,a=a,b=b)


def recover(d,kinds=OFFERS):
    rank,W = d['rk'],d['W']
    l = MOMENTS[rank]
    x = l@V/N
    b = solve(x,W)@V.T
    out = [np.stack((b*0,b),1)]
    s = np.sign(rank[:,:,:,None]-rank[:,:,None,:]).astype(float)
    fields = np.einsum('btij,bij->bti',s,b[:,:,None]-b[:,None,:])/(N*(N-1))
    u = solve(fields@V,(W-W.mean(1,keepdims=True))**2,.05)@V.T
    out.append(np.stack((u,b),1))
    t = d['tilt']
    p = np.concatenate([x*t[:,:,None],x,t[:,:,None]],2)
    for shift in SHIFT:
        # Regression in standardized coordinates. The last column allows
        # an unknown intercept of the contrast.
        fee = W+.5*shift*t*(d['first']-d['last'])
        co = solve(p,fee)
        out.append(np.stack([co[:,:N-1]@V.T/shift,co[:,N-1:-1]@V.T],1))
    z,Y = d['z'],d['Y']
    E = (Y-Y.mean(1,keepdims=True))**2
    M = np.einsum('bti,bt->bi',l*z,E-E.mean(1,keepdims=True))/W.shape[1]
    a = (M-M.mean(1,keepdims=True))*N*(N-1)/H/C/(N-2)
    other = solve(x,Y-H*(z*l).sum(2)/N)@V.T
    out.append(np.stack((a,other),1))
    from extremes import rank_weights
    w1,w2 = rank_weights(N,3)
    u = solve(np.concatenate((w1[rank]@V,w2[rank]@V),2),d['three'])[:,:2*N-2]
    out.append(u.reshape(-1,2,N-1)@V.T)
    hi,lo = EYE[d['i']],EYE[d['j']]
    z = solve(.5*np.concatenate(((hi+lo)@V,(hi-lo)@V),2),W)
    out.append(z.reshape(-1,2,N-1)@V.T)
    return np.stack(out,1)


def winners(v,method):
    a,b = v[:,:,0],v[:,:,1]
    hi,lo = a+b,a-b
    if method=='six':
        x = hi[:,:,:,None]+lo[:,:,None,:]-1.e6*EYE
        i,j = divmod(x.reshape(*a.shape[:2],-1).argmax(2),N)
        return EYE[i],EYE[j]
    if method=='two':
        ranks = b.argsort(kind='stable').argsort(kind='stable')
        return 2*ranks/(N*(N-1)),2*(N-1-ranks)/(N*(N-1))
    if method=='same':
        i = a.argmax(-1)
        return EYE[i],EYE[i]
    if method=='own':
        return EYE[hi.argmax(-1)],EYE[lo.argmax(-1)]
    raise ValueError(method)


def practice(d):
    a,b = d['a'],d['b']
    p,q = a+b,a-b
    raw = recover(d)
    assert np.max(abs(raw.mean(-1)))<1.e-6
    v = np.concatenate([raw,np.stack([a,b],1)[:,None]],1)
    result = []
    for scene in USES:
        high,low = winners(v,scene)
        ca = np.einsum('bti,bi->bt',high+low,a)*.5
        cb = np.einsum('bti,bi->bt',high-low,b)*.5
        scores = np.stack((ca,cb,ca+cb,np.einsum('bti,bi->bt',high,p),
                           np.einsum('bti,bi->bt',low,q)),-1)
        assert np.max(scores[:,:,2]-scores[:,[-1],2])<1.e-7
        result.append(scores)
    x,y = v[:,:,0],v[:,:,1]
    # Extra policies expose only functions of the delivered forecasts.
    # Include the published planning rule, and free changes of orientation
    # or emphasis if an end-user wants to recalibrate on earlier cases.
    for only in (-1.,-2.,0.,.5,1.,2.):
        up = x*only+y
        down = x*only-y
        for sign in [-1.,1.]:
            high,low = EYE[(up*sign).argmax(-1)],EYE[(down*sign).argmax(-1)]
            ca = np.einsum('bti,bi->bt',high+low,a)*.5
            cb = np.einsum('bti,bi->bt',high-low,b)*.5
            result.append(np.stack((ca,cb,ca+cb,np.einsum('bti,bi->bt',high,p),
                                    np.einsum('bti,bi->bt',low,q)),-1))
    return np.stack(result,1)


def study(work,k,blocks=4,batch=64,count=256,groups=KINDS):
    output = []
    for sky in groups:
        for sgn in [1,-1]:
            a = [practice(data(k,sky,sgn,batch,count,j)) for j in range(blocks)]
            output.append(np.concatenate(a))
    y = np.stack(output)
    root = Path(work)/'archives'
    root.mkdir(exist_ok=True)
    repeat_pair = np.concatenate([practice(data(k,'opposite',1,batch,count,j+241)) for j in range(blocks)])
    a = y.reshape(len(groups),2,*y.shape[1:])
    np.testing.assert_allclose(a[:,:,:,3],a[:,:,:,13],atol=1.e-7)
    np.savez(root/f'a{k}.npz',pay=a[:,:,:,:4].astype('f'),again=repeat_pair[:,:4].astype('f'),
             menus=a[:,:,:,4:,:,:][:,:,:,:,:,-2:].astype('f'))


if __name__=='__main__':
    for k in map(int,sys.argv[2:]):
        study(Path(sys.argv[1]),k)
