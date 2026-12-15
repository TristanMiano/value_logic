"""Rational checks on signed switch labels and lower-degree countermodels."""
from fractions import Fraction as F
from itertools import product

def sign(a):
    return int(a)

def switches():
    # Exhaust all grid placements of the baseline, two reported chances,
    # a choice of weights and a future job price.
    q=[F(i,4) for i in range(5)]
    n=0
    for a,b,B,k,theta in product(q,q,q,q,q[1:-1]):
        m=theta*a+(1-theta)*b
        c=sign(B>k)
        prepaid=F(0)
        switches=F(0)
        baseline=F(0)
        for estimate,w in ((a,theta),(b,1-theta)):
            # integrating piecewise constant actions over historical cost
            cuts=sorted({F(0),F(1),B,k,estimate})
            for l,r in zip(cuts,cuts[1:]):
                t=(l+r)/2
                Z=sign(B>t)-sign(estimate>t)
                prepaid+=w*(r-l)*Z*(sign(t<=k)-k)
                switches+=w*(r-l)*Z*(sign(t<=k)-(1-c))
            baseline+=w*(estimate-k)*(sign(estimate>k)-c)
        assert switches==baseline
        assert prepaid-baseline==(B-m)*(1-c-k)
        n+=1
    print(n,"endpoint and tie cases, including wrong earlier judgments")

def moments(w,r,j):
    return sum(a*x**j for a,x in zip(w,r))-sum(a*x for a,x in zip(w,r))**j

def binary():
    count=0
    for p in [F(i,13) for i in range(1,13)]:
        w=(p,1-p)
        for d in [F(i,30) for i in range(1,7)]:
            m=F(1,2)
            z=m+2*(1-2*p)*d/3
            x=(m+(1-p)*d,m-p*d)
            y=(z-(1-p)*d,z+p*d)
            for j in (2,3,4,5):
                assert (moments(w,x,j)==moments(w,y,j))==(j<5)
            count+=1
    print(count,"binary aliases through degree four split by degree five")

def triples():
    # In dimension two, a rotation by 120 degrees preserves the cubic
    # modulo Q times a linear form. Verify on unequal rational weights
    # using an exact algebraic rotation.
    w=(F(1,12),F(2,12),F(9,12))
    import sympy as sp
    a,b,p=sp.symbols("a b p")
    v=sp.Matrix([a,b,-(w[0]*a+w[1]*b)/w[2]])
    def norm(z): return sp.expand(sum(h*i*i for h,i in zip(w,z)))
    def triple(z): return sp.expand(sum(h*i**3 for h,i in zip(w,z)))
    Q=norm(v)
    M=sp.hessian(Q,[a,b])/2
    J=sp.Matrix([[0,-1],[1,0]])
    R=(-sp.eye(2)+sp.sqrt(3*M.det())*M.inv()*J)/2
    assert sp.simplify(R**3)==sp.eye(2)
    u=R*sp.Matrix([a,b])
    t=sp.Matrix([u[0],u[1],-(w[0]*u[0]+w[1]*u[1])/w[2]])
    assert sp.simplify(norm(t)-Q)==0
    L=sp.cancel((triple(v)-triple(t))/Q,extension=True)
    assert sp.Poly(L,a,b).total_degree()==1
    for j in (2,3,4):
        old=moments(w,[p+x for x in v],j)
        alt=moments(w,[p+L/3+x for x in t],j)
        assert (sp.expand(old-alt)==0)==(j<4)
    print("One symbolic family of degree-three aliases separated at degree four")

if __name__=="__main__":
    switches()
    binary()
    triples()
