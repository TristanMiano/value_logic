"""Post-test equilibrium alternatives over the 390625 award tables."""
from pathlib import Path
import sys

import numpy as np

from theorem import BLOCKS,VALUES,TYPES,table


def attained(t,x,b):
    """Mass of each possible report. x shape (tables, two blocks, four route types)."""
    k=np.arange(b)*80
    lo=x.min(1)*b
    hi=x.max(1)*b
    same=lo==hi
    num=np.maximum(0,np.minimum(hi[:,:,None],k+80)-np.maximum(lo[:,:,None],k))
    num[same]=(np.minimum(lo[same,None]//80,b-1)==k//80)
    p=num/np.maximum(hi-lo,1)[:,:,None]
    np.testing.assert_allclose(p.sum(-1),1.,atol=1.e-12)
    m=p.mean(1)
    value=(p.transpose(0,2,1)@((TYPES-5)/40))
    np.divide(value,4*m[:,:,None],where=m[:,:,None]>0,out=value)
    return m,value


def evaluate(t,x,b,shares):
    m,v=attained(t,x,b)
    r=m[:,:,None]*m[:,None,:]
    z=np.minimum(t*b//4,b-1)
    diff=(v[:,:,None,:]-v[:,None,:,:])
    freq=[]
    for j in (0,1):
        tags=z[:,1+2*j:5+2*j]
        counts=np.sum((tags[:,:,None]==np.arange(b)),1)
        e=(counts[:,:,None]*counts[:,None,:]-np.eye(b)[None,:,:]*counts[:,None,:])/12.
        freq.append(e)
    e=np.stack(freq,-1)
    out=[]
    for g in shares:
        mass=g*r[:,:,:,None]+(1-g)*e
        bid=np.divide(g*r[:,:,:,None]*diff,mass,out=np.zeros_like(diff),where=mass>0)
        # Under signed fees uniform on [-.25,.25], expected improvement
        # over a zero bid = sum(mass * bid^2), averaged over the roles.
        best=(mass*bid**2).sum((1,2,3))*.5
        point=(e*(bid>.04)).sum((1,2,3))*.5
        repeated=((diff**2)*r[:,:,:,None]).sum((1,2,3))*.5
        assert np.max(best-g*repeated)<1e-12
        out.append(np.column_stack([best,point,repeated]))
    return np.stack(out,1)


def all_tables(b,shares):
    ns=5**8
    values=np.zeros((ns,len(shares),3))
    entries=np.zeros((ns,8),int)
    for i in range(0,ns,4096):
        idx=np.arange(i,min(i+4096,ns))
        loc=np.column_stack([idx//625,idx%625])
        t=BLOCKS[loc].reshape(len(idx),8)
        x=VALUES[loc]
        values[idx]=evaluate(t,x,b,shares)
        entries[idx]=t
    return entries,values


def run(out,bins):
    rows=[]
    shared=(.01,.10,.25,.5,.75,.90,.99,1.)
    for b in bins:
        entries,values=all_tables(b,shared)
        for g,results in zip(shared,values.transpose(1,0,2)):
            top=results[:,0].max()
            wins=results[:,0]>=top-1e-10
            best=results[wins]
            example=entries[np.argmax(wins)]
            fully=np.abs(results[:,2]-.02)<1e-10
            comparable=(results[:,1]<1.e-8)
            rows.append(dict(bins=b,race=g,benefit=top,how_many=int(wins.sum()),
                             example=''.join(map(str,example)),
                             min_paid=best[:,1].min(),max_paid=best[:,1].max(),
                             intact=results[fully,0].max(),without=results[comparable,0].max(),
                             least_course=best[:,2].min(),highest_course=best[:,2].max()))
    table(out,'adaptive',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),[int(x) for x in sys.argv[2:]] or [4])
