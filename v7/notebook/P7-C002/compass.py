"""Population calculations for own_scores.md and one_record.md. No learned buyers."""
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import minimize_scalar

from school import save

PI = np.pi
R = .2
K = R*np.sqrt(6)
S = 2*K/PI


def circle(n, offset):
    x = (np.arange(n)+offset)*(2*PI/n)
    # Contrast basis. v singles out outcome 0.
    u, v = np.array([0., 1, -1])/np.sqrt(2), np.array([2., -1, -1])/np.sqrt(6)
    a, b = np.cos(x)[:,None], np.sin(x)[:,None]
    return a*u+b*v, a*v-b*u, u, v


def polygons():
    rng = np.random.default_rng(161948)
    for m in (3, 4, 5, 6, 9, 12, 24, 64, 128, 256, 512, 1024, 4096):
        n, t, u, v = circle(m, .217)
        p = 1/3+R*n
        assert np.min(p-R*abs(t)) > 0
        bound = R*np.sin(PI/m)
        tied = np.cos(PI/m)*n+np.sin(PI/m)*t
        # Direct and neighboring vertices. All remaining vertices further in angle.
        for a in (tied, np.roll(tied, 1, axis=0)):
            assert np.max(abs((p*a).sum(1)-R*np.cos(PI/m))) < 2e-14
        sharp = R*(tied*t).sum()/m
        assert abs(sharp-bound) < 2e-14
        greatest = 0.
        for j in range(150):
            # Affine offsets and unequal lengths are allowed.
            k = [2,3,5,9,32][j % 5]
            angle = rng.uniform(0,2*PI,(k,1))
            arms = np.cos(angle)*u + np.sin(angle)*v
            if j % 2:
                arms *= rng.uniform(0,1,(k,1))
                arms += rng.uniform(-.12,.12,(k,1))
            chosen = arms[(p@arms.T).argmax(1)]
            greatest = max(greatest,abs(R*(chosen*t).sum()/m))
        assert greatest < bound+1e-13
        # Use the forecast choice in direction u, score in direction v.
        cross = (p@u>0).astype(float)@((p+R*t)@v)/m
        w = rng.normal(size=(33,3))
        w -= w.mean(1,keepdims=True)
        w /= np.linalg.norm(w,axis=1,keepdims=True)
        gains = (.5*(.5*(R*t@w.T))**2).mean(0)
        assert np.max(abs(gains-R**2/16)) < 1e-13
        yield dict(m=m, random_max=greatest, tied=sharp, bound=bound,
                   directed=cross, loss_min=gains.min(), loss_max=gains.max())


def record():
    # Sum directly over all y and a uniform grid. The winning unrestricted
    # partition of discrete observations is a cut after sorting posteriors.
    k = K
    for m in (30,100,300,1000,3000,10000,30000,100000):
        n,t,u,v = circle(m,.381)
        p = 1/3+R*n
        prior = (p/m).ravel()
        s = (R*t/p).ravel()
        assert abs(prior@s) < 1e-13
        order=np.argsort(-s)
        q=prior[order].cumsum()[:-1]
        c=(prior*s)[order].cumsum()[:-1]
        values=c*c/(q*(1-q))
        best=values.argmax()
        sign=values[(s>0).sum()-1]
        full=prior@(s*s)
        # Single public threshold paired with one class, then compressed.
        a=np.sign(n@u)
        paired=(np.outer(a,[1,-1,-1]).ravel()>0)
        f=prior@paired
        grouped=(prior@(paired*s))**2/(f*(1-f))
        yield dict(m=m, bit_sign=sign, bit_best=values[best], yes=q[best],
                   paired=grouped, full=full, per_job=R**2/16*sign)
    assert abs(full-1+np.sqrt(1-k*k)) < 1.e-12
    assert abs(values[best]-S*S)<1.e-9 and abs(grouped/S**2-4/9)<1.e-9


def arc(theta):
    c,s = np.cos(theta),np.sin(theta)
    return (theta-K*K*c*s)/PI,K*s*np.sqrt(1-K*K*c*c)/PI


def post(z,q,c):
    b=q+z*c
    return b,(z*q+c)/b,(z*(1-q)-c)/(1-b)


def last(z,t):
    b,u,v=post(z,*arc(t))
    return b*(u-z)**2+(1-b)*(v-z)**2


def vmax(f,left,right,n):
    # Refine all local grid maxima, include the endpoints.
    x = np.linspace(left,right,n+1)
    y = np.array([f(t) for t in x])
    tops = np.flatnonzero((y[1:-1]>y[2:]) & (y[1:-1]>=y[:-2]))+1
    v = [(y[-1],right),(y[0],left)]
    for i in tops:
        a = minimize_scalar(lambda t:-f(t),bounds=(x[i-1],x[i+1]),
                            method="bounded",options={"xatol":2.e-11})
        v.append((-a.fun,a.x))
    return max(v)


def best(z):
    return vmax(lambda t:last(z,t),1e-5,PI-1e-5,32)


def buy(theta,cost):
    b,u,v=post(0.,*arc(theta))
    h1,t1=best(u)
    h2,t2=best(v)
    immediate=b*u*u+(1-b)*v*v
    extra=b*max(0.,h1-cost)+(1-b)*max(0.,h2-cost)
    return dict(first=theta,one=immediate,p_yes=b,z_yes=u,z_no=v,
                max_yes=h1,max_no=h2,next_yes=t1,next_no=t2,
                renew=b*(h1>cost+1e-11)+(1-b)*(h2>cost+1e-11),
                total=immediate+extra-cost)


def check():
    # Any two nested bit events admit use of the same pair of conditional
    # estimates for posterior means. Squared error changes by <=4 on moved mass.
    n=2**18
    d=K/np.sqrt(1-K*K)
    best_grid=last(S,np.arange(1,n)*(PI/n)).max()
    err=2*(1+S*d)*(1+K*K)/n
    assert best_grid < .080810 and best_grid+err < .08083
    for fee in (.08,.082):
        b,u,v=post(0.,*arc(1.46))
        fixed=last(0.,1.46)-fee+(1-b)*(last(v,1.46)-fee)
        assert fixed>S*S-fee+max(.08083-fee,0.)+.00006


def fees():
    h,t=best(S)
    for cost in sorted({.05,.07,.079,.08,.0804,h,.081,.082,.083,.09,.10}):
        base = buy(PI/2,cost)
        y,theta=vmax(lambda a:buy(a,cost)["total"],1e-4,PI/2,128)
        item=buy(theta,cost)
        # Independently constructed fixed two-step strategy, renew on no only.
        b,u,v=post(0.,*arc(1.46))
        fixed=last(0.,1.46)-cost+(1-b)*(last(v,1.46)-cost)
        assert item["total"]>=max(base["total"],fixed)-1.e-10
        if cost==h:
            assert fixed>base["total"]+4.e-4>0
        yield dict(cost=cost, fixed_question=base['total'],
                   repeat_sign=S*S-cost+max(last(S,PI/2)-cost,0.),
                   plan=fixed, **item, buy_net=max(0.,y),
                   one_full_parity=1-np.sqrt(1-K*K)-max(0.,y))


if __name__=="__main__":
    check()
    out=Path(sys.argv[1])
    for name,rows in [("polygon",polygons),("orientation",record),("repeat_bit",fees)]:
        save(out/(name+".csv"),rows())
