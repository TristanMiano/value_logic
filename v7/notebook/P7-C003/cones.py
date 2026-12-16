"""Enumerate all prices achievable by three arbitrary centered max features.
The eight sites are specified in relax_plan.md. P7-C003, Codex (GPT-6)."""
import numpy as np
from itertools import combinations,chain,permutations
from functools import lru_cache
from scipy.linalg import null_space

FOUNDER=np.array([2./3]*3+[.50]*3+[1.,.5])
WRONG=np.r_[FOUNDER[:6],.5,1.]


def quote(a):
    # ... by three vertex scores, zero sum per projection
    return np.concatenate([abs(a),.5*abs(np.roll(a,-1,-1)-np.roll(a,1,-1)),
                   a.max(-1,keepdims=True),-a.min(-1,keepdims=True)],axis=-1)


def inventory():
    rays=np.array(sorted(set(chain.from_iterable(permutations(v)
                    for v in ((-2,1,1),(2,-1,-1),(1,-1,0))))),float)
    assert rays.shape==(12,3)
    # First two coordinates give a linear chart on the zero-sum plane.
    phase=np.arctan2(rays[:,1],rays[:,0])
    rays=rays[np.argsort(phase)]
    assert np.allclose(quote(rays+np.roll(rays,1,axis=0)),
                       quote(rays)+quote(np.roll(rays,1,axis=0)))
    feasible=set()
    for a,b,c in combinations(range(12),3):
        face=sorted(set((a,b,c,(a+1)%12,(b+1)%12,(c+1)%12)))
        for count in range(2,len(face)+1):
            feasible.update(combinations(face,count))
    return rays,sorted(feasible)


def weights(f):
    return np.array([f/6.]*6+[(1.-f)*.5]*2)


@lru_cache(None)
def pieces(f):
    rays,masks=inventory()
    w=np.sqrt(weights(f))
    certificates=[]
    sizes=[]
    for mask in masks:
        s=rays[list(mask)]
        # Does some nonnegative combination center? A positive
        # dependence exists if the rays are not in a closed half-plane,
        # or if the only two rays are antipodes.
        m=len(s)
        if m>2:
            angles=np.arctan2(s[:,1],s[:,0])
            if np.max(np.diff(np.r_[angles,angles[0]+2*np.pi]))>=np.pi-1.e-12:
                continue
        basis=null_space(s[:,:2].T)
        if not basis.shape[1]:
            continue
        book=quote(s).T
        mat=w[:,None]*(book@basis)
        if np.linalg.matrix_rank(mat,tol=1.e-10)<mat.shape[1]:
            # On any such fiber move until one ray has zero coefficient.
            continue
        coefficients=basis@np.linalg.pinv(mat,rcond=1.e-12)*w
        assert np.max(abs(s.T@coefficients))<1.e-8
        certificates.append(np.pad(coefficients,((0,6-m),(0,0))))
        sizes.append(np.pad(book,((0,0),(0,6-m))))
    return np.array(certificates),np.array(sizes)


def projection(x,f):
    # Include the trivial program. If optima tie, take the first mask,
    # but report the maximum price spread across optimal images.
    c,q=pieces(f)
    a=(c.reshape(-1,8)@x.T).reshape(len(c),6,-1)
    valid=a.min(axis=1)>-2.e-10
    images=q@a
    diff=images-x.T[None,:,:]
    error=np.einsum('i,aij,aij->aj',weights(f),diff,diff,optimize=True)
    error[~valid]=np.inf
    error=np.concatenate([error,((x*x)@weights(f))[None]],axis=0)
    images=np.concatenate([images,np.zeros_like(x.T[None])],axis=0)
    mine=error.min(0)
    j=error.argmin(0)
    pick=images[j,:,np.arange(len(x))]
    ties=(error<mine[None]+1.e-12)
    i,k=np.where(ties)
    gap=abs(images[i,:,k]-pick[k]).max(initial=0.)
    # Prices are in units before multiplication by 8/9. A single clipped
    # coordinate would alone pay this loss or more in squared units.
    cap=np.min(weights(f)*(9.-x)**2,axis=1)
    assert x.max()<9. and np.min(cap-mine)>1.e-8
    return pick,mine,gap,(cap-mine).min()


if __name__=='__main__':
    print(len(inventory()[1]),len(pieces(.5)[0]))
    for f in [.03,.1,.25,.5,.75,.9,.99]:
        for k in range(5):
            x=WRONG.copy()[None]
            g=0.
            for j in range(20):
                t=.8*x+.2*FOUNDER
                if j<k:
                    x=t
                else:
                    x,e,gap,margin=projection(t,f)
                    g=max(g,gap)
            print(f,k,*(round(v,5) for v in (x[0,-2],x[0,-1],g)))
