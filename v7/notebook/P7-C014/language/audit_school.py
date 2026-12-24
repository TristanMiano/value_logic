"""Cross-check interval partitions, optimal forms and measured coverage."""
from functools import lru_cache
import numpy as np
from scipy.integrate import quad
from scipy.stats import hypergeom
import school as s


def dynamic(p,g,max_cells):
    p = sorted(p,reverse=True)
    n = len(p)
    @lru_cache(None)
    def value(left,budget):
        if left==n:
            return 0.
        if budget==0:
            return -np.inf
        return max(sum(p[left:right])*g[right-left-1]+value(right,budget-1)
                   for right in range(left+1,n+1))
    return value(0,max_cells)


def validate():
    x,y,tie = s.records(3,140148)
    k = s.K
    for stage in s.N:
        hist = np.stack([np.bincount(z[:stage],minlength=k) for z in x])
        for theta in (1.,.1):
            truea,trueb = .5+1.5*theta/(k-1),.5-1.5*theta
            a,b = np.mean(y[:,:,:stage],axis=2).T
            a = (truea+a)[:,None]
            b = (trueb+b)[:,None]
            for flat in [True,False]:
                t,c,f,g,d,blind = s.stats(a,b,truea,trueb,flat)
                best,u,labels,p = s.select(hist,tie,t)
                for i,row in enumerate(p):
                    ref = dynamic(row,t[i],s.M)
                    assert abs(ref-row@t[i,u[i]-1])<1e-11
                    assert np.array_equal(np.bincount(labels[i])[labels[i]],u[i])
                    for m in (1,2,3,4,8,32):
                        v = (1-1/m)*a[i,0]+b[i,0]/m
                        base = (1-1/k)*a[i,0]+b[i,0]/k
                        B = lambda x:quad(lambda cost:max(0.,x-cost),0.,1.,
                                          points=[x])[0]
                        threshold = B(v)*m/k + B(a[i,0])*(1-m/k)-B(base)
                        W = lambda x:max(0.,threshold-x)
                        net = W(s.C) if flat else quad(W,s.C,.50,points=[threshold])[0]/(.5-s.C)
                        assert abs(t[i,m-1]-net)<1e-10
                        bill = 0.
                        for prob,target,usr in [(m/k,truea+(trueb-truea)/m,v),
                                                   (1-m/k,truea,a[i,0])]:
                            cash = lambda price: (float(price<usr)-float(price<base))*(target-price)
                            bill += prob*quad(cash,0.,1.,points=[base,usr])[0]
                        assert abs(bill-d[i,m-1])<1e-10
    for flat,kind in zip((True,False),s.OPT):
        z = s.solve.gains(k)
        r = np.array([s.solve.pay(a,s.C,flat) for a in z])
        vals = np.array([sum(m*r[m] for m in parts) for parts in s.SPLITS])
        assert s.SPLITS[vals.argmax()]==kind
        assert (vals==vals.max()).sum()==1
    print('Independent dynamic code, cash integration, grouping and exact optimum passed.')


def compare(dest):
    rows = []
    for m in (6,8,12,16,24,32,64,128,256,512,1024):
        k = m*m
        z = s.solve.gains(k)
        c = .25/k
        oracle = z[1]-c
        size = np.arange(1,m+1)
        p = hypergeom.pmf(size-1,k-1,m-1,m-1)
        assert abs(p.sum()-1)<1e-8
        gain = lambda count:np.maximum(0.,z[size]-count*c)/oracle
        rows.append([m,k,p[0],p[:4].sum(),p@gain(2.),p@gain(1.+1/m),p@gain(1.),
                     4*(m-1)/k,gain(2.)[0],gain(1.+1/m)[0]])
    s.solve.csvfile(dest/'partnership.csv','messages k singles small forced sequential upper two_good_bound grid_both grid_sequential',rows)


if __name__=='__main__':
    from pathlib import Path
    import sys
    validate()
    compare(Path(sys.argv[1]))
