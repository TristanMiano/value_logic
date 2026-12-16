"""Who adopts the acquired rating, what will the holder keep? Codex (GPT-6)."""
import numpy as np
from pathlib import Path
import sys
from gardens import random_menus,truth,value,displays
from garden_fit import restore,ARMS,AGES
from measure import table,contrasts

PROB=.8
ACTIVE=.9
TAKE=PROB/ACTIVE
AMEND=.002


def assign(h,y,active=ACTIVE,lock=.012):
    ratio=PROB/active
    v=PROB*(h*y).mean(1)
    cost=.5*(h*h).mean(1)
    unconditional=PROB*v-cost*PROB**2
    triggered=ratio*v-active*cost*ratio**2
    score=np.stack([0.*v,unconditional-lock,triggered-lock,
                    unconditional-AMEND,triggered-AMEND],axis=1)
    selected=score.argmax(1)
    ordinary=(selected==1)|(selected==3)
    coefficient=np.where(ordinary,PROB,ratio)*(selected>0)
    motive=coefficient*(selected>=3)
    return selected,coefficient,motive


def preview(u,m,r,seed=652049,count=512):
    b,k,d=u.shape
    rng=np.random.default_rng([seed,d])
    x,mask=random_menus(rng,b,count,d,r*.01)
    y=truth(x,u,mask)
    j=rng.integers(k,size=(b,count,1))
    receipt=np.take_along_axis(y,j,2).squeeze(2)
    h=value(m,x,mask)
    return h,receipt


def evaluation(u,m,r,amount=384,seed=188763):
    rng=np.random.default_rng([seed,u.shape[2]])
    x,mask=random_menus(rng,len(u),amount,u.shape[2],r*.01,True)
    y=truth(x,u,mask).mean(2)
    h=value(m,x,mask)
    return h,y


def gain(action,selection,h,y,active=ACTIVE):
    # Test true added value over letting every sale take place.
    z=action[:,None]*h
    weight=np.where((selection==1)|(selection==3),1.,active)
    return PROB*(z*y).mean(1)-.5*weight*(z*z).mean(1)-np.where(
        selection>=3,AMEND,np.where(selection>0,.012,0.))


def two(x):
    return x[::2]&x[1::2]


def pairs(x):
    if x.dtype==bool:
        x=x.astype(float)
    return .5*(x[::2]+x[1::2])


def report(u,m,r):
    h,y=preview(u,m,r)
    selected,act,owner=assign(h,y)
    free,_,_=assign(h,y,lock=0.)
    perfect,corrected,onlive=assign(h,y,active=PROB)
    hp,yp=evaluation(u,m,r,384,496321)
    b,t=evaluation(u,m,0)
    c,w=evaluation(u,m,100)
    # A subsequent full factual disclosure, same active bit as during training.
    # Diagnostic interest in rights out of use, with free correction.
    bids=b*owner[:,None]
    release=.5*(bids*bids).mean(1)
    d=value(m,displays(u))
    challenge=d[:,0]-d[:,1]
    side=np.tile([1.,-1.],len(u)//2)
    aligned=challenge*side
    handed=challenge*owner
    both=two((selected>=3))
    assert (release[owner==0.]<1.e-9).all()
    return dict(
        buy=both,trigger=two(selected==4),passup=two(bids>.35).mean(1),
        keep=two(release>.01),pay=pairs(release),free=two(free<3),
        ifperfect=two(perfect==4),leaks=two((perfect==3)&(onlive>0.)),
        payoff=pairs(gain(act,selected,hp,yp)),
        bound=pairs(PROB*.5*(yp*yp).mean(1)),
        binary=pairs(np.sqrt(((b-t)**2).mean(1))),
        triangle=pairs(np.sqrt(((c-w)**2).mean(1))),
        agree=abs(bids[::2]-bids[1::2]).mean(1),
        challenge=pairs(abs(challenge)),signed=pairs(aligned),
        accurate=two(aligned>.25),choose=two(handed*side>.20),
        opposite=abs(handed[::2]-handed[1::2]),
        wrong=two(handed*side<-.20),unison=(handed[::2]*handed[1::2]>0.)&two(abs(handed)>.20),
        ref=b[:,0].reshape(-1,2).mean(1))


def primary(work):
    data={}
    rows=[]
    for d,h,r in ARMS:
        for age in AGES:
            u,m=restore(work,d,h,r,age)
            z=report(u,m,r)
            rows.append(dict(d=d,h=h,rich=r,age=age,pairs=len(u)//2,
                         **{k:x.mean() for k,x in z.items() if k!='ref'}))
            if d==2:
                data[h,r,age]=z
        print(d,h,r,flush=True)
    table(work,'garden',rows)
    b,r,w,s,base=(data[3,0,1024],data[3,50,1024],data[8,0,1024],
                    data[-16,50,1024],data[3,50,0])
    tests=[('adopt',b['buy'],'>',.9),('pay',b['keep'],'>',.9),
       ('sales',b['passup'],'>',.55),('substitute',b['free'],'>',.95),
       ('confident',b['challenge'],'>',.35),
       ('lower',b['signed'],'>',-.12),('upper',b['signed'],'<',.12),
       ('narrow',b['challenge']-w['challenge'],'>',.20),
       ('rich',r['signed'],'>',.40),('split',r['choose'],'>',.75),
       ('together',base['agree']-r['agree'],'>',.03),
       ('apart',r['opposite']-base['opposite'],'>',.30),
       ('sets',r['signed']-s['signed'],'>',.14)]
    contrasts(work,'garden_tests',tests)


if __name__=='__main__':
    primary(Path(sys.argv[1]))
