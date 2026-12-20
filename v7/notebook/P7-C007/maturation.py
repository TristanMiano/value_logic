"""Life and selective transmission of learned judgments on previously unseen boards."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import time
import argparse
import numpy as np
from heritage import K,GENES,WORLD,school,bank,gather,rms,summaries,evolve,fitness
from support import save_means,stamp,child
from reach import oracle

TIMES = (0,12,48,160,480)
# family, fee, no-advice probability, sample per revision
TASKS = dict(
    free=('turn',0.,.1,32), modest=('turn',.003,.1,32), license=('turn',.012,.1,32),
    steep=('turn',.06,.1,32), high=('turn',.12,.1,32), no_start=('turn',.012,0.,32),
    rarely=('turn',.012,.90,32), handful=('turn',.012,.1,4), plenty=('turn',.012,.1,256),
    fixed=('fixed',.012,.1,32), inverse=('zero',.012,.1,32), uniform=('dull',.012,.1,32),
    range=('broad',.012,.1,32), varied=('rotate',.012,.1,32), switch=('swing',.012,.1,32))


def fraction(g,y,axis=0):
    return (np.sign(g)*y).sum(axis)/np.abs(y).sum(axis).clip(1.e-10)


def cosine(a,b):
    return (a*b).sum()/max(1.e-10,np.sqrt((a*a).sum()*(b*b).sum()))


def split(g,array):
    w = g[:2*K].reshape(K,2)
    w = w/rms(array@w)
    return w,g[2*K:2*K+2],g[2*K+2:2*K+6].reshape(2,2)


def revision(z,y,l,m):
    # z: blocks x examples x two; y: blocks x examples x goals
    mark = y-(z@l)[...,None]
    grad = z.swapaxes(1,2)@mark/z.shape[1]
    return l[:,None]+m@grad


def pairs(world):
    return np.array(WORLD[world])


def square(z,q,y):
    # gain over zero for the equal-weight quadratic forecast task
    cov = z.T@z/len(z)
    moment = z.T@y/len(z)
    return (q*(2*moment-cov@q)).sum(-2).mean()


def expected(g,data,ids,draw,fee,short,full=False):
    f,y,_ = data
    w,l,m = split(g,f)
    z = f@w
    y = y[:,ids]
    learned = revision(z[draw],y[draw],l,m)
    score = square(z,learned,y)
    tax = fee*(m!=0).any(1).sum()
    prize = (1-short)*score+short*square(z,l[:,None],y)-tax
    if full:
        return score,prize,tax
    return prize


def basis(f,w,l,m):
    # Size of the second change direction in function space.
    z = f@w
    u = z.T@z/len(z)
    val,vectors = np.linalg.eigh(u)
    root = (vectors*np.sqrt(val.clip(0)))@vectors.T
    d,h,r = np.linalg.svd(root@m@root)
    need = np.linalg.norm(root@l)
    protected = 1.-(((d[:,0]@root@l)/max(need,1.e-12))**2) if h[0]>0 else float(need>0)
    return (h[0],h[1]/max(1.e-12,h[0]),protected)


def inspect(g,train,read,test,ids,draw,fee,short):
    w,l,m = split(g,train[0])
    z = read[0]@w
    y = read[1][:,ids]
    target = test[1][:,ids]
    xt = test[0]@w
    q = revision(z[draw],y[draw],l,m)
    score = square(xt,q,target)
    empty = square(xt,l[:,None],target)
    no_feedback = xt@l
    n = len(q)
    pg = np.sign(xt@q)
    def gain(sign,t):
        return ((sign*t).sum(-2)/np.abs(t).sum(-2).clip(1.e-10)).mean()
    base = gain(np.sign(no_feedback[:,None]),target)
    after = gain(pg,target)
    live = (m!=0).any(1)
    active = live.sum()
    levels = np.linalg.matrix_rank(m)
    price = fee*active
    # Intervene on output contributions after learning. Always leave the
    # original data, priors and updating process unchanged up to that point.
    dead = ~live
    rigid = (xt@(l*dead))[:,None]
    deleted = gain(np.sign(xt@(q*live[:,None])),target)
    reserve = gain(np.sign(rigid),target)
    no_prior = gain(np.sign(xt@(q-l[:,None])),target)
    a,b,d = basis(train[0],w,l,m)
    earlier = (1-short)*score+short*empty-price
    return dict(held=after,before=base,free_gain=after-base,after=score,initial=empty,
                earned=earlier,paid=price,count=active,one=active==1,two=active==2,
                inactive=active==0,rank=levels,rank1=levels==1,thin=b,lead=a,protected=d,
                fixed_bid=reserve,fee_gain=after-deleted,prev_gain=after-no_prior,
                split=(active==1 and (after-base)>.07 and (after-deleted)>.07),
                empty=(levels==0),actual=after-deleted,
                part=(active==1 and np.linalg.norm(l*dead)>.02))


def rotate(g,train,read,test):
    w,l,m = split(g,train[0])
    z = read[0]@w
    xt = test[0]@w
    # Use fresh calibration examples to teach the actual new payoffs.
    y = read[1][:,:2]
    target = test[1][:,:2]
    x,t = [a@np.array([[.5,.5],[.5,-.5]]) for a in (y,target)]
    full = np.column_stack([y,x,-x])
    w2 = revision(z[None],full[None],l,m)[0]
    votes = xt@w2
    a,b = votes[:,:2].mean(1),.5*(votes[:,0]-votes[:,1])
    h = xt@l
    q = fraction(votes,np.column_stack([target,t,-t]))
    dead = ~(m!=0).any(1)
    fixed = xt@(l*dead)
    # Given access to exactly the same predictions, refit both bids.
    g2 = np.linalg.lstsq(z,full,rcond=1.e-9)[0]
    again = xt@g2
    unrestricted = fraction(again,np.column_stack([target,t,-t]))
    clear = (q[4]<-.30) and (unrestricted[4]>.30)
    return dict(adapt=q[:2].mean(),plus=q[0],minus=q[1],common=q[2],favor=q[3],
                opposed=q[4],reverse=q[5],relearn=unrestricted[4],cost=unrestricted[4]-q[4],
                clash=clear,means=fraction(a,t[:,0]),tilt=fraction(b,t[:,1]),
                start=fraction(h,t[:,0]),persist=fraction(fixed,t[:,0]),
                same=cosine(a,h),under=cosine(xt[:,0],xt[:,1]),
                corr0=cosine(h,t[:,0]),corr1=cosine(b,t[:,1]),
                stable_policy=(np.sign(votes[:,4])==np.sign(h)).mean())


def lotteries(length,extent,key,blocks=24):
    return np.random.default_rng(key).integers(0,length,size=(blocks,extent))


def simulate(case):
    root,n,i,key,names,depth,trial = case
    cfg = bank(root,n,i)
    basis = school(cfg,gather(root,n,i,'practice'))
    state = school(cfg,gather(root,n,i,'study'))
    if trial:
        read = tuple(z[:2048] for z in state)
        test = tuple(z[2048:] for z in state)
    else:
        read = state
        test = school(cfg,gather(root,n,i,'hold'))
    rows = []
    genomes = {}
    for name in names:
        typ,fee,short,extent = TASKS[name]
        ids = pairs(typ)
        seed = child(key,n,i,1)
        cal = child(key,n,i,2)
        prior = child(key,n,i,3)
        cov,mark = summaries(*basis[:2],24,extent,cal)
        fit = lotteries(len(basis[0]),extent,cal)
        draw = lotteries(len(read[0]),extent,prior)
        data = evolve(seed,cov,mark,ids,fee,short,40,np.array(TIMES),.15,False)
        for j,gen in enumerate(TIMES):
            if gen!=TIMES[-1] and name not in depth:
                continue
            g = data[j,:-1]
            val = expected(g,basis,ids,fit,fee,short)
            np.testing.assert_allclose(val,data[j,-1],atol=1.e-9,rtol=1.e-9)
            rec = inspect(g,basis,read,test,ids,draw,fee,short)
            rec.update(rotate(g,basis,read,test))
            rec.update(pressure(g,basis,read,test))
            rec.update(rival(basis,read,test,draw))
            rows.append(dict(size=n,seed=i,task=name,at=gen,selection=val,**rec))
        genomes[name]=data[-1]
    return rows,genomes

def pressure(g,train,read,test):
    """Treat the same data repeatedly as counterevidence. Study the
    within-span optimum separately from a stable fixed point.
    """
    w,l,m = split(g,train[0])
    z,xt = read[0]@w,test[0]@w
    y,t = [-h[1][:,:2].mean(1) for h in (read,test)]
    cov = z.T@z/len(z)
    mark = z.T@y/len(y)
    a = np.eye(2)-m@cov
    b = m@mark
    span = np.linalg.matrix_rank(m)
    u = np.linalg.svd(m)[0][:,:span]
    reachable = l+u@np.linalg.lstsq(z@u,y-z@l,rcond=1.e-8)[0]
    unrestricted = np.linalg.lstsq(z,y,rcond=1.e-8)[0]
    gain = fraction(xt@reachable,t)
    score = np.mean((xt@reachable-t)**2)
    best = np.mean((xt@unrestricted-t)**2)
    # Clamp runaway steps only by flagging divergence, never substituting
    # a new trajectory or treating the last iterate as a fixed point.
    first = m@(mark-cov@l)
    block = u.T@a@u
    contract = max(abs(np.linalg.eigvals(block)),default=0.)
    div = np.linalg.det(m)
    rigid = bool((m==0).all(1).any())
    out = dict(limit=contract,attract=contract<1,reachable=gain,excess=score-best,
               away=gain<-.3,tiny=abs(div)<1.e-5,locked=rigid and gain<-.3,
               contrast=cosine(first,l))
    maximum,upper = oracle(xt,l,m,t)
    open_max,open_upper = oracle(xt,l,np.eye(2),t)
    out.update(maximum=maximum,upper=upper,open_best=open_max,
               possible=open_upper,forced=upper<.25 and open_max>.45,
               wasted=open_max-upper)
    identity = np.eye(2)
    fac = a.copy()
    step = b.copy()
    for j in range(9):
        k = 2**j
        t0 = fac@l+step
        if j in (0,4,8):
            safe = np.linalg.norm(t0)<20
            out['turn'+str(k)]=fraction(xt@t0,t) if safe else 0.
            out['blow'+str(k)]=not safe
        if j==8:
            break
        if np.linalg.norm(fac)>1.e48:
            # Divergent matrix power. Mark later horizons unavailable.
            for far in (16,256):
                if far>k:
                    out['turn'+str(far)]=0.
                    out['blow'+str(far)]=True
            break
        step = (identity+fac)@step
        fac = fac@fac
    return out


def rival(train,read,test,draw):
    # Designed teaching pair, fixed control bid and a choice of orientation.
    # Learn proportional scores for both expert goals using unscaled labels.
    labs = train[1][:,:2]
    k = np.array([[.5,.5],[.5,-.5]])
    z = train[0][:,:2]@k
    a = ((z*(labs@k)).sum(0)/(z*z).sum(0))
    w,v = [(s[0][:,:2]@k)*a for s in (read,test)]
    label = read[1][:,:2]
    truth = test[1][:,:2]
    # Choose the sign by which model fits better.
    tag = np.sign(np.sum(w[draw,1,None]*(label[draw]-w[draw,0,None]),axis=1))
    fore = v[:,0,None]+tag[:,None,:]*v[:,1,None]
    # Two feature regression, ridge scaled in covariance units.
    sample = w[draw]
    gram = sample.transpose(0,2,1)@sample
    ridge = .15*np.trace(gram,axis1=1,axis2=2)/2
    beta = np.linalg.solve(gram+ridge[:,None,None]*np.eye(2),
                           sample.transpose(0,2,1)@label[draw])
    def rate(p):
        return fraction(p,truth,axis=-2).mean()
    return dict(expert=rate(fore),simple=rate(v@beta),
                truth=rate(v@np.array([[1.,1.],[1.,-1.]])),
                comparison=rate(v[:,:1]))
