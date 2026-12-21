"""Find a question from payoffs alone. An independent representation-informed control."""
from public import *

P=.70
COST=.002
STEPS=24


def ask(g,b,theta,rate=.5):
    q=np.cos(theta)[...,None]
    r=np.sin(theta)[...,None]
    # Present an earlier rate to a fresh copy and shift back.
    shift=np.array([.5-rate,0.])
    x,y=quote(g,b+shift,q,r)
    return np.stack((x[...,0]+rate-.5,y[...,0]),axis=-1)


def regret(prices,p=P):
    return risk(prices[...,0],prices[...,1],p)


def paid(h,rate,bills):
    # Actual signed receipts, with R or L determined by the bidder.
    customer,fee=bills
    use=np.where(customer,h[...,1,None],h[...,0,None])
    return ((use>fee)*(np.where(customer,0.,rate)-fee)).mean(-1)


def calibrate(g,b,money=.01):
    def shift(theta):
        h=ask(g,b,theta,.4)
        return np.rint(h/money)-np.rint(b/money) if money else h-b
    def ratio(s):
        return np.divide(s[...,1],s[...,0],out=np.zeros_like(s[...,0]),
                         where=np.abs(s[...,0])>1.e-12)
    r=ratio(shift(np.zeros(b.shape[:-1])))
    sign=np.where(r>=0,1.,-1.)
    v=ratio(shift(sign*np.pi/4))
    beta=sign*((1+sign*r)*v-r)
    return np.arctan2(-r,np.maximum(.01,beta))


def choose(keys,g,b,school,n,paired=True,strategy='local'):
    """One incumbent and one challenger at a time, with only return feedback."""
    world=[random(int(k),1140) for k in keys]
    def draw():
        return np.stack([gen.uniform(size=(2,4)) for gen in world])
    def clients(size):
        both=np.stack([gen.uniform(size=(2,2,size)) for gen in world])
        return both[:,:,0]<P,both[:,:,1]*2-1
    # Same random consumption for paired and independent fee treatments.
    current=(draw()[:,:,0]-.5)*np.pi
    first=current.copy()
    for j in range(STEPS):
        u=draw()
        # Broad moves never disappear. No special direction is given a name.
        step=np.pi/2 if j%4==0 else (.7*.85**j+.035)
        alt=current+(2*u[:,:,1]-1)*step
        if strategy=='independent':
            alt=np.pi*(u[:,:,1]-.5)
        if strategy=='sweep':
            alt=first+np.pi*(j+1)/(STEPS+1)
        rate=(.4,.6)[j%2]
        a=clients(n)
        d=clients(n)
        base=paid(ask(g,b,current,rate),rate,a)
        value=paid(ask(g,b,alt,rate),rate,a if paired else d)
        current=np.where(value>base,alt,current)
    pop=np.zeros(b.shape[:-1]+(3,))
    for rate in [.4,.6]:
        a=clients(4*n)
        d=clients(4*n)
        f=clients(4*n)
        pop[...,0]+=paid(b,rate,a)*.5
        pop[...,1]+=paid(ask(g,b,school,rate),rate,a if paired else d)*.5
        pop[...,2]+=paid(ask(g,b,current,rate),rate,a if paired else f)*.5
    return current,first,pop


def offers(g,b,school,current,earn,upcharge=COST):
    places=[b,ask(g,b,school),ask(g,b,current)]
    extra=np.array([0.,FEE,FEE+upcharge])
    chosen=(earn-extra).argmax(-1)
    new=np.stack(places,-2)
    z=np.take_along_axis(new,chosen[...,None,None],-2)[...,0,:]
    cost=regret(new)+extra
    bill=regret(z)+extra[chosen]
    alone=regret(new[...,2,:])
    schoolcost=cost[...,1]
    free=np.minimum(schoolcost,cost[...,0])
    best=cost.min(-1)
    check_finite(z,earn,bill)
    return dict(learned=alone,selected_magnitude=np.abs(new[...,2,1]),
          new=(np.abs(np.sin(current))>.05),bid=np.abs(z[...,1]),x=np.abs(z[...,0]-.5),
          agreed=((np.abs(z[...,1])>.08).all(1)&(z[...,1].prod(-1)>0)),
          cleared=(np.abs(z[...,1])<.04)&(np.abs(z[...,0]-.5)<.04),
          abandon=(chosen==2),stay=(chosen==1),reject=(chosen==0),
          fit=(chosen==cost.argmin(-1)),cost=bill,
          private_wtp=free-FEE-alone,implied=earn[...,2]-np.maximum(
          earn[...,0]+FEE,earn[...,1]),optimal=(cost[...,2]<free),
          expense=(chosen==2)&(bill>free),saving=free-bill,
          forgone=bill-best,skip=cost[...,0]-bill,plan=chosen)


if __name__=='__main__':
    keys=list(range(40))
    for _,depth,g,b,*_ in learn(keys,64,48):
        if depth!=1:
            continue
        school=observe(g,b,P)[0]['angle'][:,None]
        for money in [.01,.05,0]:
            v=calibrate(g,b,money)
            print('two',money,regret(ask(g,b,v)).mean())
        for paired in (True,False):
            for n in (16,64,256,512):
                a,s,y=choose(keys,g,b,school,n,paired)
                for extra in (.002,.014):
                    r=offers(g,b,school,a,y,extra)
                    print(n,paired,extra,np.round([r[k].mean() for k in
                      'learned cleared agreed abandon stay reject fit cost optimal saving'.split()],6),
                      np.round([regret(ask(g,b,a[:,::-1])).mean(),regret(ask(g,b,
                        np.arctan(np.array([[-.67,.67]])))).mean()],6),flush=True)
