"""Small rational certificate for all tenures. Python standard library."""
from fractions import Fraction as F
from itertools import product


def require(ok):
    if not ok:
        raise ValueError("invalid bound")


def unseat(g):
    return [[(g>>(10*e+k))&1 for k in range(10)] for e in (0,1)]


def one(g,e):
    """Expected cost times 24 and transition probability times eight."""
    seats=unseat(g)
    fee=[0,3,3,2]
    flips=[0,0,2,1]
    a=p=0
    for b,s in product([0,1],repeat=2):
        j=2+4*b+2*s
        m=seats[e][j]+2*seats[e][j+1]
        a+=fee[m]
        for k in ((1,2) if m==3 else (m,m)):
            a+=3*(seats[e^(k==2)][b^(k==1)]!=s)
        p+=flips[m]
    return a,p


def row(g):
    (a,p),(d,q)=one(g,0),one(g,1)
    return a,d,p,q


def cost(g,t):
    a,d,p,q=row(g)
    if p+q==0:
        return F(a+d,48)
    u=F(q,p+q)
    r=1-F(p+q,8)
    if t:
        u+=(F(1,2)-u)*(1-r**t)/(t*(1-r))
    return (u*a+(1-u)*d)/24


def check_rows():
    # First flip at e=0,b=0. Other positions by relabeling.
    minimum=[99]*9
    paired=[99]*9
    return_min=[99]*9
    paired_total=[99,99]
    for e in range(2):
        for code in range(256):
            j=code<<(2+10*e)
            a,p=one(1025+j,e)
            b,r=one((1025+j)^1,e)
            require(p==r)
            if e==0:
                minimum[p]=min(minimum[p],max(a,b))
                paired[p]=min(paired[p],a+b)
            else:
                if p==0:
                    require(min(a,b)>=6)
                return_min[p]=min(return_min[p],a+b)
            x,_=one(3+j,e)
            y,_=one((3+j)^1,e)
            paired_total[e]=min(paired_total[e],x+y)
    require(paired_total==[18,18])
    require(minimum==[12,14,12,14,15,17,18,20,24])
    require(paired==[24,25,24,25,29,31,35,40,48])
    require(return_min==[12,13,17,19,23,28,35,40,48])
    for p,q in product(range(9),repeat=2):
        x=F(1,2)
        days=F(0)
        for t in range(1,5):
            days+=x
            if q==0:
                diff=days*(minimum[p]-6)/24
            else:
                diff=(days*(paired[p]-12)+(t-days)*(return_min[q]-12))/48
            if t<=3:
                require(diff>=(1-F(3,4)**t)/2)
            elif not (q==0 and p in (6,7)):
                require(diff>=F(1,3))
            else:
                require(F(minimum[p]-6,6*p)==F(1,3))
            x=x*(1-F(p,8))+(1-x)*F(q,8)
    print("local cost tables and lower bounds OK")


def check_paths():
    editor=[557195,557067,622603,624651,641035,116747,116745,116749,117005,117517,248589]
    short=[267525,263429,296197,295173,295181,33037,33549,35597,51981,117517,248589]
    long=[267525,275717,308485,439557,435461,437509,175365,174341,166149,166157,
          166669,183053,248589]
    for path in [editor,short,long]:
        require(all((x^y).bit_count()==1 for x,y in zip(path,path[1:])))
        require(cost(path[-1],1)==cost(path[-1],0)==F(1,6))
        require(cost(path[0],1)==cost(path[0],0)==F(1,4))
    for g in editor:
        require(max(cost(g,1),cost(g,0))<=F(3,8))
    for t in (1,2,3):
        require(max(cost(g,t) for g in short)==F(1,4)+(1-F(3,4)**t)/(2*t))
    for g in long:
        a,d,p,q=row(g)
        if max(a,d)<=6:
            continue
        require(a==6 and p==0 and 1<=q<=6)
        require(F(d-6,6*q)<=F(1,3))
    print("one-bit paths and upper bounds OK")


if __name__=="__main__":
    check_rows()
    check_paths()
