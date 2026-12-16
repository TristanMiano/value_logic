"""Independent LP and realized transfer audit of the two-bidder diagnostic.
Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
from scipy.optimize import linprog
import numpy as np
from wager import observed,check
from measure import table


def returns(report,other,c,mean,stake):
    gap=(report-other)*.5
    q=.5*(report+other)
    transfer=gap*(c-.5*np.log(np.maximum(abs(gap),1.e-200)))*(mean-q)
    return transfer-.25*(q-mean-stake)**2


def lp(work):
    rng=np.random.default_rng(63224915)
    rows=[]
    for n in [21,41,101]:
        x=np.linspace(-1.,1.,n)
        for tolerance in (0.,.001):
            N=80
            p=rng.uniform(-1.,1.,N)
            h=rng.uniform(-1.5,1.5,N)
            y=rng.uniform(-1,1,(N,4))
            y[:20,:]=0.
            y[20:40]=np.array([-.8,.8,-.8,.8])
            c=np.array([.25,.25,3.,3.])
            ind,bounds,_=observed(np.tile(p[:,None],(1,4)),p,h,y,c,n,tolerance)
            check(bounds,p,h)
            worst=gap=0.
            for j in range(N):
                errors=lambda m,g:returns(x[None,:],y[j,:,None],c[:,None],m,g)
                def advantage(m,g):
                    scores=errors(m,g)
                    return (scores-scores[np.arange(4),ind[j]][:,None]).ravel()
                gap=max(gap,np.max(advantage(p[j],h[j])))
                v=advantage(0.,0.)
                A=np.stack([advantage(1.,0.)-v,advantage(0.,1.)-v],axis=1)
                for k in range(4):
                    z=np.zeros(2)
                    z[k//2]=(-1.)**k
                    result=linprog(z,A_ub=A,b_ub=tolerance-v,
                         bounds=[(-1.,1.),(-2.,2.)],method='highs',
                         options={'primal_feasibility_tolerance':1.e-10,
                                  'dual_feasibility_tolerance':1.e-10})
                    assert result.success
                    worst=max(worst,abs((-1.)**k*result.fun-bounds[j,k]))
            assert gap<1.e-11 and worst<1.e-6
            rows.append(dict(grid=n,slack=tolerance,cases=N,gap=gap,lp=worst))
    table(work,'wager_lp',rows)


def realized(work):
    rng=np.random.default_rng(6783321)
    rows=[]
    for c in [.25,1.,3.]:
        n=500000
        # Independent job outcomes with common distributions per option.
        a,b=rng.random((2,n))
        mean=a-b
        P=rng.uniform(-1.,1.,n)
        x,y=rng.uniform(-1.,1.,(2,n))
        Q=(x+y)*.5
        H=(x-y)*.5
        picks=P<Q
        high=rng.random(n)<np.where(picks,a,b)
        low=rng.random(n)<np.where(picks,b,a)
        signal=np.where(picks,high,low)*1.-np.where(picks,low,high)*1.
        k=c-.5*np.log(abs(H))
        T=k*H*(signal-Q)
        actual1=high-P*picks+T
        actual2=1.-low+P*(~picks)-T
        ex1=b+.5*(Q+1)*mean+.25*(1-Q**2)+k*H*(mean-Q)
        ex2=1.-b-.5*(1.-Q)*mean+.25*(1-Q**2)-k*H*(mean-Q)
        diff=actual1+actual2-(high-P*picks+1.-low+P*(~picks))
        assert abs(diff).max()<1.e-12
        test=lambda d:np.sqrt(n)*d.mean()/d.std()
        one,two=test(actual1-ex1),test(actual2-ex2)
        assert max(abs(one),abs(two))<5.
        rows.append(dict(C=c,n=n,first=one,second=two,transfer=abs(diff).max(),
            charge=np.mean(abs(T)),top=max(abs(T))))
    table(work,'wager_actual',rows)


if __name__=='__main__':
    work=Path(sys.argv[1])
    lp(work)
    realized(work)
