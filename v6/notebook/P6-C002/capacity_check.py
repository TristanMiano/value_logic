"""Independent finite feasibility checks of the number of readable cases."""
import numpy as np
from scipy.optimize import brentq,linprog


def check(r):
    l=r//2
    ratio=(.5**(1/l) if r%2 else brentq(lambda x:x**(l-1)*(1+x)-1.,0.,1.))
    eps=ratio/(1+ratio)
    left=1-ratio**np.arange(l)
    messages=np.r_[left,([.5] if r%2 else []),1-left[::-1]]
    # Minimize the maximum direct price error over endpoint payments
    # independently on each of the r-1 step questions.
    values=np.array([1-messages,messages]).T
    matrix=np.c_[np.vstack([values,-values]),-np.ones(2*r)]
    worst=0.
    for i in range(1,r):
        y=(np.arange(r)>=i).astype(float)
        sol=linprog([0,0,1],matrix,np.r_[y,-y],bounds=(0,1),method='highs')
        assert sol.success
        worst=max(worst,sol.fun)
    assert abs(eps-worst)<1.e-8
    # Feasibility with a free choice of messages at the claimed error
    # versus one millionth below, via the adjacent constraints.
    for err in [eps,eps-1.e-6]:
        if err<0:
            continue
        d=err/(1-err)
        I=np.eye(r)
        a=I[:-1]-d*I[1:]
        b=d*I[:-1]-I[1:]
        sol=linprog(np.zeros(r),np.vstack([a,b]),
             np.r_[np.zeros(r-1),np.full(r-1,d-1)],bounds=(0,1),method='highs')
        assert sol.status==(0 if err==eps else 2)
    return abs(eps-worst)


if __name__=='__main__':
    print('2 through 40 cases, largest discrepancy',max(check(r) for r in range(2,41)))
