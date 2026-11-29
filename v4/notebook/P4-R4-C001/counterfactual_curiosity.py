"""Sharp transport of the prompted report to an unobserved no-prompt block."""
import numpy as np
from scipy.optimize import linprog

from future_curiosity import original


def coupling(x,w,p,unprompted):
    levels,counts=np.unique(unprompted,return_counts=True)
    n,m=len(x),len(levels)
    eq=np.vstack((np.kron(np.eye(n),np.ones(m)),np.tile(np.eye(m),n)))
    masses=np.r_[w,counts/counts.sum()]
    oppose=np.maximum(x[:,None]-levels,0.)
    violation=(x[:,None]>levels).astype(float)
    def opt(cost,limit=None):
        extra={} if limit is None else dict(A_ub=oppose.reshape(1,-1),b_ub=[limit+1e-12])
        res=linprog(cost.ravel(),A_eq=eq,b_eq=masses,bounds=(0.,None),method="highs",**extra)
        if not res.success:
            raise ValueError(res.message)
        assert np.max(np.abs(eq@res.x-masses))<1e-7
        return res.fun
    least=opt(oppose)
    threshold=opt(violation)
    grid=np.unique(np.r_[0.,x,levels,1.])
    areas=[]
    for a,b in zip(grid[:-1],grid[1:]):
        z=(a+b)/2
        excess=max(0.,(unprompted<=z).mean()-w[x<=z].sum())
        areas.append((b-a)*excess)
    assert abs(least-sum(areas))<1e-8
    print("minimum necessary opposite-direction mean and probability",least,threshold)
    for t in (.25,.5,.75):
        selected=p>=t
        values=selected[:,None]*(levels[None,:]-t)
        perfect=opt(values,None),-opt(-values,None)
        constrained=opt(values,least),-opt(-values,least)
        loose=opt(values,least+.02),-opt(-values,least+.02)
        prompted=np.sum(w*selected*(x-t))
        unprompted_base=max(0.,unprompted.mean()-t)
        print(t,"no-information baseline, raw prompted policy, sharp no-prompt return intervals",
              unprompted_base,prompted,perfect,constrained,loose)


def main():
    d=original("2")
    d.columns=["f","y","group"]
    counts=d[d.group==1].groupby(["f","y"]).size().reset_index(name="n")
    x=counts.y.to_numpy()/100.
    p=counts.f.to_numpy()/100.
    w=counts.n.to_numpy()/counts.n.sum()
    other=d[d.group==2].y.to_numpy()/100.
    coupling(x,w,p,other)


if __name__=="__main__":
    main()
