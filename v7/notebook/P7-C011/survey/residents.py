"""Voluntary preservation and population selection in a public school.
Conditional on a matched initial price and approval table.
"""
from study import *
from numba import njit


def constants(s=.30):
    U=h(s)-F
    S=U+F-M*s*s/2
    return S,U


@njit(cache=True)
def run_village(seed,n,rounds,t,reserve,erasing,reviewers,S,U,k=17.,shock=0):
    # Initial counts: a (positive price, financial), b (positive price, steadfast),
    # c (financial of either price); every child hears an adult.
    np.random.seed(seed)
    a=erasing
    b=reserve-erasing
    c=reviewers
    out=np.empty((rounds+1,4))
    for step in range(rounds+1):
        out[step,0]=a+b
        out[step,1]=a
        out[step,2]=c
        out[step,3]=(U*a+S*b)/n
        if step==rounds:
            break
        if shock and step==shock:
            t=.05
        denom=k*n+U*a+S*b
        C=(k*c+U*a)/denom
        X=(k+S)*b/denom
        # Independent multinomial sampling. First number born with s,
        # then number of each type of reviewer within each price.
        pos=np.random.binomial(n,min(1.,X))
        a=np.random.binomial(pos,min(1.,t*C))
        b=pos-a
        q=(C-X*t*C)/(1.-X) if X<1. else 0.
        if n>pos:
            assert -1.e-8<=q<=1.+1.e-8
        c=a+np.random.binomial(n-pos,max(0.,min(1.,q)))
    return out


def pilot():
    S,U=constants()
    print(S,U)
    for n in (2000,8000,32000):
        for t in (.12,.3,.6):
            out=np.array([run_village(i,n,1600,t,n//20,9*n//2000,round(.09*n/t),S,U)
                          for i in range(160)])
            x=out[:,:,0]/n
            print(n,t,'recover, end, empty, mean c',np.mean(x[:,-1]>.8),x[:,-1].mean(),
                      np.mean(x[:,-1]==0),out[:,-1,2].mean()/n)


if __name__=='__main__':
    raise SystemExit("Discarded pilot. Use probe.py. See sampling.md for the invalid sampler.")
