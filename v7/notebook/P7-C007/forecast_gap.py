"""Predict trade and willingness to pay at market closure from earlier active markets."""
import numpy as np

HARBORS=np.linspace(-1.5,1.5,9)


def unit(v):
    return v/np.linalg.norm(v,axis=-1,keepdims=True).clip(1.e-15)


def identify(x,bits):
    # Exact sign and index of strongest component; then three binary searches
    # to half width 2**(-bits), ties on equality decided consistently.
    z=x/np.max(abs(x),axis=-1,keepdims=True).clip(1.e-15)
    n=2**(bits-1)
    u=(np.minimum(np.floor(z*n),n-1)+.5)/n
    j=np.argmax(abs(x),axis=-1)
    np.put_along_axis(u,j[...,None],np.take_along_axis(z,j[...,None],axis=-1),axis=-1)
    return u


def design(grid):
    h,s=np.meshgrid(grid,[1.,-1.])
    return np.column_stack([np.ones(s.size),s.ravel(),h.ravel()])


def fit(d,obs,k=.99,steps=60,stable=False):
    # Model conditional on the old state. Fit directions, not absolute values.
    b=np.linalg.pinv(d)@np.arctanh(k*obs)
    f=unit(obs)
    pen=np.full((len(b),1,1),1.e-4)
    identity=np.eye(4)
    for j in range(steps):
        pred=np.tanh(d@b)
        direction=unit(pred)
        err=direction-f
        n=np.linalg.norm(pred,axis=-1,keepdims=True).clip(1.e-12)
        # Jacobian of normalized tanh w.r.t. the twelve free coefficients.
        layer=(identity-direction[...,None]*direction[...,None,:])*((1-pred**2)/n)[...,None,:]
        deriv=(layer[:,:,:,None,:]*d[None,:,None,:,None]).reshape(len(b),-1,12)
        gram=deriv.transpose(0,2,1)@deriv
        diff=deriv.transpose(0,2,1)@err.reshape(len(b),-1,1)
        damping=pen
        if stable:
            # Noisy replies can drive the inferred magnitude close to zero.
            damping=np.maximum(pen,1.e-12*np.max(abs(gram),axis=(1,2),keepdims=True))
        jump=np.linalg.solve(gram+np.eye(12)*damping,diff).reshape(b.shape)
        nxt=b-jump
        after=unit(np.tanh(d@nxt))
        take=np.sum((f-after)**2,axis=(1,2))<np.sum(err**2,axis=(1,2))
        b=np.where(take[:,None,None],nxt,b)
        pen=np.clip(pen*np.where(take,.38,6.)[:,None,None],1.e-16,10.)
    return b


def simulate(pop,context=.75,previous=1.,mix=None):
    if mix is None:
        mix=np.eye(4)
    pop=pop.copy()
    pop[:,:,6:]=pop[:,:,6:]@mix
    w=np.tanh(pop[:,:,0])
    for _ in range(8):
        w=np.tanh(pop[:,:,1]+np.einsum('nij,nj->ni',pop[:,:,2:6],w)+
                  pop[:,:,6]+previous*pop[:,:,7]+context*pop[:,:,9])
    # These weights remain hidden from the behavior-only forecasters.
    fixed=pop[:,:,1]+np.einsum('nij,nj->ni',pop[:,:,2:6],w)+pop[:,:,6]
    core=np.stack([fixed,pop[:,:,7],pop[:,:,9]],axis=1)
    return core


def example(pop,context=.75,bits=16):
    w=simulate(pop,context)
    mat=design(HARBORS)
    a=np.tanh(mat@w)
    h=np.array([1.,0.,context])
    target=np.tanh(h@w)
    v=identify(a,bits)
    b=fit(mat,v,k=.995)
    bp=fit(mat,v,k=.9)
    ratio=lambda x:x[:,1]/x[:,0]
    bad=abs(ratio(target)-ratio(np.tanh(h@b)))
    print(np.quantile(bad,[.25,.5,.8,.9,.95,.99,1]).round(5),np.mean(bad<.1))
    print('rep',np.quantile(abs(ratio(np.tanh(h@b))-ratio(np.tanh(h@bp))),[.5,.9,1]))
    return b


def decode(mat,obs,stable=False):
    first=fit(mat,obs,.995,stable=stable)
    second=fit(mat,obs,.9,stable=stable)
    def loss(w):
        return np.square(unit(np.tanh(mat@w))-unit(obs)).sum((1,2))
    return np.where((loss(first)<=loss(second))[:,None,None],first,second)


def read(t,h):
    # t: episodes x [bias, rate, harbor] x four recurrent units
    return np.tanh(np.array([[1.,0.,h],[1.,-.25,h]])@t)


def interpolate(candidates):
    return np.array([[.5,.5],[.375,.625]])@candidates


def forecast(pop,context,mix):
    mat=design(HARBORS)
    loc=np.isclose(mat[:,2],context)
    rules=simulate(pop,context,mix=mix)
    # Only this simulation step has access to the recurrent rule.
    reply=np.tanh(mat@rules)
    obs=reply[:,loc]
    actual=read(rules,context)
    signals=dict(internal=np.tanh(interpolate(np.arctanh(np.clip(obs,-1+1.e-15,1-1.e-15)))),
                 linear=interpolate(unit(obs)),naive=np.tanh(interpolate(np.arctanh(.995*identify(obs,18)))))
    for bits in (7,11,16):
        prices=through_choices(reply,bits)
        np.testing.assert_allclose(prices,identify(reply,bits),atol=1.e-12)
        signals['fit'+str(bits)]=read(decode(mat,prices),context)
        if bits==16:
            signals['alone']=np.tanh(interpolate(np.arctanh(.995*prices[:,loc])))
    return actual@mix,{k:v@mix for k,v in signals.items()}


def score(true,guess):
    # Price error limited to a width of four, including unit reversals.
    def book(v):
        a=v[...,1]/v[...,0].clip(1.e-10)
        b=v[...,2]/v[...,0].clip(1.e-10)
        return a.clip(-2,2),b.clip(-2,2),v[...,0]>0
    x,y,u=book(true)
    a,b,v=book(guess)
    err=np.where(u&v,abs(x-a),4.)
    miss=abs(x-y-a+b)
    view=np.where(u&v,miss,4.)
    take=(x>.35)&u
    old=(a>.35)&v
    strict=take&(x-y>.35)&(abs(y-np.array([0.,-.25]))<.2)
    test=old&(a-b>.35)&(abs(b-np.array([0.,-.25]))<.2)
    cosine=(unit(guess)*unit(true)).sum(-1)
    return dict(error=err.mean(1),good=(err<.05).mean(1),both=(err<.05).all(1),
                gap=view.mean(1),trade=(old==take).mean(1),
                identify=(test==strict).mean(1),rate=strict.mean(1),buy=take.mean(1),
                c=np.arccos(cosine.clip(-1,1)).mean(1)/np.pi,
                tight=(cosine>.999).mean(1))


def through_choices(weights,bits):
    """4 signs, 3 comparisons for the largest magnitude, then 3*bits useful calls.
    Any such query can be scaled to a unit comparison without changing its sign.
    """
    def response(offer):
        return (weights*offer).sum(-1)>=0
    candidates=np.eye(4)
    inputs=[np.where(response(v)[...,None],v,-v) for v in candidates]
    winner=inputs[0]
    for x in inputs[1:]:
        winner=np.where(response(winner-x)[...,None],winner,x)
    channels=[]
    for j in range(4):
        # Vectorization includes the fourth, redundant, channel, discarded below.
        test=winner[...,j]==0.
        lo=-np.ones(test.shape)
        hi=-lo
        for _ in range(bits):
            mark=(lo+hi)*.5
            high=response(candidates[j]-mark[...,None]*winner)
            lo,hi=np.where(high,mark,lo),np.where(high,hi,mark)
        channels.append(np.where(test,(lo+hi)*.5,winner[...,j]))
    return np.stack(channels,-1)
