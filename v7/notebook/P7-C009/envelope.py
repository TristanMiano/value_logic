"""Post-test lower & upper bounds on common price errors across all delivery laws."""
from mix import (np,sys,Path,table,check_finite,frozen,prepare,table_of_offers,
                 deck,initial,follow,predict,valuation,WIDTHS)
from scipy.optimize import linprog

COUNT=(3072,4096)
N=16


def constraints(n):
    # Restrict to mixtures of opposite deterministic outcomes.
    t=np.arange(n+1)/n
    m=np.eye(4)
    rows=np.vstack([(1-t[:,None])*m[i]+t[:,None]*m[j] for i,j in ((0,3),(1,2))])
    d=rows[:,1]+rows[:,3]
    b=rows[:,2]+rows[:,3]
    # Two centers, common endpoint values (first normalized to zero), full range.
    a=np.column_stack([np.tile(rows[:,1:],(2,1)),np.repeat(np.eye(2),len(rows),0)])
    bounds=np.c_[np.vstack([a,-a]),-.5*np.ones(4*len(rows))]
    return rows,d*b-rows[:,3],bounds


def solve(v,j,items):
    p,k,m=items
    y=(v@p.T+j[:,None]*k).reshape(-1)
    r=linprog([0.]*5+[1.],m,np.r_[y,-y],bounds=(None,None),
              options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
    assert r.success
    lo=r.fun
    raw=y-m[:len(y),:5]@r.x[:5]
    # Center errors can appear at both ends of a price difference.
    hi=max(lo,2*np.max(np.abs(raw)))+np.max(abs(j))/(2*N*N)
    assert lo+1.e-7>=np.max(abs(j))*.25
    assert np.max(np.abs(raw))<=lo/2+1.e-8
    return lo,hi


def one(seed,out,width,items):
    render=prepare(frozen(out,seed,width),seed,('panel',))
    p=table_of_offers(seed)
    h=render(p)
    hi,lo=deck(seed,h,p,'complete')
    start=initial(seed,render,2,'complete',0.)
    w=np.stack([follow(seed,r,start,h,p,hi,lo,mixes=COUNT) for r in range(2)],3)
    full=h[:,:,[1]]
    _,old=predict(full,w,0.)
    def corner(d,b):
        f=.5+.5*(d+b-d*b)
        return np.stack([valuation(full,w[:,:,:,i],d,b,d*b,f,0,False) for i in (0,1)],-1)
    values=np.stack([corner(*x) for x in ((0,0),(1,0),(0,1),(1,1))],-1)
    J=old[...,:2,1]-old[...,:2,0]+.5*old[...,:2,3]
    return np.array([[solve(v,j,items) for v,j in zip(each[0],beta[0])]
                     for each,beta in zip(values,J)])


def run(out):
    items=constraints(N)
    rows=[]
    for width in WIDTHS:
        samples=np.stack([one(k,out,width,items) for k in range(452000,452192)])
        check_finite(samples)
        for i,n in enumerate(COUNT):
            a,b=samples[:,i].T
            rows.append(dict(width=width,overlap=n,lower=a.mean(),upper=b.mean(),
                             certified=(b<=.05-1.e-7).mean(),possible=(a<=.05+1.e-7).mean(),
                             lowermax=a.max(),uppermax=b.max()))
    table(out,'envelope',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
