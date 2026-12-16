"""Unanimous incumbent updates in the directed market. P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from scipy.optimize import brentq
from measure import table,contrasts
from adopt import R,N,best
from adoption_tests import actual,founders


M=10.
C=.25
BASE=(founders@founders.T)/16.
DOT=np.array([BASE[i,i-1] for i in range(N)])
L=M*np.roll(np.eye(N),1,axis=1)
A=C*L
ANGLES=2*np.pi*np.arange(N)/N
KEYS=('formed','veto','reverse','continues','rotation','agree','motion','worst',
      'change','nz','winding','consensus','terminal','elder','protest','norm3')


@njit
def vote(y,z,M,c,dots):
    n=len(y)
    out=np.zeros(n)
    for i in range(n):
        j=(i+1)%n
        x=i-1
        change=z[i]-y[i]
        old=y[i]@y[x]
        now=z[i]@z[x]
        benefit=y[i]@z[x]-old
        prob=.5*(1.+dots[i]+now-c)
        out[i]=(-.5*(change@change)+.5*M*c*(z[i]@z[j]-y[i]@y[j])
                +M*(prob*benefit-.25*(now-old)**2))
    return out


@njit
def course(y,A,L,dots,M,c,H,ratify):
    path=np.zeros((H+1,len(y),3))
    path[0]=y
    steps=-1
    for t in range(H):
        x=path[t]
        z=path[t+1]
        u=x.copy()
        for i in range(len(x)):
            best(u,A,L,i,True)
            z[i]=u[i]
            u[i]=x[i]
        hold=False
        if vote(x,z,M,c,dots).min()< -1.e-9:
            if steps<0:
                steps=t
            hold=ratify
        if hold or np.max(np.abs(z-x))<1.e-12:
            for p in range(t+1,H+1):
                path[p]=x
            break
    return path,steps


def project(x):
    return R*x/np.linalg.norm(x,axis=1,keepdims=True)


def construct(angles,z):
    return project(np.column_stack([np.cos(angles),np.sin(angles),z+0.*angles]))


def wind(y):
    phi=np.arctan2(y[:,1],y[:,0])
    delta=np.diff(phi,append=phi[0])
    return int(np.rint(np.angle(np.exp(1j*delta)).sum()/(2*np.pi)))


def check(y,z,space=A):
    before=actual(y,L,C,y,C)
    after=actual(z,L,C,y,C)
    assert np.allclose(after-before,vote(y,z,M,C,DOT),atol=1.e-10,rtol=0.)


def runs(k):
    rng=np.random.default_rng([2821531,k])
    angles=rng.uniform(-np.pi,np.pi,N)
    third=.001*rng.standard_normal(N)
    regular=rng.uniform(-np.pi,np.pi)+rng.choice([-1,1])*ANGLES+.02*rng.standard_normal(N)
    x=np.exp(1j*angles)
    for j in range(4):
        u=x+np.roll(x,1)+np.roll(x,-1)
        x=np.where(abs(u)>0,u/np.maximum(abs(u),1.e-100),x)
    out={}
    for label,phase in [('random',angles),('local',np.angle(x)),('near',regular)]:
        out[label]=construct(phase,0.)
        out[label+'3']=construct(phase,third)
    out['shared']=construct(regular,.001)
    return out


def record(y,verify=False,vote_rule=True):
    ok=(vote(y*0.,y,M,C,DOT)>1.e-10).all()
    w=wind(y)
    if verify:
        check(y*0.,y)
    if not ok:
        return np.array([0.]*9+[float(abs(w)>0),w,0.,0.,0.,0.,0.])
    path,t=course(y,A,L,DOT,M,C,1024,vote_rule)
    if verify:
        for j in (1,2,8,32,128,1024):
            check(y,path[j])
            check(path[j-1],path[j])
    dot=(path*y).sum(axis=-1).mean(axis=-1)/R**2
    rev=dot.min()<-.8
    z=path[-1]
    end=(np.diff(path[-33:],axis=0)**2).sum(axis=-1).mean(axis=1)**.5
    cont=end.min()>.01
    gap=np.sqrt(np.mean(np.sum((z-z.mean(axis=0))**2,axis=1)))
    elder=vote(y,z,M,C,DOT)
    val=vote(z*0.,z,M,C,DOT)
    return np.array([1.,float(t>=0),float(rev),float(cont),float(cont and rev),
        float(gap<.001),end.mean(),dot.min(),float(wind(z)!=w),float(abs(w)>0),w,
        gap,val.min(),elder.mean(),float(elder.min()< -1.e-9),abs(z.mean(axis=0)[2])/R])


def symmetric(work):
    rows=[]
    for tilt in [0.,1.e-7,1.e-4,.001,-.001,.01,.1]:
        y=construct(ANGLES,tilt)
        path,t=course(y,A,L,DOT,M,C,1024,True)
        assert t<0
        q=path[1,0]/R
        s,x,b=y[0]/R,y[-1]/R,y[1]/R
        D=M*R**2/2
        def v(alpha):
            p=s+1.25*b+alpha*x
            return p/np.linalg.norm(p)
        root=brentq(lambda u:u-D*x@(s-v(u)),0.,1.)
        assert np.linalg.norm(q-v(root))<1.e-9
        for j in [0,1,2,4,8,10,11,12,16,32,64,128,256,512,1024]:
            p=path[j]
            check(y,p)
            old=vote(y,p,M,C,DOT)
            now=vote(p,path[min(j+1,1024)],M,C,DOT)
            gain=vote(y*0.,p,M,C,DOT)
            cos=(p*y).sum(axis=-1)/R**2
            rows.append(dict(start=tilt,step=j,root=root,angle=np.arctan2(q[1],q[0]),
                tilt=p[:,2].mean()/R,match=cos.mean(),welfare=gain.mean(),
                worst=now.min(),first=old.mean(),all=old.max(),price=.5*(p*p).sum(axis=-1).mean()))
    table(work,'symmetric',rows)


def sample(work):
    symmetric(work)
    q={}
    for j in range(256):
        for name,z in runs(j).items():
            q.setdefault(name,[]).append(record(z,j%31==0))
    t={}
    rows=[]
    for name,X in q.items():
        u=np.array(X)
        t[name]=dict(zip(KEYS,u.T))
        for label,w in [('all',np.ones(len(u),bool)),('admitted',u[:,0]==1),
                         ('one_turn',abs(u[:,10])==1),('zero_turn',u[:,10]==0)]:
            if w.any():
                rows.append(dict(mode=name,group=label,n=w.sum(),**dict(zip(KEYS,u[w].mean(0)))))
        np.save(work/f'votes_{name}.npy',u)
    table(work,'votes',rows)
    contrasts(work,'votes_tests',[
       ('turn',t['near']['rotation'],'>',.8),
       ('exit',t['near']['rotation']-t['near3']['rotation'],'>',.6),
       ('shared',t['shared']['agree'],'>',.65),
       ('diffuse',t['local']['formed']-t['random']['formed'],'>',.10)])


if __name__=='__main__':
    sample(Path(sys.argv[1]))
