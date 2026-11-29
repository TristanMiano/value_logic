"""Weak-prior Bayes plans and evidence-strength schedules for two verification channels."""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import json
import numpy as np

SIGNS=list(product((-1,1),repeat=2))


def strength(k,d):
    return ((1+d)**k-(1-d)**k)/((1+d)**k+(1-d)**k)


def tilting(a,k,d):
    r=strength(abs(k),d)*(1 if k>=0 else -1)
    return (a+r)/(1+a*r)


def exact(a,b,dx,dj,cx,cj,horizon):
    deltas=(dx,dj)
    costs=(cx,cj)

    @cache
    def unsigned(t,k,l):
        m,n=strength(k,dx),strength(l,dj)
        stop=(1+max(a,m)*max(b,n))/2
        values=[stop]
        if t:
            for i,count in enumerate((k,l)):
                up=Q(1) if count==0 else (1+(m,n)[i]*deltas[i])/2
                u=(k+(i==0),l+(i==1))
                v=(abs(k-(i==0)),abs(l-(i==1)))
                values.append(up*unsigned(t-1,*u)+(1-up)*unsigned(t-1,*v)-costs[i])
        return max(values)

    @cache
    def signed(t,k,l):
        x,j=tilting(a,k,dx),tilting(b,l,dj)
        law=[(1+s*x)*(1+z*j)/4 for s,z in SIGNS]
        options=[tuple(Q(s*z==sign) for s,z in SIGNS) for sign in (1,-1)]
        if t:
            for i,d in enumerate(deltas):
                high=signed(t-1,k+(i==0),l+(i==1))
                low=signed(t-1,k-(i==0),l-(i==1))
                options.append(tuple(((1+pair[i]*d)*u+(1-pair[i]*d)*v)/2-costs[i]
                                     for pair,u,v in zip(SIGNS,high,low)))
        return max(options,key=lambda v:sum(q*z for q,z in zip(law,v)))

    alpha=signed(horizon,0,0)
    def value(x,j):
        return sum((1+s*x)*(1+z*j)*y/4 for (s,z),y in zip(SIGNS,alpha))
    corners=[value(x,j) for x,j in product((a,1),(b,1))]
    assert min(corners[:3])==corners[0]
    return dict(inputs=list(map(str,(a,b,dx,dj,cx,cj))),horizon=horizon,
                unsigned=str(unsigned(horizon,0,0)),signed=str(corners[0]),alpha=list(map(str,alpha)),
                corners=list(map(str,corners)),extra=str(corners[0]-unsigned(horizon,0,0)))


def panel(params,horizon):
    """Compute four state-conditional returns for each independently priced menu."""
    a,b,dx,dj,cx,cj=params.T

    d=(dx,dj)
    c=(cx,cj)
    signs=np.array(SIGNS)
    stops=np.array([[x*j==i for x,j in SIGNS] for i in (1,-1)],float)
    priors=[[np.tanh(np.arctanh(start)+k*np.arctanh(step)) for k in range(-horizon,horizon+1)]
            for start,step in ((a,dx),(b,dj))]
    rho=[[np.tanh(k*np.arctanh(step)) for k in range(horizon+1)] for step in d]
    probs=[
        (1+d[i][:,None]*signs[None,:,i])/2 for i in range(2)]


    @cache
    def unsigned(t,k,l):
        m,nj=rho[0][k],rho[1][l]
        stop=(1+np.maximum(a,m)*np.maximum(b,nj))/2
        if not t:
            return stop
        best=stop
        for i,count in enumerate((k,l)):
            up=1 if count==0 else (1+(m,nj)[i]*d[i])/2
            u=(k+(i==0),l+(i==1))
            v=(abs(k-(i==0)),abs(l-(i==1)))
            best=np.maximum(best,up*unsigned(t-1,*u)+(1-up)*unsigned(t-1,*v)-c[i])
        return best

    @cache
    def signed(t,k,l):
        x=priors[0][k+horizon]
        j=priors[1][l+horizon]
        law=(1+x[:,None]*signs[:,0])*(1+j[:,None]*signs[:,1])/4
        best=np.where((x*j>=0)[:,None],stops[0],stops[1])
        value=(best*law).sum(1)
        if t:
            for i,p in enumerate(probs):
                high=signed(t-1,k+(i==0),l+(i==1))
                low=signed(t-1,k-(i==0),l-(i==1))
                option=p*high+(1-p)*low-c[i][:,None]
                score=(option*law).sum(1)
                take=score>value+2e-13
                best=np.where(take[:,None],option,best)
                value=np.where(take,score,value)
        return best

    alpha=signed(horizon,0,0)
    law=(1+a[:,None]*signs[:,0])*(1+b[:,None]*signs[:,1])/4
    value=(law*alpha).sum(1)
    strength_only=unsigned(horizon,0,0)
    interaction=(alpha*signs[:,0]*signs[:,1]).sum(1)/4
    slack=alpha[:,3]-value
    assert min(value-strength_only)>-1e-10
    return np.c_[value,strength_only,slack,interaction]


def main():
    rng=np.random.default_rng(426137)
    res=[]
    proofs=[]
    for h in (2,4,8,12):
        outputs=[]
        inputs=[]
        for _ in range(6):
            ab=rng.integers(1,95,(512,2))
            de=rng.integers(5,96,(512,2))
            # Fractional physical accuracy biases and reading fees.
            fee=rng.integers(1,61,(512,2))
            integers=np.c_[ab,de,fee]
            inputs.append(integers)
            params=integers/np.array([100,100,100,100,1000,1000])
            outputs.append(panel(params,h))
        result=np.vstack(outputs)
        inputs=np.vstack(inputs)
        signed,unsigned,slack,inter=result.T
        extra=signed-unsigned
        active=signed>(1+inputs[:,0]*inputs[:,1]/10000)/2+1e-8
        res.append(dict(horizon=h,cases=len(inputs),strict_gains=int((extra>1e-8).sum()),paid=int(active.sum()),
                        negative_mixed_coefficient=int((inter< -1e-8).sum()),highest_gain=float(extra.max()),
                        worst_double_favored_slack=float(slack.min()),violations=int((slack< -1e-8).sum())))
        which=np.unique([int(extra.argmax()),int(slack.argmin()),int(inter.argmin())])
        for i in which:
            vals=[Q(int(z),den) for z,den in zip(inputs[i],(100,100,100,100,1000,1000))]
            e=exact(*vals,h)
            assert abs(float(Q(e["extra"]))-extra[i])<1e-10
            proofs.append(e)
    simple=exact(Q(1,3),Q(1,2),Q(1,2),Q(2,3),Q(1,50),Q(1,50),4)
    Path("adaptive_parity.json").write_text(json.dumps(dict(panel=res,exact=proofs,simple=simple),indent=2)+"\n",
                                                  encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
