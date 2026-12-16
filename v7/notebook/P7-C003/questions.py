"""Which prices can an observer infer from binary questions?
Exact garblings, independent LP, and numerical checks. P7-C003 · Codex (GPT-6).
"""
from fractions import Fraction as Q
from itertools import product
from math import log
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

from measure import table


def expm(m):
    return np.array([[Q(int(i==j),m) for j in range(m)] for i in range(m)])


def levels(X,K):
    layers=[X]
    for _ in range(2*K):
        # These are unnormalized joint masses by answer and state.
        layers.append(layers[-1].sum(0)-layers[-1])
    return layers


def anchor(i):
    return 0 if i%2 else 1


def scores(x,e=0):
    # A zero outside option, a guess, or an avoidance decision.
    n=len(x)
    return (max(0,n*max(x)-(1+e)*sum(x)),
            max(0,(1-e)*sum(x)-n*min(x)))


def check_pair(m,K):
    c=m-1
    e=Q(1,c**(2*K))
    V=levels(expm(m),K)
    for l in range(1,len(V)):
        for x,y in zip(V[l],V[anchor(l)]):
            assert len(set(x+y))==1
            a,b=scores(x,e)
            d,f=scores(y,e)
            assert a+d==b+f
    F,G=map(sum,zip(*(scores(x,e) for x in V[0])))
    assert F/G==1+(c-1)/(1-e)
    # One more binary check breaks the equality.
    x,y=levels(expm(m),K+1)[2*K+1][0],V[0][0]
    assert scores(x,e)[0]+scores(y,e)[0]!=scores(x,e)[1]+scores(y,e)[1]
    return float(F/G)


def ceiling(m,K,delta):
    c=m-1
    e=c**(-2*K)
    return 1+(c-1)/(1-e)+(c-1)*(2*K/(1-e)+(3*c+1)/(c*c-1))*delta


def optimize(m,K,delta=0.,extra=False):
    # Independently assign a supporting action at each tested posterior for
    # each of the two learners. Each action must lie below the whole graph.
    # No assumed symmetry, guessing rule, alternation, or shared actions.
    V=levels(expm(m),K)
    size=1+m*len(V)
    R=np.array([[Q(1,m)]*m]+[list(x/sum(x)) for mat in V for x in mat],float)
    stride=size*(m+1)
    n=2*stride
    def j(k,l,i):
        return k*stride+1+m*l+i
    def support(k,r,i):
        return k*stride+size+m*r+i

    rows,cols,values,right=[],[],[],[]
    def add(row,b=0.):
        for col,t in row:
            if t:
                rows.append(len(right))
                cols.append(col)
                values.append(t)
        right.append(b)
    bounds=[(None,None)]*n
    for k in (0,1):
        bounds[k*stride]=(0.,0.)
        for r in range(1,size):
            bounds[k*stride+r]=(0.,None)
            for s,x in enumerate(R):
                row=[(support(k,r,i),v) for i,v in enumerate(x)]+[(k*stride+s,-1.)]
                add(row)
                if s==r:
                    add([(col,-val) for col,val in row])
    for l in range(1,len(V)):
        for a in (range((l+1)%2,l,2) if extra else [anchor(l)]):
            for i in range(m):
                w=float(sum(V[l][i])/sum(V[l][i]+V[a][i]))
                row=[(j(0,l,i),w),(j(0,a,i),1-w),
                     (j(1,l,i),-w),(j(1,a,i),w-1)]
                add(row,delta)
                add([(col,-val) for col,val in row],delta)
    goal=np.zeros(n)
    fixed=np.zeros(n)
    for i in range(m):
        goal[j(0,0,i)]=-1/m
        fixed[j(1,0,i)]=1/m
    A=coo_matrix((values,(rows,cols)),shape=(len(right),n)).tocsr()
    sol=linprog(goal,A_ub=A,b_ub=right,A_eq=fixed[None,:],b_eq=[1.],
                bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9,
                                                    'dual_feasibility_tolerance':1e-9})
    assert sol.success,sol.message
    return -sol.fun,np.max(A@sol.x-right)


def random_test():
    rng=np.random.default_rng(123114)
    n=0
    for m in (3,4,6):
        for d in (2,3,6,8):
            for _ in range(20):
                X=rng.integers(1,90,(m,d))
                X=np.array([[Q(int(v),int(X.sum())) for v in row] for row in X])
                action_sets=rng.integers(-6,7,(2,d,12))
                L=levels(X,3)
                base=(X.sum(0)@action_sets).max(axis=-1)
                price=lambda x:(x@action_sets).max(axis=-1)-sum(x)*base
                v=sum(map(price,X))
                worst=Q(0)
                for l in range(1,7):
                    for x,y in zip(L[l],L[anchor(l)]):
                        assert all(x+y==sum(x+y)*X.sum(0))
                        a,b=(price(x)+price(y))/sum(x+y)
                        worst=max(worst,abs(a-b))
                c=m-1
                W=Q(1,c**6)
                factor=1+(c-1)/(1-W)
                shift=(c-1)*(6/(1-W)+Q(3*c+1,c*c-1))*worst
                assert max(v)<=factor*min(v)+shift
                # Ternary versus the incremental split of a growing set.
                exact=np.array([Q(0),Q(0)])
                p=X.sum(0)
                for i in range(1,m):
                    left=sum(X[:i])
                    other=p-left-X[i]
                    full=price(left)+price(X[i])+price(other)
                    coarse=price(left+X[i])+price(other)
                    exact+=full-coarse
                assert all(v==exact)
                n+=1
    return n


def scaled(m,delta):
    # Full revelation and binary errors for the log-gap lower example.
    c=m-1
    scale=1/(c+1)
    eta=delta/(log(c)*scale)
    def curve(x):
        x=np.asarray(x)
        return np.where(x<=eta,0.,x-eta*(1+np.log(np.maximum(x,eta)/eta)))
    rng=np.random.default_rng(904+int(delta**(-.5)))
    P=rng.uniform(size=(3000,m))
    P=np.vstack([P,np.geomspace(1.e-12,1.,2000)[:,None]*np.eye(m)[0][None]])
    def quote(z):
        a,b,w=z.max(axis=1),z.min(axis=1),z.mean(axis=1)
        return scale*w*(curve(a/w-1)-curve(1-b/w))
    diff=abs(quote(P)+quote(1-P)).max()
    x,y=scale*curve([c,1])
    assert diff<=delta+1e-14 and np.isclose(x-c*y,
                         eta*scale*((c-1)*(1+log(1/eta))-log(c)))
    return dict(m=m,delta=delta,eta=eta,worst_sample=diff,
        gain=x,counter=y,excess=x-c*y,relative=(x-c*y)/(delta*log(1/delta)),
        asymptote=(c-1)/log(c))


if __name__=='__main__':
    dest=Path(sys.argv[1])
    print('rational tests',random_test(),flush=True)
    rows=[]
    for m,K,delta in product((3,4,5,7),(1,2,3),(0.,.0001,.01)):
        exact=check_pair(m,K)
        opt,slack=optimize(m,K,delta)
        limit=ceiling(m,K,delta)
        if not delta:
            assert np.isclose(opt,exact,atol=1e-7)
        assert opt<=limit+1e-7 and slack<=1e-7
        rows.append(dict(m=m,depth=K,tolerance=delta,exact=exact,
            optimum=opt,upper=limit,slack=limit-opt,infeasibility=slack))
    table(dest,'question_lp',rows)
    table(dest,'question_noise',[scaled(m,e) for m in (3,4,7)
                        for e in (.01,.001,.0001,1.e-6,1.e-8,1.e-10)])
