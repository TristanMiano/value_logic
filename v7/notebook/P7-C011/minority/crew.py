"""One lifetime in a market, with a chance to revise the job evaluation before a private report."""
from math import comb

import numpy as np
from numba import njit

def prob(n,k):
    p=np.arange(n+1)/n
    return np.stack([comb(k,j)*p**j*(1-p)**(k-j) for j in range(k+1)],axis=1)


@njit
def path(key,L,R,E,W,B,C,F,M,A,H,G,S=0,N=192,K=16,record=0):
    # L generation count, R cash share, E chance of opposite execution, W observation window,
    # B transition lookup probabilities, C cumulative probabilities, F price for rewriting,
    # M editing mode, A allow fraction, H acquired inheritance, G differential reproduction
    # S selection of amenability flag.
    np.random.seed(key)
    u=np.zeros(N,np.int64)
    admit=np.zeros(N,np.int64)
    adult=np.zeros(N,np.int64)
    changed=np.zeros(N,np.int64)
    act=np.zeros(N,np.int64)
    seat=np.zeros(N,np.int64)
    out=np.zeros(N,np.int64)
    newad=np.zeros(N,np.int64)
    wt=np.zeros(N)
    vals=np.zeros((W,K+1))
    ctl=np.zeros(K+1)
    moved=np.zeros(K+1)
    q=np.zeros(K+2)
    for i in range(N):
        u[i]=int(np.random.random()*(K+2))
        admit[i]=int(np.random.random()<.5)
    states=np.zeros((L,20))
    counts=np.zeros((L if record else 1,K+2),np.int64)
    old=N//2
    for t in range(L):
        # Fresh payoff records: previous market share and current margin.
        # The edit values are expected advantage over constant B.
        best=0
        for j in range(K+1):
            v=ctl[j]/max(1,min(t,W))
            moved[j]=v
            q[j+1]=q[j]+v
            if q[j+1]>q[best]:best=j+1
        score=0.
        for j in range(K+1):
            if moved[j]>0.:score+=moved[j]
        direct=0.
        flip=0.
        buys=0
        med=0.
        high=0.
        first=0.
        reach=0.
        raw=0.
        for i in range(N):
            own=u[i]
            if record:counts[t,own]+=1
            z=np.random.random()
            if S:gate=admit[i]==1
            else:gate=z<A
            # M=2 offers the unrestricted action table instead
            charge=(score if M==2 else q[best])-q[own]
            edit=gate and charge>F and M>0
            changed[i]=int(edit)
            adult[i]=best if edit else own
            test=np.random.random()
            token=0
            while token<K and test>C[old,token]:token+=1
            initial=int(token<own)
            response=(int(moved[token]>0) if M==2 else int(token<best)) if edit else initial
            backwards=np.random.random()<E
            seat[i]=1-initial if backwards else initial
            act[i]=1-response if backwards else response
            raw+=initial/N
            if edit:
                buys+=1
                direct+=charge/N
                flip+=int(response!=initial)/N
            med+=own/N
            high+=int(own==K+1 or own==0)/N
            first+=int(admit[i]>0)/N
            reach+=abs(own/(K+1)-R)/N
        now=act.sum()
        cash=0.
        compare=0.
        win=0.
        for i in range(N):
            a=act[i]
            x=(now-a)/(N-1)
            value=R*(1.-x) if a>0 else (1.-R)*x
            alt=R*(1.-x) if seat[i]>0 else (1.-R)*x
            gain=value-alt-changed[i]*F
            cash+=value/N
            compare+=gain/N
            win+=int(gain>0)/N
            wt[i]=.16+value-changed[i]*F
        # Update episode averages of payoff contrasts per private record
        p=now/N
        for j in range(K+1):
            change=B[old,j]*(1-2*E)*(R-p)
            ctl[j]+=change-vals[t%W,j]
            vals[t%W,j]=change
        cum=np.cumsum(wt)
        for i in range(N):
            z=np.random.random()
            parent=np.searchsorted(cum,z*cum[-1]) if G else i
            source=adult[parent] if H else u[parent]
            reset=np.random.random()
            val=np.random.random()
            d=np.random.random()
            if reset<.02:
                out[i]=int(val*(K+2))
            elif d<.25:out[i]=max(0,source-1)
            elif d>.75:out[i]=min(K+1,source+1)
            else:out[i]=source
            newad[i]=1-admit[parent] if np.random.random()<.01 else admit[parent]
        states[t,:]=np.array([p,old/N,cash,buys/N,direct,flip,compare,win,med/(K+1),high,first,
                               reach,raw,u.std()/(K+1),adult.std()/(K+1),score,q[best],best/(K+1),
                               ((u==0).sum())/N,((u==K+1).sum())/N])
        old=now
        u[:]=out
        admit[:]=newad
    return states,counts

def run(key,L=1200,r=.63,e=.1,w=12,fee=.03,m=1,gate=1.,adult=0,sel=1,allow=0,n=192,k=16,save=0):
    if m==2 and adult:
        raise ValueError("Policy changes apply only to the current worker.")
    assert 0<=fee<.16 and 0<=e<.5 and 0<=gate<=1
    b=prob(n,k)
    return path(key,L,r,e,w,b,b.cumsum(1),fee,m,gate,adult,sel,allow,n,k,save)
