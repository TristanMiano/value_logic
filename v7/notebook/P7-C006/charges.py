"""Geometry of ordinal and priced decisions for three schools.
Gradients have two coordinates with school 3's share implicit.
"""
from support import np
from senate import PANELS,EDGES,signs


def det(x,y):
    return x[...,0]*y[...,1]-x[...,1]*y[...,0]


def norm(x):
    return np.max(abs(x),axis=-1).clip(min=0) if x.shape[-1]==3 else np.maximum(
            np.max(abs(x),axis=-1),abs(x.sum(-1)))


def slopes(u):
    # ... x clients x 3 schools
    return u[...,:2]-u[...,2:3]


def closed(u):
    # ... x 3 clients x 3 schools
    x=slopes(u)
    a=np.roll(x,-1,-2)-x
    area=det(a[...,0,:],a[...,1,:])
    b=np.roll(a,-1,-2)
    # For vertices ordered counterclockwise, take the clockwise
    # rotation of the directed edge opposite each vertex.
    v=np.stack((b[...,1],-b[...,0]),axis=-1)*np.sign(area)[...,None,None]
    lengths=norm(v)
    total=lengths.sum(-1)
    mask=abs(area)>1e-13
    m=np.maximum(1e-16,total)
    radius=abs(area)/m
    weights=lengths/m[...,None]
    w=(weights[...,None]*x).sum(-2)
    moves=v/m[...,None,None]
    # Explicit repair when the triangle collapses.
    mid=np.median(x,axis=-2)
    w=np.where(mask[...,None],w,mid)
    r=np.where(mask,radius,0.)
    return r,w,moves,mask


def loss(u,d):
    # Reservations per physical move, without normalization.
    return np.median(d@slopes(u).swapaxes(-1,-2),axis=-1)


def travel(u,d,target=None):
    if target is None:
        target=u
    steps=norm(d)
    reference=loss(u,d)
    truth=loss(target,d)
    total=steps.sum(-1)
    return dict(asked=reference.sum(-1),available=truth.sum(-1),
                rebate=np.maximum(-reference,0.).sum(-1),
                positive=(reference.min(-1)>1.e-10),
                movement=total)


def price_errors(u):
    # All extreme directions: pure switches and tied prices. No need to
    # include both signs when the objective is absolute error.
    r,w,moves,mask=closed(u)
    v=slopes(u)
    ties=np.roll(v,-1,axis=-2)-v
    dirs=np.stack((ties[...,1],-ties[...,0]),-1)
    unit=dirs/np.maximum(norm(dirs)[...,None],1.e-12)
    pure=np.broadcast_to(EDGES[:,:2],unit.shape)
    probes=np.concatenate([unit,pure],axis=-2)
    median=loss(u,probes)
    ws=np.concatenate([v,w[...,None,:],v.mean(-2,keepdims=True)],axis=-2)
    errs=abs(probes@ws.swapaxes(-2,-1)-median[...,None]).max(-2)
    assert abs(errs[...,3]-r).max()<2.e-10
    return r,errs[...,:3],errs[...,4]


def linear(u):
    """Uniform directions in the Euclidean plane of three zero-sum shares."""
    v=u-u.mean(-1,keepdims=True)
    cnt=np.sqrt((v*v).sum(-1,keepdims=True))
    v/=np.maximum(1.e-15,cnt)
    a,b=np.roll(v,-1,-2),np.roll(v,1,-2)
    angle=np.arccos((a*b).sum(-1).clip(-1.,1.))/np.pi
    # dis_i + dis_j = angle between i and j. angle indexed by omitted row.
    dissent=.5*angle.sum(-1,keepdims=True)-angle
    return dissent


def comparison(u,dirs):
    g=dirs@slopes(u).swapaxes(-2,-1)
    vote=np.median(g,axis=-1)
    mean=g.mean(-1)
    errors=(1.-np.sign(vote)[...,None]*np.sign(g))*.5
    return dict(mean=(.5-.5*np.sign(vote)*np.sign(mean)).mean(-1),
            one=errors.mean(-2).min(-1),
            change=errors.mean(-2).max(-1),
            votes=vote,directions=g)
