"""A physically calibrated receipt ages when a workshop can change its convention."""

import numpy as np

from funding_a_test import TestMarket
from rule_accounts import BETA, ETA, NATIVE, hardware, mirror


class Offers:
    def __init__(self, market, audiences, points=1601):
        self.grid=np.linspace(-1,1,points)
        self.active={a:np.zeros(points,dtype=int) for a in audiences}
        self.always=int(np.argmax(market.future(0)))
        for i,z in enumerate(self.grid):
            g=market.gross(z).ravel()
            f=market.future(z).ravel()
            for a in audiences:
                score=g+a*f
                self.active[a][i]=np.flatnonzero(score>=score.max()-1e-12)[0]
        self.blind=int(np.flatnonzero((~market.informative.ravel())
                                      &(market.g0.ravel()>=market.blind_best-1e-12))[0])

    def select(self,z,a,policy):
        if policy=="always":
            return np.full(len(z),self.always,dtype=int)
        if policy=="blind":
            return np.full(len(z),self.blind,dtype=int)
        i=np.rint((z+1)*(len(self.grid)-1)/2).astype(int)
        return self.active[a][i]


def run(m,offers,n,discount,hazard,model_hazard,a,policy,seed=1327,rep=768,times=1800):
    rng=np.random.default_rng(seed)
    bs,lamps=hardware(NATIVE)
    flip=mirror(9)
    s=rng.choice([-1,1],size=rep)
    z=np.zeros(rep)
    counts=np.zeros(8)
    bins=np.zeros((4,2))
    age=np.full(rep,100)
    last_est=np.zeros(rep)
    old_s=s.copy()
    ordinary=m.g0.mean()
    known=m.gross(1).mean()
    assert abs(known-m.gross(-1).mean())<1e-12
    discounted=0.
    total_weight=0.
    for t in range(times):
        j=offers.select(z,a,policy)
        h,x=np.unravel_index(j,m.g0.shape)
        info=m.informative[h,x]
        f=rng.integers(256,size=rep)
        B=np.where(rng.random(rep)<BETA,rng.integers(128,size=rep),bs[f,h])
        actual=lamps[f,np.where(s>0,x,flip[x])].astype(bool)^(rng.random(rep)<ETA)
        e,v=m.e[h,x,B],m.v[h,x,B]
        chance=e+z*v
        light=rng.random(rep)<.5;price=rng.random(rep)
        sale=price<np.where(light,chance,1-chance)
        redeemed=(light==actual)
        signed=np.where(light,redeemed,~redeemed)
        posterior=np.clip(z+sale*(1-z*z)*v*(signed-chance)/(chance*(1-chance)),-1,1)
        current=m.g0[h,x]+s*m.g1[h,x]+m.g2[h,x] - m.g2[h,x]*(s-z)**2
        future=known-m.cbar*(s-posterior)**2/2
        net=current-m.blind_best+n*(future-ordinary)
        weight=discount**t
        discounted+=weight*net.mean()
        total_weight+=weight
        est=np.sign(posterior)
        correct=(1+s*est)/2
        if t>=times//5:
            summed=(info,sale&info,correct,(s-posterior)**2/4,current,future,net,
                    (s==old_s)&(est*last_est<0))
            counts+=np.array([np.sum(x) for x in summed])
            for k,mask in enumerate((age==0,(age>=1)&(age<=3),(age>=4)&(age<=15),age>=16)):
                bins[k]+=[mask.sum(),correct[mask].sum()]
        z=(1-2*model_hazard)*posterior
        last_est=est;old_s=s
        switched=rng.random(rep)<hazard
        s=np.where(switched,-s,s)
        age=np.where(switched,0,age+1)
    counts/=rep*(times-times//5)
    ratio=np.divide(bins[:,1],bins[:,0],out=np.zeros(4),where=bins[:,0]>0)
    print("policy, future users, discount, true/model hazard, accounting weight",
          policy,n,discount,hazard,model_hazard,round(a,5))
    print("probe, signed probe, correct, Brier, current/future income, net edge, false switch/date",
          counts.round(7).tolist(),"discounted edge",round(discounted/total_weight,7))
    print("correct after a true switch: day 0 / 1-3 / 4-15 / older",ratio.round(4).tolist())


def main():
    m=TestMarket()
    configurations=[]
    for h in (.005,.02):
        n,delta=1,.99
        effective=n/(1-delta*(1-2*h)**2)
        for name,a,risk in (("blind",0,h),("myopic",n,h),("lifetime",effective,h),
                            ("permanent assumption",n/(1-delta),0),("always",0,h)):
            configurations.append((n,delta,h,risk,a,name))
    for name,risk in (("myopic",.02),("permanent assumption",0),("always",.02)):
        configurations.append((20,0,.02,risk,20,name))
    offers=Offers(m,{row[4] for row in configurations})
    for row in configurations:
        run(m,offers,*row)


if __name__=="__main__":
    main()
