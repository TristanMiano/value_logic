"""Test revisions on an evidence stream revealed only as the firm purchases it."""
from pathlib import Path
from math import sqrt, log, log1p
import numpy as np
from numba import njit
from scipy.special import dawsn
from scipy.integrate import cumulative_simpson
from scipy.optimize import brentq

T, CUT = 1<<17,1<<12
LO,HI = .05,.45
CASES = ((.0001,0.),(.01,0.),(.1,0.),(.01,3/19))
METHODS = ('adaptive','common','calendar','free revision')
PIECES = 32
SIZE = 128
FILE = Path(__file__).with_name('revision.npz')
GRID = 4096


def functions():
    b = np.linspace(0,6,120001)
    D = np.sqrt(2)*dawsn(b/np.sqrt(2))
    F = cumulative_simpson(2*D,x=b,initial=0.)
    L = np.divide(b,D,out=np.ones_like(b),where=D>0)
    cost = L*F-b*b
    assert np.min(np.diff(cost[3:]))>0
    return b,F,L,cost


def world(p,a):
    return (1-a)*p*(1-p)/(a+2*(1-a)*p)


class Curve:
    def __init__(self,k,a):
        self.k = k
        self.a = a
        self.b,self.F,self.L,self.price = functions()
        self.p = np.linspace(LO,HI,GRID+1)
        self.h = world(self.p,a)
        self.average = np.trapezoid(self.h,self.p)/(HI-LO)
        self.boundary = self.bound(self.h)
        self.common = float(self.bound(self.average))
        self.ratio = brentq(lambda u:u*log(u)-u+1-k/self.average,1.,20.)
        self.calendar = np.unique(np.r_[1,np.floor(self.ratio**np.arange(
            1,int(np.ceil(log(T)/log(self.ratio))))).astype(int),T])
        assert self.calendar[-1]==T and self.calendar[0]==1

    def bound(self,h):
        return np.interp(self.k/h,self.price,self.b)

    def evaluate(self,h):
        z = self.bound(h)
        return h*np.interp(z,self.b,self.L),1/np.interp(z,self.b,self.F)

    def inverse(self,freq):
        assert self.a==0.
        f = self.evaluate(self.h)[1]
        return np.interp(freq, f[::-1], self.p[::-1])


@njit
def trajectory(p, seed):
    # Endpoint densities permit the mean of the truncated beta to be
    # updated from the two endpoint likelihood ratios by one integration
    # by parts. The simulated firm sees only the prefix of purchased cases.
    np.random.seed(seed)
    m = np.empty(T+1)
    m[0] = .25
    x = 0
    left = 1./(HI-LO)
    right = left
    for n in range(1,T+1):
        if np.random.random()<p:
            x += 1
            left *= LO/m[n-1]
            right *= HI/m[n-1]
        else:
            left *= (1-LO)/(1-m[n-1])
            right *= (1-HI)/(1-m[n-1])
        if left<1.e-200:
            left = 0.
        if right<1.e-200:
            right = 0.
        m[n] = (x+1+left*LO*(1-LO)-right*HI*(1-HI))/(n+2)
        assert LO<=m[n]<=HI
    return m


@njit
def bound(m,curve):
    x = min(GRID,max(0.,(m-LO)*GRID/(HI-LO)))
    j = min(GRID-1,int(x))
    return curve[j]+(curve[j+1]-curve[j])*(x-j)


@njit
def active(p, seq, method, curve, common, a, seed):
    # Rows are the early and late intervals. Columns give operating
    # excess integrated over fee and outcome, reissues and paid labels
    # (including any cases with a zero fee).
    np.random.seed(seed)
    logrows = np.zeros((2,3))
    q = seq[0]
    count = 0
    time = 0
    while time<T:
        s = a+2*(1-a)*q
        wait = 1+int(log1p(-np.random.random())/log1p(-s))
        until = min(T,time+wait)
        early = max(0,min(until,CUT)-time)
        cost = (1-a)*(q-p)**2
        logrows[0,0] += early*cost
        logrows[1,0] += (until-time-early)*cost
        if time+wait>T:
            break
        time = until
        count += 1
        logrows[int(time>CUT),2] += 1
        if time==T:
            break
        m = seq[count]
        if method==3:
            q = m
            continue
        z = common if method==1 else bound(m,curve)
        if (count+1)*(m-q)**2>=z*z*m*(1-m):
            logrows[int(time>=CUT),1] += 1
            q = m
    return logrows


@njit
def periodic(p, seq, dates, a, seed):
    np.random.seed(seed)
    rows = np.zeros((2,3))
    start = 0
    count = 0
    for stop in dates:
        q = seq[count]
        if start>0:
            rows[int(start>=CUT),1] += 1
        for j in range(2):
            length = max(0,min(stop,CUT)-start) if j==0 else max(0,stop-max(start,CUT))
            if length>0:
                rows[j,0] += length*(1-a)*(q-p)**2
                extra = np.random.binomial(length,a+2*(1-a)*q)
                rows[j,2] += extra
                count += extra
        start = stop
    return rows


@njit
def tests(p,seeds,curves,common,calendars,A):
    out = np.empty((len(p),len(A),4,2,3))
    for i in range(len(p)):
        seq = trajectory(p[i],seeds[i,0])
        for c in range(len(A)):
            for j in range(4):
                seed=seeds[i,1+4*c+j]
                if j==2:
                    val = periodic(p[i],seq,calendars[c],A[c],seed)
                else:
                    val = active(p[i],seq,j,curves[c],common[c],A[c],seed)
                out[i,c,j,:,:] = val
    return out


def run():
    rng = np.random.default_rng(92171984)
    g = [Curve(k,a) for k,a in CASES]
    p = rng.uniform(LO,HI,size=(PIECES,SIZE))
    # Unique 32-bit seeds. Outcomes shared by label number across policies.
    v = PIECES*SIZE*(1+4*len(CASES))
    seeds = rng.choice(2**31,size=v,replace=False).reshape(PIECES,SIZE,-1)
    data = []
    for i in range(PIECES):
        z = tests(p[i],seeds[i],np.array([x.boundary for x in g]),
                  np.array([x.common for x in g]),tuple(x.calendar for x in g),
                  np.array([x.a for x in g]))
        assert np.isfinite(z).all() and z.min()>=0
        assert (z[:,:,:,0,2]<=CUT).all() and (z[:,:,:,1,2]<=T-CUT).all()
        data.append(z)
        print("block",i,flush=True)
    np.savez_compressed(FILE,rows=data,p=p,cases=CASES,methods=METHODS,T=T,cut=CUT)


if __name__=='__main__':
    run()
