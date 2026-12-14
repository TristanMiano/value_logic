"""Rational certificates for the two-price vote market."""
import sympy as s
from math import comb

Q=s.Rational
u,v=s.symbols("u v")
A,B,C=Q(1,2),Q(9,20),Q(3,4)
D=Q(27,25)
K=3/(B**2+B*C+C**2)
m=2*(3*(A-B)-K*(A**3-B**3))/D
a=Q(5,8)+m*v**2
g=v**2*(3*B-2*v)-D*(a-C)**2-K*v**2*B**3
poly=s.Poly(g,v)
assert poly.count_roots(Q(53,100),Q(54,100))==1
for x,y in [(A,A),(C,B),(C,C)]:
    assert s.simplify(v**2*(3*y-2*v)-D*(a-x)**2-K*v**2*y**3-g)==0
l=Q(5341356555,10**10)
r=l+Q(1,10**10)
assert g.subs(v,l)>0>g.subs(v,r)
print("optimal q-only rule k,e/q,fraction",float(l),float(a.subs(v,l)),float(K*l**2),float(K*r**2))


def check(eta,radius):
    q=u/6
    b=Q(65,100)
    z=1+(2*v-1)*radius
    k=Q(53,100)
    small=[]
    for x,y in [(A,A),(C,(A-C*q)/(1-q)),(C,C)]:
        # eta times oracle increment is subtracted. Scale by (1-q)*3/(2q²).
        P=(1-q)*(-Q(3,4)*(b*z-x)**2+z*(1-q*z)*(
            3*k*k*((1-q)*y+(1-z)*q*(x-b*z))-k**3*(2*z*(1-q*z)+(1-2*q*z)*(1-z)))
            -eta*(1-q)**2*y**3)
        p=s.Poly(s.cancel(P),u,v)
        M,N=p.degree_list()
        coeff=[sum(t*comb(i,I)*comb(j,J)/(comb(M,I)*comb(N,J)) for (I,J),t in p.terms()
                   if i>=I and j>=J)
               for i in range(M+1) for j in range(N+1)]
        small.append(min(coeff))
    print("relative q radius",radius,"retained",eta,"min Bernstein by corner",*map(float,small))
    assert min(small)>0


if __name__=="__main__":
    for eta,d in [(".75",".023"),(".7",".05"),(".64",".08"),(".54",".12"),(".50",".135"),(".32",".20")]:
        check(Q(eta),Q(d))
