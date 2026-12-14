"""Exact construction and determinant checks, for n=3 and n=4 in T289."""
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache
from random import Random


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def det(rows):
    if len(rows)==1:
        return rows[0][0]
    if len(rows)==2:
        (a,b),(c,d)=rows
        return a*d-b*c
    if len(rows)==3:
        (a,b,c),(d,e,f),(g,h,i)=rows
        return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    return sum((-1)**k*a*det([r[:k]+r[k+1:] for r in rows[1:]])
               for k,a in enumerate(rows[0]))


def solve(rows,rhs):
    return [det([r[:j]+[x]+r[j+1:] for r,x in zip(rows,rhs)])/det(rows)
            for j in range(len(rows))]


@lru_cache(None)
def forests(n):
    k=2*n-2
    result=[]
    for edges in combinations(combinations(range(k+1),2),n-1):
        roots=list(range(k+1))
        for i,j in edges:
            a,b=roots[i],roots[j]
            if a==b:
                break
            roots=[b if x==a else x for x in roots]
        else: result.append(edges)
    return result


@lru_cache(None)
def groups(n):
    k=2*n-2
    result=[]
    def walk(parts,used):
        if len(parts)==n:
            result.append(parts)
            return
        for subset in range(parts[-1]+1 if parts else 1,1<<k):
            if subset & used == 0:
                walk(parts+[subset],used|subset)
    walk([],0)
    return result


def rowsums(w):
    n=len(w[0])
    return [[sum(row[j] for i,row in enumerate(w) if mask>>i&1)
             for j in range(n)] for mask in range(1<<len(w))]


def verify(w):
    n=len(w[0]); k=len(w)
    a=rowsums(w)
    if len(set(a[-1]))!=1 or any(max(r)>=min(s) for r,s in zip(a,a[1:])):
        return False
    if any(det([a[i] for i in G])==0 for G in groups(n)):
        return False
    # Differences of normalized posterior rows have positive denominators.
    # Their numerators on the zero-sum basis are linear in the prior.
    full=w+[a[-1]]
    def numerator(edge,z):
        r,t=(full[i] for i in edge)
        return tuple((r[j]-r[-1])*t[z]-(t[j]-t[-1])*r[z] for j in range(n-1))
    entries={(e,z):numerator(e,z) for e in combinations(range(k+1),2) for z in range(n)}
    for edges in forests(n):
        # Expand the determinant in monomials of the unknown prior.
        coef={}
        for ids in product(range(n),repeat=n-1):
            m=tuple(sorted(ids))
            coef[m]=coef.get(m,0)+det([entries[e,z] for e,z in zip(edges,ids)])
        if min(coef.values())<=0<=max(coef.values()):
            return False
    return True


def generate(n,seed,limit):
    rnd=Random(seed);k=2*n-2
    # Draw bounded changes around exponentially spaced base frequencies.
    # Last column has no deviations. Last row preserves each column sum.
    w=[[rnd.randint(-100,100) for _ in range(n-1)]+[0] for i in range(k-1)]
    w.append([-sum(col) for col in zip(*w)])
    return [[r+limit*2**i for r in row] for i,row in enumerate(w)]

def law(w,prior,nu):
    scale=sum(col[0] for col in w)
    result={}
    for row in w:
        wt=dot(row,prior)
        x=dot(row,nu)/wt
        result[x]=result.get(x,0)+wt/scale
    return result


def gain(post):
    m=sum(p*x for x,p in post.items())
    knots=sorted({*post,m})
    g=[sum(p*max(0,x-t) for x,p in post.items())-max(0,m-t) for t in knots]
    return sum((r-l)*(a*a+a*b+b*b)/6 for l,r,a,b in zip(knots,knots[1:],g,g[1:]))


def identify(w,post):
    # post is exactly the unordered law obtained by jumps of the price derivative
    # after restoring the unit mass at the negative kink.
    n=len(w[0]); a=rowsums(w); scale=a[-1][-1]
    grouped=[]
    for x,p in post.items():
        matches=[r for r in a if min(r)<=p*scale<=max(r)]
        assert len(matches)==1
        grouped.append((matches[0],x,p))
    rows,x,p=zip(*grouped[:n])
    return solve(rows,[z*scale for z in p]), solve(rows,[y*z*scale for y,z in zip(x,p)])


def example(n,base):
    w=generate(n,0,base)
    assert verify(w)
    print("test",w, "divide by",sum(r[0] for r in w))
    print("groups and forests",len(groups(n)),len(forests(n)))
    prior=[F(i,n*(n+1)//2) for i in range(1,n+1)]
    # Null first n-1 rows. Their conditional means coincide at zero.
    nu=[(-1)**j*det([r[:j]+r[j+1:] for r in w[:n-1]]) for j in range(n)]
    scale=max(abs(a/p) for a,p in zip(nu,prior))
    nu=[x/scale for x in nu]
    post=law(w,prior,nu)
    pi,u=identify(w,post)
    assert (pi,u)==(prior,nu) and len(post)==n and 0 in post
    print("d",*[str(x/p) for x,p in zip(nu,prior)])
    print("posterior payoffs",*[float(x) for x in post])
    # Independently uniform coordinates from {-1,0,1} for a binary comparison.
    binary=0
    for s in product([-1,0,1],repeat=n):
        bw=[[3+x for x in s],[13-x for x in s]]
        binary+=gain(law(bw,prior,nu))
    binary/=3**n
    perfect=gain(law([[int(i==j) for i in range(n)] for j in range(n)],prior,nu))
    print("single, mean binary, full",float(gain(post)),float(binary),float(perfect))


if __name__=='__main__':
    example(3,450)
    example(4,900)
