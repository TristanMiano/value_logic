"""Check 129–134 numerically from the expected payoffs of buying and declining."""
import numpy as np
from scipy.optimize import linprog


def prices(pi,x,t):
    return (
        (np.maximum(x[...,None],t)*pi[None,:,None]).sum(1)-np.maximum((x@pi)[:,None],t))


def check_many(rng):
    for k in range(2,12):
        for _ in range(20):
            pi=rng.uniform(.5,1.5,k)
            pi/=pi.sum()
            r=rng.integers(1,k)
            offsets=np.r_[np.arange(-r,0),np.arange(1,k-r+1)].astype(float)
            gap=pi@offsets
            if gap>0:
                offsets[:r]-=gap/sum(pi[:r])
            else:
                offsets[r:]-=gap/sum(pi[r:])
            b=offsets-offsets.min()
            B=pi@b
            merged=np.insert(b,r,B)
            assert np.min(np.diff(merged))>1-1.e-10
            prob=np.r_[np.eye(k),rng.random((64,k))]
            t=merged[:-1]+1
            G=prices(pi,b+prob,t)
            A=np.cumsum(pi[:r])*t[:r]-np.cumsum(pi[:r]*b[:r])-G[:,:r]
            C=G[:,r:]+np.cumsum(pi[r:][::-1])[::-1]*t[r:]-np.cumsum((pi[r:]*b[r:])[::-1])[::-1]
            old=np.column_stack([np.diff(A,axis=1,prepend=0),
                                 -np.diff(C,axis=1,append=0)])/pi
            assert np.max(abs(prob-old))<1.e-9
            # Independent LP on ordered offsets with prior inserted.
            H=np.insert(np.eye(k),r,pi,axis=0)
            sol=linprog(H[-1]-H[0],A_ub=-np.diff(H,axis=0),b_ub=-np.ones(k))
            assert sol.success and abs(sol.fun-b[-1])<1.e-8
    print('200 range and recovery checks')


def check_two(rng):
    for j in range(100):
        v=rng.random((25,2))
        p=v.mean(1)
        d=(v[:,1]-v[:,0])/2
        a=rng.uniform(.1,1.)
        c=(2+rng.random())/a
        pi=np.ones(2)*.5
        orient=np.array([-1,1])
        x=p[:,None]+a*d[:,None]*orient
        y=(x+c*(1+a*orient)/2)/(1+c)
        t=(c*(1+a*orient)/2+[1,0])/(1+c)
        G=prices(pi,y,t)
        assert np.allclose(np.c_[1-G[:,0]*2*(1+c),G[:,1]*2*(1+c)],x)
        # Integrate each piece exactly by two-node quadrature with linear density.
        u=rng.uniform(1.2,7.)
        y=(x+u*(1+a*orient)/2)/(1+u)
        answers=[]
        for sample in y:
            t=np.sort([0,1,*sample,sample.mean()])
            w=np.diff(t)/2
            mid=t[1:]-w
            ans=0
            for node in (-1,1):
                at=mid+node*w/np.sqrt(3.)
                value=prices(pi,sample[None,:],at)[0]
                ans+=2*np.array([1-at,at])@(w*value)
            answers.append(ans)
        L,H=np.array(answers).T
        pp=(1+u)*H/(H+L)-u/2
        dd=(1+u)*np.sqrt(H+L)/a-u/2
        assert np.allclose(np.c_[pp-dd,pp+dd],v)
        assert abs(np.linalg.norm(np.linalg.inv(np.array([[1+a,1-a],[1-a,1+a]])/2),ord=np.inf)-1/a)<1.e-9
    print('2500 noisy pairs, fixed offers and random offers')


if __name__=='__main__':
    rng=np.random.default_rng(99927)
    check_many(rng)
    check_two(rng)
