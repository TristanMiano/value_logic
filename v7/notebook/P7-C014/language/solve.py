"""Exact-policy calculations for value.md, horizon.md and late.md.
python solve.py DEST. Only deterministic calculations, not a sample from nature.
"""
from pathlib import Path
import csv
import sys
import numpy as np
from numba import njit


def gains(k,theta=1.):
    m = np.arange(k+1,dtype=float)
    a = .5+1.5*theta/(k-1)
    z = np.zeros(k+1)
    b = .5-1.5*theta
    valid = m[1:]
    z[1:] = ((k-valid)*a*a+valid*np.maximum(a+(b-a)/valid,0.)**2)/(2*k)-.125
    assert z.min()>-1e-13 and np.all(np.diff(z[1:])<=1e-13)
    z[k] = 0.
    return z


@njit
def pay(w,c,flat):
    d = max(w-c,0.)
    if flat:
        return d
    return .5*d*d/(.5-c) if w<=.5 else w-(c+.5)/2


def chance(w,c,flat):
    return (w>c)*1. if flat else np.clip((w-c)/(.5-c),0.,1.)


@njit
def solve(z,h,c,flat,back):
    # Arrays indexed by m. t=(1-beta)V is excess per discounted period.
    # back<0 means no diagnosis after failure. Else it is the late fee.
    k = len(z)-1
    t = np.zeros(k+1)
    bids = np.zeros(k+1)
    after = np.zeros(k+1)
    t[1] = pay(z[1],c,flat)
    bids[1] = z[1]
    for m in range(2,k+1):
        u = z[m]+(h/k)*(t[1]+(m-1)*t[m-1])
        d = h*m/k
        # Solve y=R(y)+F(u-d*y-R(y)), R=[h*(t[1]-y)-back]+ /k.
        # First assume the retrospective option is not bought.
        for active in (0,1):
            if active==0:
                r,f = 0.,0.
            else:
                r,f = (h*t[1]-back)/k,h/k
            # y=r-f*y + F(bid), bid=u-r-(d-f)y
            scale = (d-f)/(1+f)
            w = u-(1+scale)*r
            gap = w-c
            if gap>0:
                if flat:
                    bid = c+gap/(1+scale)
                else:
                    # b + scale * (b-c)^2/(1-2c)=w
                    bid = c+2*gap/(1+np.sqrt(1+4*gap*scale/(1-2*c)))
            else:
                bid = w
            y = (r+pay(bid,c,flat))/(1+f)
            if back<0 or h*(t[1]-y)<=back or active==1:
                t[m],bids[m] = y,bid
                after[m] = h*(t[1]-y)
                break
    return t,bids,after


def critical(z,c,flat,back):
    k = len(z)-1
    b = pay(z[1],c,flat)
    if b==0:
        return np.inf
    start,end = 0., c*k/b*1.001
    for i in range(60):
        h = (start+end)/2
        t,w,y = solve(z,h,c,flat,back)
        if t[k]>0:
            end = h
        else:
            start = h
    return end


def csvfile(path,header,rows):
    with path.open('w',newline='',encoding='utf8') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        for row in rows:
            w.writerow([str(x) if isinstance(x,str) else f'{x:.11g}' for x in row])


def finite(k,lam,flat):
    z = gains(k)
    c = lam/k
    b = pay(z[1],c,flat)
    best = critical(z,c,flat,-1.)
    late = critical(z,c,flat,c)
    low = (lam-k*np.mean(z[2:]))*(k-1)/k
    assert low-1e-9<=best*b<=lam+1e-9
    bound = np.mean(z[2:k])+b/(k-2)
    if bound<c:
        assert abs(late*b-c)<1e-10
    assert np.isclose(z[1],(5*k+4)/(8*k*(k-1)))
    assert pay(gains(k,.1)[1],c,flat)==0
    return [k,lam,'constant' if flat else 'uniform',z[1],b,c,bound,best,
            best*b,low,late,best/late,chance(z[1],c,flat)]


def timeline(k,lam,h,flat,back):
    z = gains(k)
    c = lam/k
    t,b,a = solve(z,h,c,flat,back)
    beta = h/(1.+h)
    p = chance(b,c,flat)
    q = p[k]
    # Frequency of fully known code by a sampled date T, P(T=t)=(1-beta)*beta^t.
    # Stop upon identification. Starting already informed counts as a success.
    learned = np.zeros(k+1)
    learned[1] = 1.
    queries = np.zeros(k+1)
    # Probability of having exercised a late diagnostic by T.
    post = np.zeros(k+1)
    for m in range(2,k+1):
        retrospective = (back>=0 and a[m]>back+1.e-13)*(1-p[m])/k
        good = p[m]*(m-1)/k
        direct = retrospective+p[m]/k
        den = 1-beta+beta*(direct+good)
        learned[m] = beta*(direct+good*learned[m-1])/den
        post[m] = beta*(retrospective+good*post[m-1])/den
        queries[m] = (p[m]+beta*good*queries[m-1])/den
    if back==c and (np.mean(z[2:k])+t[1]/(k-2)<c):
        assert q<1e-8
        assert np.isclose((1+h)*t[k],max(0,h*t[1]-c)/(k-(k-1)*beta))
    return [k,lam,'constant' if flat else 'uniform',h,back,b[k],q,
            int(back>=0 and a[k]>back),t[k]*(1+h),t[1]*(1+h),
            queries[k],learned[k],post[k],1-p[1]]


def main(path):
    path.mkdir(exist_ok=True,parents=True)
    rows = [finite(2**n,L,F) for n in range(2,17)
            for L in [.1,.25,.5] for F in [True,False]]
    csvfile(path/'critical.csv','k lambda law z1 B c sufficient_cost h hB lower post_h ratio expert_checks',rows)
    rows = [timeline(k,.25,h,f,b) for k in [8,32,128,512,2048]
            for f in [True,False] for h in [1,10,100,1000,1e4,1e5,1e6]
            for b in [-1.,.25/k,.5/k,1./k,.10]]
    csvfile(path/'paths.csv','k lambda law h late_fee w early_p late_if_failed net expert early_count learned post expert_keeps',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
