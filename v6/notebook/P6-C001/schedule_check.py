"""Short periods and normalizations in Results 20 and 73. Integers only."""
from collections import Counter
from itertools import product
from fractions import Fraction as F

def periods():
    tests=0
    for j,b in ((1,1),(4,1),(3,2),(3,3),(2,4)):
        space=range(1<<j)
        rows=list(product(space,repeat=b))
        def bit(w,p):
            return (w&p).bit_count()%2
        for p,q in product(space,repeat=2):
            count=Counter()
            for w,*m in rows:
                same=all(bit(v,p)==bit(v,q) for v in m)
                count[same*(-1)**(bit(w,p)+bit(w,q))]+=1
            assert count[1]-count[-1]==int(p==q)*len(rows)
            assert (count[1]+count[-1])*(1 if p==q else 2**(b-1))==len(rows)
            tests+=1
    print(tests,"signed bucket identities checked")

def grid():
    for d in range(2,130):
        for n in (d**6,(d+1)**6-1):
            ridge=F(d**4,n)
            assert d*ridge<=F(1,d)
            h=F(1,2*d)
            assert h*F(d,n)*(h/d)**2==F(1,8*n*d**4)
            for b in [1,2,d,d*d]:
                assert F(b,d)+d*ridge<=F(b+1,d)
    print("trace and risk powers checked for both ends of every grid 2 through 129")

if __name__=="__main__":
    periods()
    grid()
