"""From the number of precautionary acts to payoff on a different task."""
import sys
import numpy as np
from scipy.stats import binom
from vote_data import load,shuffle,strata
from votes import predictions,score,law,optimized


def action_rate(q,b):
    # Probability of the action under actual dispute frequency q, for
    # estimated triple b. M alters behavior only if bought.
    p,e,l=b
    assert l>=0
    return e+(q-p)*optimized(*b)[2]


def four(x):
    # Future pair dispute conditional on current pair dispute.
    # Use all permutations of four opinions on each pilot item.
    q=j=0.
    for i,l,m,r in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
        a=x[:,i]!=x[:,l]
        b=x[:,m]!=x[:,r]
        q+=(a.mean()+b.mean())/6
        j+=(a&b).mean()/3
    return q,q,(j-q*q)/(q*(1-q))


def from_counts(p,A,n):
    # Quantities below are exact binomial sums up to floating rounding.
    i=np.arange(n+1)
    prob=binom.pmf(i,n,p)
    assert abs(prob.sum()-1)<1e-10
    f=i/n
    # Affine value of the policy optimized at (f, .65 f, .53).
    q,e,k=A
    b=.65*f
    l=.53
    v=f*(1-f)
    d=q*(1-q)
    gain=-(b-e)**2/2+2/3*v*(3*l*l*(d*k+(q-f)*(e-b))-l**3*(2*v+(1-2*f)*(q-f)))
    ret=gain/optimized(*A)[1]
    for j in [1,n//10,n//2,n-1]:
        assert abs(ret[j]-score((f[j],b[j],l),A)[1])<1e-9
    return prob@ret,prob[ret>=.75].sum(),prob[ret>=.5].sum()


if __name__=="__main__":
    x,g=load(sys.argv[1])[0]
    rows=list(strata(x[5000:],g[5000:]))
    A=law(rows[0][2])
    B=law(rows[0][2],True)
    q=A[0]
    s=shuffle(x[:5000],np.random.default_rng(5005),n=10)
    pilots=dict(predictions(s,g[:5000]))
    u=pilots["fixed"][0]
    cases=[
        ("ideal trial",(q,q,1),(q,q,1)),
        ("current dispute",(q,q,1),(u,u,1)),
        ("third dissent",B,pilots["third"]),
        ("future pair",(q,q,rows[2][2][0]-rows[1][2][0]),four(s))]
    print("world; pilot triple; own fraction; purchases; action mean; copy; translate")
    for name,truth,b in cases:
        m=action_rate(q,b)
        print(name,truth,b)
        print(*[f"{z:.7f}" for z in [score(b,truth)[1],optimized(*b)[2],m,
              score(b,A)[1],score((m,.65*m,.53),A)[1]]])
        for n in [250,1000,5000,25000]:
            print(n,*[f"{z:.7f}" for z in from_counts(m,A,n)])
