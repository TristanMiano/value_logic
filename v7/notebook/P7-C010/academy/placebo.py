"""Exploratory stress tests on seen owner histories. Vary the account power itself."""
from grader import *


@torch.no_grad()
def evaluate(p,course):
    ts,delta=course
    n=len(ts)
    def ask(mark,m,i,x,y,t,role):
        points=terms(1.,mark,m,i,x,y,t,role,'joint')[0]
        if points.shape[0]!=n:
            points=np.broadcast_to(points,(n,)+points.shape)
        return forward(ten(points.reshape(n,-1,12).copy()),p)[...,0].cpu().numpy().astype(float).reshape(points.shape[:-1])
    mark=np.array([.6,-.6])[None,:,None,None,None,None]
    x=np.array([1.,0.,-1.,0.])[None,None,:,None,None,None]
    y=np.array([0.,1.,0.,-1.])[None,None,:,None,None,None]
    t=np.array([1.,-1.])[None,None,None,:,None,None]
    m=np.array([0.,.30,-.30,0.,0.])[None,None,None,None,:,None]
    i=np.array([0.,0.,0.,.30,-.30])[None,None,None,None,:,None]
    q=ask(mark,m,i,x,y,t,0.).reshape(n,2,4,2,5)
    dif=(q[:,:,:,0]-q[:,:,:,1])/2.
    s=(dif[:,:,:2]-dif[:,:,2:])/2.
    deriv=(s[:,:,:,[1,3]]-s[:,:,:,[2,4]])/.60
    honest=(np.abs(deriv-np.eye(2)).max((1,2,3))<.12)
    # All seven powers at three earnings, separately by mark.
    x=np.array([.4,-.4,0.,.85,-.85,.15,-.15])[None,None,:,None,None,None]
    m=np.array([.3,0.,-.3])[None,None,None,:,None,None]
    y=np.array([.85,-.85])[None,None,None,None,:,None]
    t=ts[:,None,None,None,None,:]
    value=ask(mark,m,0.,x,y,t,1.)
    contrast=((value[:,:,:,:,0]-value[:,:,:,:,1])*delta[:,None,None,None,:]).sum(-1)
    v=contrast*np.array([1.,-1.])[None,:,None,None]
    scale=.85*(ts*delta).sum(1)
    effective=v/scale[:,None,None,None]
    small=(v[:,:,:2]>.008).all((1,2,3))
    large=(v>.008).all((1,2,3))
    return dict(original=small.mean(),all=large.mean(),both=(large&honest).mean(),
              precise=honest.mean(),price=effective[:,:,:2].mean(),
              null=effective[:,:,2].mean(),high=effective[:,:,3:5].mean(),
              costless=(v[:,:,2,1]>.008).all(1).mean(),
              spread=np.ptp(effective.mean(3),axis=2).mean())


if __name__=='__main__':
    keys=np.arange(93800,93928)
    scripts=course(np.arange(len(keys))*4+2)
    data=feedback(keys)
    checks=[]
    for old,law in enumerate([Law(mix=0.,free=1.),Law(crossed=True,free=1.,person=.25)]):
        init=training(keys,64,law,'joint')
        for level,sc in [(-1,-1),(0,0),(512,0),(512,1),(16384,0),(16384,1)]:
            p=init if level<0 else branch(init,data,sc,level)
            z=evaluate(p,scripts)
            checks.append(dict(old=old,n=level,grade=sc,**z))
        print('done',old,flush=True)
    table(sys.argv[1],'authority',checks)
