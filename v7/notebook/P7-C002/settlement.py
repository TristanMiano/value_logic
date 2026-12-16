"""Ordinary accounting or deliberate acts recover one moment from two-way tables."""
import numpy as np

SIGNS=np.array([[1.,-1.],[-1.,1.]])


def force(v,high):
    # v[buyer, band, answer]. One chosen service per buyer.
    mid=np.array([[.25],[.75]])
    a=(v>mid).astype(float)
    p=np.column_stack((1-high,high))[:,:,None]*np.array([2/3,1/3])
    cost=np.abs(v-mid)*p
    flat=cost.reshape(-1,4).argmin(1)
    change=(a*SIGNS).sum((1,2))==0
    b=a.reshape(-1,4)
    b[change,flat[change]]=1-b[change,flat[change]]
    assert ((a*SIGNS).sum((1,2))!=0).all()
    return a


def reconstruct(rows,cols,total,z):
    return np.stack([total-rows-cols+z,cols-z,rows-z,z],axis=-1).reshape(*z.shape,2,2)


def display(n,s):
    # Clip the missing coordinate once, preserving the margins of the table.
    total=s.sum((-1,-2))
    rows=s[...,1,:].sum(-1)
    cols=s[...,1].sum(-1)
    low=np.maximum.reduce([np.zeros_like(total),rows+cols-total,
                           rows-n[...,1,0],cols-n[...,0,1]])
    high=np.minimum.reduce([rows,cols,n[...,1,1],n[...,0,0]-total+rows+cols])
    assert (low<high+1.e-6).all()
    z=s[...,1,1].clip(low,high)
    return reconstruct(rows,cols,total,z).clip(0,n)


def bill(n,rows,cols,total,earned,rate):
    # All arrays aggregate over a block. earned is total successes on purchases.
    # Rows is Y=1 and upper band, cols is Y=1 and positive answer count.
    zero=reconstruct(rows,cols,total,np.zeros_like(total))
    residual=earned-(rate*zero).sum((-1,-2))
    delta=(rate*SIGNS).sum((-1,-2))
    # Use squared contrast as the effective sample fraction, saturating at one.
    w=np.minimum(1.,delta*delta)
    weighted=delta*residual/np.maximum(1.,delta*delta)
    x=w[:,None,None]
    return x*n,x*zero+weighted[:,None,None]*SIGNS

def projection(n,rows,cols,total,taken,earned):
    # Inputs are the allowed summaries. n and taken are cell counts.
    # No joint success count enters. Generic Q = (1,T,H,bought) projection.
    ns=n.clip(min=1)
    rate=taken/ns
    k=np.where((n>0).all((1,2)),1/(1./ns).sum((1,2)),0.)
    zero=reconstruct(rows,cols,total,np.zeros_like(total))
    alpha=-k*(zero*SIGNS/ns).sum((1,2))
    # Incomplete tables: a missing cell determines the fourth degree.
    alpha=np.where(k==0,(-zero*SIGNS*(n==0)).sum((1,2))/
                   np.maximum(1,(n==0).sum((1,2))),alpha)
    score0=zero+alpha[:,None,None]*SIGNS
    delta=(rate*SIGNS).sum((1,2))
    variance=(n*rate*(1-rate)).sum((1,2))
    denom=variance+k*delta**2
    h=np.divide(k*delta,denom,out=np.zeros_like(delta),where=denom>0)
    score=score0+(h*(earned-(rate*score0).sum((1,2))))[:,None,None]*SIGNS
    lost=k*(1-delta*h)
    return lost,score


def ridge(n,s,lost):
    # Solve (diag(n) - lost ss^T) mu = s_data using the scalar inverse update.
    d=SIGNS/n
    z=1.-lost*(1./n).sum((2,3))
    assert z.min()>0.
    adjustment=(lost/z)[:,:,None,None]
    mean=s/n+d*(adjustment*(s*d).sum((2,3),keepdims=True))
    effective=1/(1./n+d*d*adjustment)
    return effective,effective*mean.clip(.005,.995)
