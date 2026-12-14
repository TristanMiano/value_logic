"""Finite comparisons for marker_plan.md. Numba 0.61+."""
import numpy as np
from numba import njit
from marker import ROLES, grid


@njit
def compute(p,q,a,afx,share,rate,kind,last):
    # One pad on left, five on right. kind 0 optimal, 1 myopic, 2 post-release.
    n=len(p)
    k=1+n//2
    x=np.zeros((5,n+6))
    y=x.copy()
    x[4,0]=y[4,0]=1
    x[4,-5:]=y[4,-5:]=1
    history=np.empty((last+1,5))
    history[0]=0
    max_d,min_d=0.,0.
    for step in range(1,last+1):
        for j in range(n):
            i=j+1
            l=1-p[j]
            d=x[0,i]-p[j]*x[0,i+5]-l*x[0,i-1]
            if kind==0:
                max_d=max(max_d,d)
                min_d=min(min_d,d)
                bonus=min(.5,max(0.,d))
            else:
                bonus=0.
            r=(q[j]+bonus)*rate if kind!=2 else rate
            y[0,i]=x[0,i]+rate*(a[j]+.5*bonus**2)-r*d
            for b in range(1,5):
                g=x[b,i]
                y[b,i]=g+r*(p[j]*x[b,i+5]+l*x[b,i-1]-g)
            y[1,i]+=share*(afx[j]+.5*bonus**2)
            y[2,i]+=r
            y[3,i]+=rate*bonus
        x,y=y,x
        for b in range(5):
            history[step,b]=x[b,k]
    assert max_d<.5 and min_d>-1e-10
    return history


def run(m=64,width=28,last=2**18):
    p,qj,aj=grid(m,width)
    def use(name,rate=1.,kind=0):
        roles=ROLES[name]
        q,a=np.array(roles)@qj,np.array(roles)@aj
        out=compute(p,q,a,aj[0],rate*roles[0],rate,kind,last)
        if kind==2:
            out[:,2]=np.arange(last+1)
        return out
    tab={k:use(k) for k in ("ordinary","control","review","more")}
    tab["myopic"]=use("review",kind=1)
    tab["free"]=use("review",kind=2)
    tab["separate"]=use("ordinary",.75)+use("error",.25)
    return tab


if __name__=="__main__":
    tab=run()
    print("m=64. Total cumulative Bayes regret")
    print("T",*tab.keys())
    for n in range(9,19):
        print(2**n,*["%.8f"%v[2**n,0] for v in tab.values()])
    d=tab["review"][:,0]-tab["control"][:,0]
    print("changes in sign",np.nonzero(np.sign(d[1:])!=np.sign(d[:-1]))[0]+1)
    for k,v in tab.items():
        print(k)
        print("  flag loss, markers seen, premium-induced buys, exit probability (sum for separate)")
        for i in [4096,262144]:
            print("  ",i,*["%.8g"%x for x in v[i,1:]])
    assert np.allclose(tab["ordinary"][:,0],tab["ordinary"][:,1],rtol=1e-10,atol=1e-12)
    for k in ["control","review"]:
        pp,qq,aa=grid(64,37)
        r=np.array(ROLES[k])
        wider=compute(pp,r@qq,r@aa,aa[0],.75,1.,0,2**18)
        err=np.max(np.abs(wider[:,:2]-tab[k][:,:2]))
        assert err<2e-7
        print(k,"wider grid, max regret or flag difference",err)
