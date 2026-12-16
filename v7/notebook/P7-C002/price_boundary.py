"""Rational checks on tail lotteries and price-law rigidity."""
from fractions import Fraction as F
from itertools import combinations, product


def cuts(weights):
    total=sum(weights)
    assert total==1 and min(weights)>0
    sums={F()}
    for w in weights:
        sums|={x+w for x in sums}
    sizes=sorted(sums-{0,1})
    selected=[]
    for a in sizes:
        if not selected or a>2*selected[-1]:
            selected.append(a)
    assert len(selected)<=len(weights)
    return sizes,selected


def check_sizes():
    count=0
    cases=0
    worst=F(1)
    for k in range(2,9):
        for nums in combinations(range(1,16),k):
            weights=[F(x,sum(nums)) for x in nums]
            sizes,select=cuts(weights)
            # A random orientation, then at most k-1 cuts.
            prob=F(1,2)*min(F(1),F(k-1,len(select)))
            for a in sizes:
                t=max(z for z in select if z<=a)
                ratio=prob*t/a
                worst=min(worst,ratio)
                assert ratio>=F(k-1,4*k)
                cases+=1
            count+=1
    print('mass lists',count,'proper subset masses',cases,'smallest bound in panel',worst)


def binary():
    # Direct optimization at each cost. Optimize each exposed interval index.
    cases=0
    for v in [(0,1,3,9),(1,3,4,5),(0,2,2,8)]:
        for yes in product((0,1,2,3),repeat=4):
            x=[j for j in range(4) for _ in range(j+1)]
            mass=3*len(x)
            w=sum(yes[i] for i in x)
            if w==0 or w==mass:
                continue
            for c in range(10):
                d=[v[i]-c for i in x]
                u=sum(d)*3
                joint=sum(yes[i]*a for i,a in zip(x,d))
                gain=lambda g:max(0,g)+max(0,u-g)-max(0,u)
                p=[a for a in d for _ in range(3)]
                before=gain(joint)
                high=gain(sum(p[-w:]))
                low=gain(sum(p[:w]))
                assert high+low>=before and max(high,low)>=before
                cases+=1
    print('binary stochastic cases',cases)


def common(p,a,b,f):
    # Return expected two-buyer score of a cut minus the middle question.
    g=lambda t:f(a+(b-a)*t)-f(a)
    d=p*g(1)+(1-p)*g(p/(1-p))-4*p*g(F(1,2))
    def total(pattern):
        result=0
        for left,right in [(a,b),(b,a)]:
            for bit in [0,1]:
                nums=[(m,v) for m,v,c in zip([p,1-2*p,p],[left,a,right],pattern) if c==bit]
                z=sum(t[0] for t in nums)
                result+=z*f(sum(m*v for m,v in nums)/z)
        return result
    mid=total([1,0,1])
    assert d==total([0,0,1])-mid==total([0,1,1])-mid
    return d


def boundary():
    p=F(1,100)
    # CDFs x, x^2 and 2x-x^2, and a fixed price.
    for name,f in [('uniform',lambda x:x*x/2),('rising',lambda x:x**3/3),
                   ('falling',lambda x:x*x-x**3/3),('atom',lambda x:max(0,x-F(1,8)))]:
        vals=[common(p,a,b,f) for a,b in [(F(0),F(1)),(F(1),F(0))]]
        print('two-cut difference',name,*vals)
        if name=='uniform':
            assert min(vals)>0
        else:
            assert min(vals)<0


def upper():
    for k in range(2,8):
        n=2*k-1
        for q in [F(1,8),F(1,64),F(1,512)]:
            t=[q**(2*(k-i)) for i in range(1,k)]
            pos=[0]+t+[1-x for x in reversed(t)]+[1]
            assert len(pos)==n+1
            def score(z,a):
                return (min(z,a)-q*z)/(a*(1-2*q))
            best=0
            for labels in combinations(pos[1:-1],k-1):
                total=sum(max([0]+[score(z,a) for z in dirs]) for a in t
                          for dirs in (labels,[1-x for x in labels]))
                best=max(best,total/(2*k-2))
            assert best<=1/(2*(1-2*q))
        print('mirrored',k,'price',q,'best average',float(best))


if __name__=="__main__":
    boundary()
    upper()
    binary()
    check_sizes()
