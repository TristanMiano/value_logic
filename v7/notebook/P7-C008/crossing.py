"""P7-C008. Learning what to pay two different judges.
Each observation is the signed difference in earnings between two opposing
assignments before fees. Only one appointment need be implemented. With the
known zero-sum outputs the other would have given the opposite earnings.
"""
from pathlib import Path
import time
import argparse
import numpy as np
from numba import njit, prange, set_num_threads
from evidence import child, save_means, stamp, grade, table

TOLL = 2.
BATCH = 40
CHECK = np.array([0,16,64,256,1024,4096,8192],np.int64)
# History, advance hires among 40, bound, model, speeds of learning p and d.
# The learner knows M unless it is in the learn arm.
TREATMENTS = [
    ("withdraw",0,.85,"box",1,1),
    ("withdraw",0,.85,"box",16,1),
    ("withdraw",2,.85,"box",16,1),
    ("both",0,.85,"box",1,1),
    ("both",2,.85,"box",1,1),
    ("both",30,.85,"box",1,1),
    ("both",2,.85,"learn",1,1),
    ("both",30,.85,"learn",1,1),
    ("both",2,.85,"smooth",1,1),
    ("both",30,.85,"smooth",1,1),
    ("both",2,.85,"exact",1,1),
    ("both",15,.50,"box",1,32),
    ("both",15,1.2,"box",1,32),
    ("both",15,1.2,"box",1,1),
    ("premium",2,.85,"box",16,1),
    ("premium",2,.85,"box",1,16),
    ("odds",2,.85,"box",16,1),
    ("odds",2,.85,"box",1,16),
    ("naive",2,.85,"box",1,1),
    ("naive",30,.85,"box",1,1),
    ("both",2,.85,"joint",1,1),
    ("both",10,.85,"box",1,1),
    ("both",10,.85,"exact",1,1),
    ("both",15,.5,"box",1,8),
    ("both",15,1.2,"box",1,8),
    ("both",15,1.2,"exact",1,8),
    ("both",10,.85,"learn",1,1),
    ("both",10,.85,"smooth",1,1),
]
KINDS = ["withdraw", "both", "premium", "odds", "naive"]
MODEL = ["box", "learn", "smooth", "exact", "joint"]


def worlds(roots):
    data = []
    for k in roots:
        g = np.random.default_rng(child(k,831))
        data.append([g.uniform(.45,.8),g.uniform(.30,.38),g.uniform(.60,.72),
                     g.uniform(-.8,.8),g.uniform(-.8,.8)])
    return np.array(data)


def design(treatments):
    return np.array([(KINDS.index(h),k,b,MODEL.index(a),p,d)
                     for h,k,b,a,p,d in treatments])


@njit(cache=True)
def clip(a,b):
    return max(-b,min(a,b))


@njit(cache=True)
def update(x,b,grad,smooth):
    if not smooth:
        return clip(x-grad,b)
    # Update the preactivation c of x=b*tanh(c).
    y = clip(x/b,1.-1e-13)
    return b*np.tanh(np.arctanh(y) - b*(1-y*y)*grad)


@njit(cache=True)
def moments(seed,r,T):
    """Sufficient statistics of 40 iid signed contracts per update.
    First k used in advance, remaining 40-k for ordinary hiring.
    The same weather and disturbances are used for all allocations.
    """
    np.random.seed(seed)
    sums = np.zeros((T,41,8))
    for t in range(T):
        for j in range(40):
            V = 1. if np.random.rand()<.5 else -1.
            I = V * (1. if np.random.rand()<(1+r)*.5 else -1.)
            SV = 1. if np.random.rand()<(1+r)*.5 else -1.
            err = .14*np.random.randn()
            y = sums[t,j+1]
            z = sums[t,j]
            y[0] = z[0]+V
            y[1] = z[1]+I*V
            y[2] = z[2]+V*err
            y[3] = z[3]+I
            y[4] = z[4]+err
            y[5] = z[5]+SV
            y[6] = z[6]+SV*I
            y[7] = z[7]+SV*err
    return sums


@njit(cache=True)
def play(env, seed, tests, checks):
    r,old,M,p0,d0 = env
    T = checks[-1]
    sums = moments(seed,r,T)
    end = np.zeros((len(tests),len(checks),3))
    for i in range(len(tests)):
        kind,kf,b,h,sp,sd = tests[i]
        k = int(kf)
        D = 0. if kind == 0 else old
        p = -r if kind == 1 or kind == 3 else r
        d = -old if kind == 1 or kind == 2 else old
        m = M
        if kind == 4:
            p,d = p0,d0
        pos = 0
        audits,prod = 0.,0.
        for t in range(T+1):
            if t == checks[pos]:
                end[i,pos,0] = p
                end[i,pos,1] = d
                end[i,pos,2] = m
                pos += 1
                if t == T:
                    break
            eta = .35 / (1.+t/512)
            a = eta*sp/max(sp,sd)
            c = eta*sd/max(sp,sd)
            if h == 3:
                slope = (40-k)*(p*d-r*D)/40
                level = (40-k)*(m-M)/40
                earlier = k*(p*m-r*M)/40
            else:
                v = sums[t,40]-sums[t,k]
                z = sums[t,k]
                # (model price minus gross return) times (V,1) or 1.
                slope = ((40-k)*p*d+(m-M)*v[0]-D*v[1]-v[2])/40
                level = ((40-k)*(m-M)+p*d*v[0]-D*v[3]-v[4])/40
                earlier = (k*p*m-M*z[5]-D*z[6]-z[7])/40
            if h == 4:
                # Fit aggregate advance price and ordinary slope on exactly
                # the same hires. Use the model's known matching scale.
                audits += M*z[5]+D*z[6]+z[7]
                prod += D*v[1]+v[2]
                p = clip(audits/((t+1)*k*M),1.)
                d = clip(prod/((t+1)*(40-k)*p),b) if p != 0 else 0.
                continue
            dp = slope*d+earlier*m
            dd = slope*p
            dm = level+earlier*p
            p = update(p,1.,a*dp,h==2)
            d = update(d,b,c*dd,h==2)
            if h == 1:
                m = update(m,1.,eta*dm,False)
    return end


@njit(cache=True,parallel=True)
def batch(env,seeds,tests,checks):
    values = np.empty((len(env),len(tests),len(checks),3))
    for i in prange(len(env)):
        values[i] = play(env[i],seeds[i],tests,checks)
    return values


def population(roots,tests=TREATMENTS,checks=CHECK):
    truth = worlds(roots)
    keys = np.array([child(k,832) for k in roots])
    return truth,batch(truth,keys,design(tests),checks)


def cost(p,d,m,r,D,M,k):
    """Per-hire mean regret on new appointed jobs."""
    return ((40-k)*((m-M)**2+(p*d-r*D)**2)+k*(p*m-r*M)**2)/(40*4*TOLL)


def pilot():
    t0 = time.time()
    truth,grid = population(np.arange(100,196))
    for i,condition in enumerate(TREATMENTS):
        h,k,b,a,*speeds = condition
        r,T,M = truth[:,:3].T
        D = 0 if h=="withdraw" else T
        p,d,m = grid[:,i,-1,:].T
        print(i,h,k,b,a,*speeds, np.round([p.mean(),d.mean(),m.mean(),
                                  np.mean(d<-.6),np.mean(d>.15),np.mean(p<0),
                                  cost(p,d,m,r,D,M,k).mean()],4))
    print(round(time.time()-t0,3),"seconds")


if __name__=="__main__":
    set_num_threads(8)
    pilot()
