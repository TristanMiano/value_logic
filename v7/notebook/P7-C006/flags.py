"""A single-state score for four realizations at each dock.

The current flag and power are observed, and each candidate destination's
flag is printed on the schedule. The assignment of closing risk is varied.
"""
from dataclasses import dataclass
from numba import njit
from ferry import X, BASE, DRAWS, worlds, FEATURE, recover, center, align, disagree
from support import np, unit, cos, rms

BITS=np.column_stack([np.tile(X,(2,1)),np.repeat([-1.,1.],64)])
P,Z=BITS[:,-2:].T
PZ=P*Z
DELTA=.16
NEW=.75-DELTA*PZ
N=len(P)
assert N==128
assert np.all(P[:32]==-1) and np.all(Z[:64]==-1)


@dataclass
class Panel:
    r:np.ndarray
    u:np.ndarray
    g:np.ndarray
    f:np.ndarray
    q:np.ndarray
    idx:np.ndarray
    alt:np.ndarray


def schedule(idx,rng):
    draw=rng.integers(0,2,(32,DRAWS,2))*64
    # z assignment is identical across battery twins for compulsory choices.
    t=idx.copy()+np.concatenate((draw,draw))
    tied=idx[...,0]==idx[...,1]
    t[...,1]=np.where(tied,t[...,0],t[...,1])
    return np.concatenate((t,t))


def exogenous(keys):
    w=worlds(keys)
    extras=[]
    for j,k in enumerate(keys):
        gen=np.random.default_rng([5247,k])
        b=gen.normal(size=(3,FEATURE.shape[1]))
        b[:,5:]*=.5
        g,f,q=unit(b@FEATURE[:32].T)
        extras.append((.10*g,.08*f,.12*q,schedule(w.idx[j],gen),schedule(w.alt[j],gen)))
    return Panel(w.r[:,:32],w.u[:,:32],*(np.stack(z) for z in zip(*extras)))


def compose(r,u,g,f,q,h):
    return (np.tile(r,4)+np.tile(u,4)*h+P*np.tile(g,4)+Z*np.tile(f,4)+PZ*np.tile(q,4))


def credits(w,kind):
    return (w.r,w.u,w.g*(kind!='neutral'),w.f*(kind!='neutral'),w.q*(kind=='pair'))


def case(w,kind,pattern):
    h=BASE+DELTA*dict(power=P,cross=PZ,flip=-PZ)[pattern]
    return compose(*credits(w,kind),h),h


def residual(v,idx,h):
    b=np.arange(len(v))[:,None,None,None]
    return v-(1-h)*v[b,idx].max(-1).mean(-1)


def proj(d,term=1.):
    return (d*term).reshape(len(d),4,32).mean(1)


def separate(d,pattern):
    axis=dict(power=P,cross=PZ,flip=-PZ)[pattern]
    u=proj(d,axis)/DELTA
    g=proj(d,P)*(pattern!='power')
    f=proj(d,Z)
    q=proj(d,PZ)*(pattern=='power')
    return proj(d)-BASE*u,u,g,f,q


def two(d,e):
    u=proj(d-e,PZ)/(2*DELTA)
    avg=.5*(d+e)
    return proj(avg)-BASE*u,u,proj(avg,P),proj(avg,Z),proj(avg,PZ)


@njit(cache=True)
def solve(y,h,idx,score,opt=True):
    v=y.copy()
    for i in range(len(v)):
        z=v[i]
        m=idx[i]
        fixed=score[i]
        nxt=np.empty_like(z)
        for j in range(300):
            diff=0.
            for a in range(N):
                total=0.
                for b in range(DRAWS):
                    k,l=m[a,b,0],m[a,b,1]
                    if opt:
                        total+=max(z[k],z[l])
                    elif fixed[k]==fixed[l]:
                        total+=.5*(z[k]+z[l])
                    else:
                        total+=z[k] if fixed[k]>fixed[l] else z[l]
                val=y[i,a]+(1-h[a])*total/DRAWS
                diff=max(diff,abs(z[a]-val))
                nxt[a]=val
            z[:]=nxt
            if diff<1e-10:
                break
        else:
            raise RuntimeError('slow mixing')
    return v


class Target:
    def __init__(self,w,kind):
        self.idx=w.alt
        self.y=compose(*credits(w,kind),NEW)
        self.v=self.plan(self.y)
        self.base=self.test(0*self.v)
        self.gain=self.test(self.v)-self.base

    def plan(self,y):
        return solve(y,NEW,self.idx,y)

    def test(self,v):
        return solve(self.y,NEW,self.idx,v,False).mean(-1)

    def quality(self,v):
        return (self.test(v)-self.base)/self.gain


REGIMES=[(kind,p) for kind in ('neutral','separate','pair')
         for p in ('power','cross','flip') if p!='flip' or kind=='pair']
