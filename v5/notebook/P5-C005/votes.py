"""Frozen repeat-vote test. Price integration and training rules."""
import sys
import numpy as np
from vote_data import load,shuffle,strata


def law(row,third=False):
    q,e,j,r=row
    if third: e,j=q,r
    k=(j-q*e)/(q*(1-q))
    return q,e,k


def optimized(q,e,k):
    return e**2/2,2*q*q*(1-q)**2*abs(k)**3/3,2*q*(1-q)*k*k


def pay(rule,true):
    # Integrate actual net payoff for the policy optimized at rule.
    # Conditional on t, purchase mass is 4G and paid fees average 2G²
    # per visit. Both conditional continuations use the rule estimates.
    q,e,k=rule
    x,y=e-q*k,e+(1-q)*k
    assert 0<=q<=1 and min(x,y,e)>-1e-12 and max(x,y,e)<1+1e-12
    p,b,h=true
    l,r=b-p*h,b+(1-p)*h
    knots=sorted(set([0.,1.,x,y,e]))
    ans=0.
    for a,z in zip(knots,knots[1:]):
        if z-a<1e-14: continue
        mid=(a+z)/2
        yes,no,default=float(mid<y),float(mid<x),float(mid<e)
        def at(t):
            G=q*yes*(y-t)+(1-q)*no*(x-t)-default*(e-t)
            assert -1e-12<=G<=.25+1e-12
            return ((1-4*G)*default*(b-t)+4*G*(p*yes*(r-t)+(1-p)*no*(l-t))-2*G*G)
        ans+=(z-a)*(at(a)+4*at(mid)+at(z))/6
    return ans


def score(rule,true):
    base,v,_=optimized(*true)
    gain=pay(rule,true)-base
    return gain,gain/v


def fit(q,x0,x1):
    return q,(1-q)*x0+q*x1,x1-x0


def audited(q,s,g):
    # Ordered visits are represented by the two votes, not both as independent draws.
    a,b=s[:,0],s[:,1]
    dis=a!=b
    both=(a!=g)&(b!=g)
    def prob(mask):
        return (np.count_nonzero(both&mask)+.5)/(mask.sum()+1.)
    return fit(q,prob(~dis),.5+.5*prob(dis))


def marginal(q,s,g):
    e=float(np.mean(s[:,:2]!=g[:,None]))
    e=min(.5,max(e,q/2))
    L=(.5-e)/(1-q)
    U=min(e/q,(1-e)/(1-q))
    k=1.5*L*U*(L+U)/(L*L+L*U+U*U)
    return q,e,k


def plurality(x):
    # First among tied most frequent (the five positions are randomly permuted).
    freq=(x[:,:,None]==x[:,None,:]).sum(2)
    return x[np.arange(len(x)),np.argmax(freq,axis=1)]


def predictions(s,g):
    dis=s[:,0]!=s[:,1]
    q=dis.mean()
    # simple reference-free rules
    yield "fixed",(q,.65*q,.53)
    assert 0<q<.89
    e=.9*(1-np.sqrt(1-q/.9))
    yield "iid",fit(q,e**2/(9*(1-q)),e*(1-e/9)/q)
    # In the third-opinion market either other opinion can be the paid one.
    # Use symmetrized moments of all three. A first chosen against two others
    # is unique if both others differ from it.
    a,b,c=s[:,0],s[:,1],s[:,2]
    pairs=np.column_stack([a!=b,a!=c,b!=c]).astype(float)
    r=pairs.mean()
    j=((pairs.sum(1)*(pairs.sum(1)-1))/6).mean()
    yield "third",(r,r,(j-r*r)/(r*(1-r)))
    yield "panel",audited(q,s,plurality(s[:,3:8]))
    for n in [100,500,2000,5000]:
        if n<=len(s):
            yield f"direct{n}",audited(q,s[:n],g[:n])
            yield f"mean{n}",marginal(q,s[:n],g[:n])


def report(x,g):
    s=shuffle(x[:5000],np.random.default_rng(5005),n=10)
    print("regular trials",(x>=0).sum())
    for name,w,row in strata(x[5000:],g[5000:]):
        print(name,"weight",w)
        A,B=law(row),law(row,True)
        print("truth q,e,k; e/q; informed base,gain,buy",*A,A[1]/A[0],*optimized(*A))
        print("third q,e,k; informed base,gain,buy",*B,*optimized(*B))
        for truth in [A,B]:
            assert abs(score(truth,truth)[1]-1)<1e-8
        if name=="overall": mask=np.ones(5000,dtype=bool)
        else: mask=(s[:,8]==s[:,9]) if name=="agree" else (s[:,8]!=s[:,9])
        print("pilot",int(mask.sum()),"rule q e k buy rate; ref gain, fraction; third fraction")
        for key,u in predictions(s[mask],g[:5000][mask]):
            if name!="overall" and key not in ("fixed","iid","third"): continue
            print(key,*["%.8g"%z for z in (*u,optimized(*u)[2],*score(u,A),score(u,B)[1])])


if __name__=="__main__":
    for dataset in load(sys.argv[1]): report(*dataset)
