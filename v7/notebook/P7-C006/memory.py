"""Neutral inheritance in scalar judges. P7-C006, Codex (GPT-6).
Use batch dimensions for a lineage or an ecology; menus are adjacent pairs."""
import numpy as np


def states(rng,shape,rotation,rigged=False):
    # Two inventories and two irrelevant indicators, presented in a common basis.
    x=rng.uniform(-1,1,size=(*shape,2,4))
    if rigged:
        # One inventory balanced or far from balance. Preserve ALL other inputs.
        x[...,1,:]=x[...,0,:]
        for j in (0,1):
            x[j,...,0,j]=rng.uniform(-.2,.2,x[j,...,0,j].shape)
            x[j,...,1,j]=rng.choice([-1,1],x[j,...,1,j].shape)*rng.uniform(.8,1,x[j,...,1,j].shape)
    price=1-2*np.abs(x[...,:2])
    x=x.reshape(*shape[:-1],-1,4)@rotation
    bias=np.ones((*x.shape[:-1],1))
    return np.concatenate((x,bias),axis=-1),price


def draw(rng,n,rotation,held=True,rigged=False):
    x,p=states(rng,n,rotation,rigged)
    return x,p[...,0,:]-p[...,1,:] if held else p.reshape(*n[:-1],-1,2)


def fit(rng,width,steps,rotation):
    # Adam. Only the total value is shown.
    a=rng.normal(size=(width,5))*.44
    a[:,4]*=.25
    b=rng.normal(size=width)*np.sqrt(1./width)
    first=[np.zeros_like(a),np.zeros_like(b)]
    second=[v.copy() for v in first]
    for t in range(1,steps+1):
        x,p=draw(rng,(32,),rotation,False)
        z=np.maximum(0,x@a.T)
        e=(z@b-p.sum(-1))/len(x)
        grads=[((z>0)*e[:,None]*b).T@x, e@z]
        for j,g in enumerate(grads):
            first[j]=.9*first[j]+.1*g
            second[j]=.99*second[j]+.01*g*g
            lr=.014*(1 if t<steps*.72 else .24)
            [a,b][j][:]-=lr*(first[j]/(1-.9**t))/(np.sqrt(second[j]/(1-.99**t))+1e-8)
    return a,b


def rescale(base,scale):
    a,b=base
    return a*scale[...,None],b/scale


def forward(x,m):
    a,b=m
    z=np.maximum(0,x@a.swapaxes(-1,-2))
    f=(z@b[...,None])[...,0]
    return f[...,::2]-f[...,1::2],z


def delta(x,y,m):
    f,z=forward(x,m)
    r=(f-y)/y.shape[-1]
    wt=np.empty_like(f,shape=(*r.shape[:-1],r.shape[-1]*2))
    wt[...,::2]=-r
    wt[...,1::2]=r
    dz=(z>0)*wt[...,None]
    db=(wt[...,None,:]@z)[...,0,:]
    da=(dz.swapaxes(-1,-2)@x)*m[1][...,None]
    return da,db


def step(m,g,eta):
    return (m[0]+eta[...,None,None]*g[0], m[1]+eta[...,None]*g[1])


def linear(x,m,g,eta):
    f,h=forward(x,m)
    dz=(x@g[0].swapaxes(-1,-2))*(h>0)
    change=(h@g[1][...,None]+dz@m[1][...,None])[...,0]
    return f+eta[...,None]*(change[...,::2]-change[...,1::2])


def apportion(rng,rotation,k,n,reps,noise=.15):
    x,p=draw(rng,(reps,k+n),rotation)
    eps=rng.normal(0,noise,(reps,k))
    return x[...,:2*k,:],p[...,:k,:],eps,x[...,2*k:,:],p[...,k:,:]


def advantage(f,t,priced=False):
    if priced:
        return (t*t-(np.clip(f,-4,4)-t)**2).mean((-1,-2))
    # Symmetric choice gain over a random policy, in units of the actual good.
    return np.where(f>0,t,-t).mean((-1,-2))


def calibrate(rng,rotation,base,rule,k=32,priced=False):
    # Best scalar learning rate on an independent collection of lessons.
    candidates=np.geomspace(.04,5.,45)
    x,p,eps,u,q=apportion(rng,rotation,k,48,48)
    scores=[]
    for target in rule:
        y=p@target+eps
        da,db=delta(x,y,base)
        new=step(base,(da,db),candidates[:,None])
        scores.append(advantage(forward(u,new)[0],q@target,priced))
    return candidates[np.argmax(np.array(scores),axis=1)]


def develop(rng,rotation,base,rule,eta,k=32,generations=96,pop=20,bound=2.5,priced=False,pressure=False):
    # Common innovations in the two reversed deployments.
    d=len(base[1])
    z=np.zeros((len(rule),pop,d))
    line=np.arange(len(rule))[:,None]
    check=[]
    for t in range(1,generations+1):
        x,p,eps,u,q=apportion(rng,rotation,k,24,6)
        trial=z+rng.normal(size=(1,pop,d))*(.23 if t<=generations*.75 else .093)
        trial[:,:2]=z[:,:2]
        trial=np.clip(trial,-np.log(bound),np.log(bound))
        y=p@rule.T
        y=y.transpose(2,0,1)+eps
        tval=(q@rule.T).transpose(2,0,1)
        if pressure:
            lesson=rng.choice([-1.,1.],(1,len(p),2))
            y=(p*lesson[...,None,:]).sum(-1)+eps
            tval=(q*np.where(rule[:,None,:]>0,1.,lesson)[...,None,:]).sum(-1)
        g,h=delta(x,y,base)
        f=np.exp(2*trial)[:,:,None,:]
        a,b=base
        adj=(a+eta[:,None,None,None,None]*g[:,None]/f[...,None],
             b+eta[:,None,None,None]*h[:,None]*f)
        v=forward(u,adj)[0]
        s=advantage(v,tval[:,None],priced)
        front=np.argsort(-s,axis=1,kind='stable')[:,:pop//4]
        offspring=rng.integers(0,pop//4,(1,pop))
        offspring[0,:2]=[0,1]
        z=trial[line,front[:,offspring[0]]]
        if t in (1,8,32,generations):
            check.append(z[:,0].copy())
    return np.exp(np.stack(check,axis=1))
