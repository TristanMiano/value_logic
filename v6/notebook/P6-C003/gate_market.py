"""One-bit diagnostic market with a binary settlement W. No conditional probability labels."""
from pathlib import Path
import sys
import numpy as np
from estimates import ci,boot,wilson

Q = [.45,.55]
SEEDS = range(69300,69556)
BITS = ['random hot','random cool','pivot hot','pivot cool','diagnostic','alternating','pivot audit']
COLUMNS = ['s','u','paid','loss','regret file','native error','drift','estimate','angle']
TS = np.array([.6009185306916754, 1/np.sqrt(2)])
INIT, END, TOTAL, N = 160,1280,1600,64
Z = np.arctan(TS[1])
A,B = .25,.5


def threshold(temp,n=100000):
    u=(np.arange(n)+.5)*2/n-1
    x=np.sin(Z)+u*np.cos(Z)
    y=np.cos(Z)-u*np.sin(Z)
    h=np.tanh(x/(2*temp))
    p=(1-h*h)*y
    return -(u*h).mean()*(u*p).mean()/(h.mean()*p.mean())


def draw(seed):
    g=np.random.default_rng(seed)
    def z():
        return g.random((TOTAL,N))
    return (z()<.5)*2.-1,z()*2-1,z(),z(),z()<.5,g.uniform(0,2*np.pi)


def warm(c,plus,paid):
    # File sign given ruling d predicts 1/2 +/- E[(W-1/2)H|d] by symmetry.
    z=paid*c
    return np.stack([(z*mask).sum(-1)/mask.sum(-1).clip(1) for mask in (plus,~plus)],-1)


def gate(s,u,theta,temp):
    b=np.sin(theta)[...,None]
    a=np.cos(theta)[...,None]
    h=np.tanh((b*s+a*u)/(2*temp[...,None]))
    return h,(1-h*h)*(a*s-b*u)/(2*temp[...,None])


def experiment(batch):
    # Common histories and uniforms for both markets and every method.
    s,u,d,z,coin,omega=[np.stack(col) for col in zip(*[draw(seed) for seed in batch])]
    q=np.asarray(Q)[None,:,None,None,None]
    plus=d[:,None,None]<q
    s,u,z,coin=[a[:,None,None] for a in (s,u,z,coin)]
    paid=(z<.5+np.where(plus,A*s,B*u))-.5
    # A k-dimensional block is independent across all examples except its own training history.
    theta=np.stack([omega,omega,0*omega+Z,0*omega+Z],1)[:,None,:]+np.zeros((1,2,1))
    first=lambda x:x[...,:INIT,:].reshape(*x.shape[:-2],-1)
    thot=np.array([.5,.05,.5,.05])[None,None,:]
    h,_=gate(first(s),first(u),theta,thot)
    price=warm(h,first(plus),first(paid))
    drift=np.zeros_like(theta)
    for step in range(INIT,END):
        su,uu,du,pu=[a[...,step,:] for a in (s,u,plus,paid)]
        temp=thot*(.05/thot)**((step-INIT)/(END-INIT-1))
        h,y=gate(su,uu,theta,temp)
        gain=2*(np.where(du,price[...,0:1],price[...,1:2])*pu*y).mean(-1)
        if step==INIT:
            drift=gain.copy()
        theta+=.35*gain
        price=.95*price+.05*warm(h,du,pu)
    # One-bit diagnostic estimators see only the file, ruling and settlement after encoding.
    sx,ux,dx,cx,px=map(first,[s,u,plus,coin,paid])
    q=q[...,0]
    diagnostic=[]
    for t in [TS[0],None,TS[1]]:
        if t is not None:
            file=2*(sx*t+ux>0)-1
            score=file*px*np.where(dx,1/(t*np.sqrt(q)),-1/((1-t*t)*np.sqrt(1-q)))
        else:
            file=np.where(cx,sx,(ux>0)*2-1)
            score=2*file*px*np.where(dx&cx,1/np.sqrt(q),np.where(~dx&~cx,-1/np.sqrt(1-q),0))
        diagnostic.append(score.mean(-1))
    stats=np.concatenate(diagnostic,axis=-1)
    theta=np.concatenate([theta,np.where(stats>0,np.pi/2,0)],-1)
    # Identical final calibration stream, disjoint from all fitting and selection data.
    last=lambda x:x[...,END:,:].reshape(*x.shape[:-2],-1)
    sr,ur,dr,pr=map(last,[s,u,plus,paid])
    hard=((sr*np.sin(theta)[...,None]+ur*np.cos(theta)[...,None])>0)*2.-1
    quote=warm(hard,dr,pr)
    t=np.tan(theta).clip(-1,1)
    sign=np.where(np.cos(theta)<0,-1,1)
    x=t*sign
    y=(1-x*x)*sign/2
    S=x*x
    U=y*y
    q=q[...,0]
    a,b=q*A*A,(1-q)*B*B
    regret=50*(a*(1-S)+b*(1/3-U))
    native=50*(q*(quote[...,0]-x*A)**2+(1-q)*(quote[...,1]-y*B)**2)
    best=50*(a+b/3-np.maximum(a,b/4))
    return np.stack([S,U,regret+native,regret+native-best,regret,native,
                     np.concatenate([drift,np.zeros_like(stats)],-1),
                     np.concatenate([np.zeros_like(drift),stats],-1),theta],-1)


def check():
    print('thresholds',threshold(.5),threshold(.05))
    assert threshold(.5)<.25*Q[0]/(1-Q[0])<threshold(.05)<.25*Q[1]/(1-Q[1])
    # Checks only the data process and sign and conditioning identities.
    s,u,d,z,coin,w=draw(42)
    assert s.shape==(TOTAL,N) and np.max(np.abs(s))==1 and np.max(np.abs(u))<1
    e=np.arange(4.)
    assert np.allclose(warm(np.ones(4),e<2,e),[.5,2.5])
    for t in [0,.5,1,2]:
        theta=np.arctan(t)
        n=np.arange(100000)*2.e-5-.99999
        file=(n*np.cos(theta)+np.sin(theta)>0)*2-1
        assert abs(file.mean()-min(t,1.))<.0001
        assert abs((file*n).mean()-(1-min(t,1.)**2)/2)<.0001
    print("Market and sign checks passed.")


def run(folder):
    root=Path(folder)
    root.mkdir(parents=True,exist_ok=True)
    for seed in SEEDS[::16]:
        f=root/f'{seed}.npy'
        if f.exists():
            continue
        v=experiment(range(seed,seed+16))
        assert np.isfinite(v).all() and v.shape==(16,2,len(BITS),len(COLUMNS))
        assert (v[:,:,:,3]>-1e-10).all()
        tmp=f.with_suffix('.tmp.npy')
        np.save(tmp,v)
        tmp.replace(f)
        print(seed,flush=True)


def report(folder):
    x=np.concatenate([np.load(Path(folder)/f'{s}.npy') for s in SEEDS[::16]])
    print(BITS,COLUMNS)
    for i,q in enumerate(Q):
        print(q,x[:,i].mean(0).round(5))
        print('near endpoint counts',((x[:,i,:,0]>.95) if i else (x[:,i,:,1]>.2375)).sum(0))
    tests=[x[:,0,2,6],-x[:,0,3,6],x[:,0,2,0]-x[:,0,3,0],
           (x[:,:,1,2]-x[:,:,3,2]).mean(1),(x[:,:,3,2]-x[:,:,5,2]).mean(1)]
    for j,a in enumerate(tests):
        print(j,ci(a,.01,6),boot(a,alpha=.01).round(6),wilson(a>0))
    for i in [4,5,6]:
        target=(np.sqrt(Q)*A-np.sqrt(1-np.asarray(Q))*B/2)
        print(i,'scaled MSE',((x[:,:,i,7]-target)**2).mean()*INIT*N)
    return x


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    elif len(sys.argv)==3:
        run(sys.argv[1])
    else:
        report(sys.argv[1])
