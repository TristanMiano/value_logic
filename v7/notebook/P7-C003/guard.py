"""Track whole families of possible ordinary replies, one cone at a time.
P7-C003 · Codex (GPT-6). Exploratory floating-point evaluation."""
from itertools import combinations
from pathlib import Path
import sys
import numpy as np
from habitat import Panel,PAIRS,prices,PRICE,SCALE
from measure import table
from functools import lru_cache


@lru_cache(None)
def incidence(pattern):
    covers=[]
    for tr in combinations(range(12),3):
        z=set(tr)|{(j+1)%12 for j in tr}
        if len(z)==6:
            covers.append(z)
    for tr in combinations(range(12),3):
        z=set(tr)|{(j+1)%12 for j in tr}
        if not any(z<=k for k in covers):
            covers.append(z)
    groups=[k for k in covers if not any(k<z for z in covers)]
    assert all(any(set(q)<=k for k in groups) for q in pattern)
    return np.array([[not set(q)<=k for q in pattern]+[False] for k in groups])


def all_p(p,a):
    mask=incidence(tuple(p.supports))
    ok=(p.c@a).min(1)>-1.e-9
    y=np.concatenate([p.p@a,np.zeros((1,8))])
    d=p.dist(y,a)
    d[:-1][~ok]=np.inf
    best=np.where(mask,np.inf,d).argmin(1)
    return y[best]


def proof(p,r,g,cash,verbose=False):
    s=.8
    norm=lambda x:np.sqrt(p.dist(x,0.))
    t=s*r+.2*g
    # A saturated action cannot be affordable for either sale, or a
    # best reply on the subsequent ordinary path (comparison to g).
    assert 2*(s+(1.-s)*np.sqrt(2.))*norm(r-g)<8*np.sqrt(p.law.min())
    base=2*p.dist(t,r)-cash/SCALE
    m=all_p(p,g)
    floor=norm(g-m)
    first=all_p(p,t)
    last=all_p(p,t+s*(t-r))
    # Necessary for an affordable z=P_K(t+s(t-r)+s(y-t)).
    center=(s*s*first+last)/(1+s*s)
    left=base-p.dist(t,first)-p.dist(first,last)/(1+s*s)
    rad=s/np.sqrt(1+s*s)*np.sqrt(left.clip(0))
    radius=np.where(left>=-1.e-11,norm(center-m)+rad+1.e-9,-1.)
    admissible=radius>=0.
    if not np.any(admissible):
        return dict(eligible=0,forced=0,safe=0,reached=0,initial=0)
    # The distance from g to the projection's affine span is a
    # lower bound, so use the triangle inequality unless the displacement
    # is orthogonal to the entire cone.
    hi=(norm(center-g)+rad)**2
    mask=incidence(tuple(p.supports))
    for i in np.flatnonzero(admissible):
        # The centered coefficient spans are independent of the target.
        # Every possible displacement belongs to the sum of their images.
        mats=p.p[~mask[i,:-1]]
        dirs=np.hstack(mats) if len(mats) else np.zeros((8,1))
        left_vec,sing,_=np.linalg.svd(dirs*np.sqrt(p.law)[:,None],full_matrices=False)
        a=norm(center[i]-g)**2
        b=np.linalg.norm(left_vec[:,sing>1.e-10].T@((center[i]-g)*np.sqrt(p.law)))
        hi[i]=a+rad[i]**2+2*b*rad[i]+1.e-11
    top=hi[admissible].max()
    feasible=floor**2<=top+1.e-10
    limits=np.sqrt(np.maximum(top-floor**2,0.))
    initial=admissible.sum()
    records={}
    for rep in range(80):
        old=radius.copy()
        for i in np.flatnonzero(old>=0.):
            if i not in records:
                # Possible next targets lie in the ball about mid.
                mid=s*m[i]+.2*g
                y=all_p(p,mid)
                records[i]=(norm(y-mid),norm(y-m))
            cost,change=records[i]
            # The narrow comparison s*z+(1-s)*m_i is always feasible.
            keep=feasible&(cost<(1-s)*floor[i]+s*old[i]+1.e-10)
            bound=np.minimum(change+s*old[i]+1.e-10,limits+1.e-8)
            radius[keep]=np.maximum(radius[keep],bound[keep])
        if verbose:
            print(rep,[(k,round(floor[k],5),round(radius[k],5)) for k in np.flatnonzero(radius>=0)][:10])
        if (floor[radius>=0.]<1.e-6).any():
            break
        if (radius-old).max()<1.e-10:
            break
    # Only claim a barrier if one fixed collection of enlarged balls
    # passes the closure test. The iteration just proposes the radii.
    sel=radius>=0.
    rr=radius+1.e-6
    safe=floor[sel].min()>1.e-5
    for i in np.flatnonzero(sel):
        if not safe or i not in records:
            safe=False
            break
        cost,change=records[i]
        keep=feasible&(cost<(1-s)*floor[i]+s*rr[i]+1.e-10)
        bound=np.minimum(change+s*rr[i],limits+1.e-8)
        if (keep&(~sel|(bound>=rr-1.e-10))).any():
            safe=False
            break
    return dict(eligible=1,forced=0,safe=int(safe),reached=sel.sum(),initial=initial)


def sample(work,group,j,show=False):
    with np.load(work/f'habitat_{group}.npz') as data:
        u,base,site,w,traffic=(data[k] for k in ('u','base','site','w','traffic'))
    sl=slice(j*2,j*2+2)
    x=prices(w[sl]/3,base[j],site[j])
    g=prices(u[sl]/3,base[j],site[j])
    p=Panel(base[j],site[j],traffic[j],.95)
    for _ in range(168):
        z=p.nearest(.8*x+.2*g)
        if p.dist(x,z).max()<1.e-22:
            break
        x=z
    result=[]
    for i in range(2):
        if p.dist(x[i],g[i])<1.e-10:
            continue
        for fee in (PRICE,0.):
            case=proof(p,x[i],g[i],fee,show)
            result.append(dict(group=group,pair=j,index=i,fee=fee,**case))
    return result


if __name__=='__main__':
    root=Path(sys.argv[1])
    if sys.argv[2:]:
        for group in map(int,sys.argv[2:]):
            rows=[]
            for i in range(PAIRS):
                rows.extend(sample(root,group,i))
            np.savez(root/f'guard_{group}.npz',**{k:np.array([r[k] for r in rows]) for k in rows[0]})
    else:
        rows=[]
        for group in [5,6,3,4]:
            with np.load(root/f'guard_{group}.npz') as f:
                for fee in (PRICE,0.):
                    take=f['fee']==fee
                    rows.append(dict(group=group,fee=fee,n=take.sum(),
                        **{k:int(f[k][take].sum()) for k in ['eligible','safe']}))
        table(root,'guard',rows)
