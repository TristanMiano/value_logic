"""Value of a targeted price test. See chosen_tests.md."""
from fractions import Fraction as F
from itertools import product
import math


def witness():
    x=((464,382,654),(486,368,646),(514,632,354),(536,618,346))
    p=[[F(i,1500) for i in row] for row in x]
    q=[[F(a+b,2) for a,b in zip(row,p[j^1])] for j,row in enumerate(p)]
    assert all(sum(i)==sum(j)==1 for i,j in zip(p,q))
    def kl(left,right):
        return sum(a*math.log(a/b) for a,b in zip(left,right))
    u=(1,0,F(1,6))
    y=[sum(t*v for t,v in zip(u,row)) for row in p]
    def diff(z):
        def score(i,j):
            return ((z[i]+z[0])**2+(z[j]+z[3])**2)/16
        return score(2,1)-score(1,2)
    def factor(z):
        return (z[1]-z[2])*(z[3]-z[0])/8
    err=F(31,4500)
    gain=err**2/2
    assert diff(y)==factor(y)==gain
    rho=err/4
    for noise in product((-rho,rho),repeat=4):
        z=[t+d for t,d in zip(y,noise)]
        assert diff(z)==factor(z)
        assert min(z[1]-z[2],z[3]-z[0])-2*rho>=err
    for tag,eps in [('contrast',rho),('generic',3*gain/16)]:
        m=math.ceil(math.log(160)/(2*float(eps)**2))
        assert math.sqrt(math.log(160)/(2*m))<=eps
        print(tag,'per row',m,'total',4*m,'uses at fee .0001 and conservative floor',
              math.ceil(4*m*.0001/(3*float(gain)/16)))
    def bound(i,j,l,r):
        t=max(l,min(r,F(1,2)))
        return (t*(1-t))**2*sum((a-b)**2/min(b+l*(a-b),b+r*(a-b)) for a,b in zip(i,j))
    step=max(bound(i,j,F(1,2),F(1,2)) for i,j in zip(p,q))
    ub=max(bound(i,j,F(k,4096),F(k+1,4096)) for i,j in zip(p,q) for k in range(4096))
    # Independent payoff calculation. Re-optimize the parity thresholds at
    # every possible posterior and integrate the uniform prices directly.
    base=sum(y)/4
    def parity_value(t):
        levels=[base+t*sign*err for sign in [-1,1]]
        return sum(z*z/4 for z in levels)-base*base/2
    for t in [F(0),F(1,3),F(1,2),F(5012,10000),F(1)]:
        assert parity_value(t)==gain*t*t
        for i,j in zip(p,q):
            expected=0
            for a,b in zip(i,j):
                f=t*a+(1-t)*b
                expected+=f*parity_value(t*a/f)
            assert expected-parity_value(t)==gain*bound(i,j,t,t)
    unit=F(1,10000)
    print('info',float(step),float(ub),'no through',unit//(gain*ub),
          'yes from',unit//(gain*step)+1,'cost ranges',float(unit/(gain*ub)),float(unit/(gain*step)))
    # An upper certificate for the option to continue querying at 245664 jobs.
    lo,hi=F(1,2),F(5012,10000)
    cap=F(3,10**6)
    grid=sorted({F(k,512) for k in range(513)}|
                {F(k,100000) for k in range(49000,51001)}|{lo,hi})
    scale=245664*gain/unit
    assert step*245665*gain>unit
    for i,j in zip(p,q):
        for l,r in zip(grid,grid[1:]):
            def upper(l,r):
                upside=scale*bound(i,j,l,r)-1
                if upside<=-cap:
                    return upside+cap
                for a,b in zip(i,j):
                    def f(t):
                        return b+t*(a-b)
                    if r*a/f(r)>lo and l*a/f(l)<hi:
                        upside+=cap*max(f(l),f(r))
                return upside
            # W is cap on the OPEN band and zero outside. Grid endpoints
            # at its edges are covered on the zero side too.
            w=cap if l>=lo and r<=hi else F(0)
            assert upper(l,r)<=w,(i,float(l),float(r),float(upper(l,r)),float(w))
    print('Bellman upper certificate',len(grid)-1,'intervals per row')
    # Can another customer realize the claimed gain against its best
    # prior policy? Enumerate all two-cell partitions up to label reversal.
    v=(F(0),F(1),F(17,20))
    def opt(t):
        ev=[sum((t*a+(1-t)*b)*d for a,b,d in zip(i,j,v)) for i,j in zip(p,q)]
        def total(bits):
            return sum(sum(z*g for z,g in zip(ev,y))**2/(8*sum(y))
                       for y in (bits,[1-x for x in bits]) if sum(y))
        ans=total([0,1,0,1])
        assert ans==max(total((0,)+s) for s in product([0,1],repeat=3))
        return ans
    result=sum((a+b)*opt(a/(a+b))/2 for a,b in zip(p[0],q[0]))-opt(F(1,2))
    first=sum((a+b)*parity_value(a/(a+b))/2 for a,b in zip(p[0],q[0]))-parity_value(F(1,2))
    assert first==gain*step and result==first*F(156,155)**2
    assert result*130000>first*130000>unit/2
    print('two net gains',*[float(x*130000-unit/2) for x in [first,result]])
    best=max(kl(i,j) for i,j in zip(p,q))
    lower=.9*math.log(19)/best
    aff=[sum(math.sqrt(a*b) for a,b in zip(i,j)) for i,j in zip(p,q)]
    samples=math.ceil(math.log(.05)/math.log(min(aff)))
    assert min(aff)**samples<=.05<min(aff)**(samples-1)
    print('best for affinity',1+aff.index(min(aff)),'affinity',min(aff),
          'labels',samples,'break-even with prior mixture',
          math.ceil(samples*.0001/(.2*float(gain))))
    print('kl',best,'expected labels at least',lower,
          'gross',float(gain),'bankable',float(3*gain/16),
          'jobs before full gain covers lower cost',lower*.0001/float(gain))


if __name__=='__main__':
    witness()
