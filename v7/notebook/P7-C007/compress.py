"""Payoff of finite and continuous archives. No access to development task name."""
import argparse
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import isotonic_regression,linear_sum_assignment
from support import table,grade,save_means,stamp
from ratings import KEYS


def envelope(y):
    """Greedy optimum with matching primal and subset bound (Proposition 72)."""
    left = np.arange(len(y))
    order = []
    width = 0.
    witness = left
    while len(left):
        z = y[left]
        gaps = (z-z.min(axis=0)).max(axis=1)
        choice = np.argmin(gaps)
        if gaps[choice]>width:
            witness = left.copy()
            width = gaps[choice]
        order.append(left[choice])
        left = np.delete(left,choice)
    r = y[order]
    error = width/2
    fit = np.maximum.accumulate((r-error).clip(0,1),axis=0)
    assert np.max(np.abs(r-fit))<=error+1.e-10
    if width>0:
        w = y[witness]
        assert (w-w.min(axis=0)).max(axis=1).min()>=width-1.e-10
    return error,len(witness)


def price_bound(y):
    n,d = y.shape
    lag = np.zeros((n,n))
    for k in range(d):
        a = y[:,k]
        lag += np.maximum(0,a[:,None]-a[None,:])**2
    b = np.minimum(lag,lag.T)
    i,j = linear_sum_assignment(b,maximize=True)
    assert np.array_equal(np.sort(j),np.arange(n))
    return b[i,j].sum()/(8*n*d)


def group_mean(y,index,k):
    sums = np.zeros((k,y.shape[1]))
    np.add.at(sums,index,y)
    count = np.bincount(index,minlength=k)
    return sums/count[:,None].clip(1),count


def centroids(x,k,key=170,starts=12):
    best = np.inf
    rng = np.random.default_rng(key)
    for _ in range(starts):
        chosen = [x[rng.integers(len(x))]]
        dist = ((x-chosen[0])**2).sum(axis=1)
        for j in range(k-1):
            added = x[rng.choice(len(x),p=dist/dist.sum())]
            chosen.append(added)
            dist = np.minimum(dist,((x-added)**2).sum(axis=1))
        z = np.array(chosen)
        for i in range(125):
            d = ((x[:,None]-z[None])**2).sum(axis=2)
            pick = d.argmin(axis=1)
            update,n = group_mean(x,pick,k)
            if np.allclose(update,z):
                break
            z = np.where((n>0)[:,None],update,z)
        score = d.min(axis=1).sum()
        if score<best:
            best = score
            answer = z.copy()
    return answer


def labels(x,z):
    return ((x[:,None]-z[None])**2).sum(axis=2).argmin(axis=1)


def positive_grade(x,y,limit=16,key=891):
    """Select a grade by training error over monotone response tables."""
    rng = np.random.default_rng(key)
    d = x.shape[1]
    weights = np.vstack([np.eye(d),np.ones(d)/d,rng.dirichlet(np.ones(d)*.45,size=300)])
    winner = np.inf
    for weight in weights:
        r = x@weight
        for mode in range(2):
            boundary = (np.quantile(r,np.arange(1,limit)/limit) if mode else
                        np.arange(1,limit)/limit)
            bucket = np.searchsorted(boundary,r,side='right')
            avg,number = group_mean(y,bucket,limit)
            occupied = np.where(number>0)[0]
            a = np.empty_like(avg)
            for k in range(d):
                order = isotonic_regression(avg[occupied,k],weights=number[occupied]).x
                a[:,k] = np.interp(np.arange(limit),occupied,order)
            loss = ((a[bucket]-y)**2).mean()
            if loss<winner:
                winner = loss
                select = weight,boundary,a
    return select


def train(x,y):
    w,c,means = positive_grade(x,y)
    z = centroids(x,16)
    clusters,_ = group_mean(y,labels(x,z),16)
    l = np.linalg.lstsq(np.c_[x,np.ones(len(x))],y,rcond=1e-8)[0]
    fitted = (x@l[:-1]+l[-1]).clip(0,1)
    code = centroids(fitted,16)
    output,_ = group_mean(y,labels(fitted,code),16)
    five = centroids(fitted,32)
    aug,_ = group_mean(y,labels(fitted,five),32)
    _,_,p = np.linalg.svd(x-x.mean(axis=0),full_matrices=False)
    a = np.linalg.lstsq(np.c_[x@p[0],np.ones(len(x))],y,rcond=1e-8)[0]
    h,i,j = positive_grade(x[:,:4],y[:,:4],4)
    u,v,b = positive_grade(x[:,4:5],y[:,4:5],4)
    def apply(test):
        linear = (test@l[:-1]+l[-1]).clip(0,1)
        left = j[np.searchsorted(i,test[:,:4]@h,side='right')]
        right = b[np.searchsorted(v,test[:,4:5]@u,side='right')]
        return dict(
            constant=np.broadcast_to(y.mean(axis=0),test.shape),
            grade=means[np.searchsorted(c,test@w,side='right')],
            dual=np.c_[left,right], pattern=clusters[labels(test,z)],
            focused=output[labels(linear,code)], extended=aug[labels(linear,five)],
            pca=(np.c_[test@p[0],np.ones(len(test))]@a).clip(0,1),
            linear=linear,raw=test)
    return apply


def data(root,name):
    z = np.load(root/'scratch/ratings.npz')
    mask = z['economy']==name
    return {k:z[k][mask] for k in z.files}


def broad(d):
    g = d['y'].copy()
    g[:,2] = d['later']
    return g


def summary(y):
    eig = np.linalg.eigvalsh(np.cov(y.T))[::-1]
    m,s = envelope(y)
    return dict(grade_error=m,subset=s,lower=price_bound(y),
                first=eig[0]/eig.sum(),first_two=eig[:2].sum()/eig.sum())


def compare(first,second,save):
    detail = []
    evaluations = []
    restrictions = []
    polarities = []
    correlations = []
    for name in ['objective','home','new']:
        dev = data(first,name)
        test = data(second,name)
        x,y = test['x'],test['y']
        models = train(dev['x'],dev['y'])
        scores = models(x)
        origins = test['seed']
        grp = test['task']
        ts = np.unique(grp)
        ids = np.unique(origins)
        assert len(ts)*len(ids)==len(x)
        for label,results in [('paid',y),('raw',broad(test))]:
            board = np.cov(results.T)
            sd = np.sqrt(np.diag(board))
            cov = board/np.maximum(1e-12,np.outer(sd,sd))
            for group in ['all']+list(ts):
                sel = np.full(len(y),True) if group=='all' else grp==group
                restrictions.append(dict(regime=name,group=group,measure=label,
                                         **summary(results[sel])))
            for i,k in enumerate(KEYS):
                correlations.append(dict(regime=name,measure=label,rate=k,
                                         **dict(zip(KEYS,cov[i]))))
        if name=='home':
            for signs in product((0,1),repeat=4):
                flags = np.array([0,*signs])
                probe = np.where(flags>0,1-y,y)
                e,_ = envelope(probe)
                bound = price_bound(probe)
                polarities.append(dict(flipped='f'+''.join(map(str,flags)),
                                       error=e,lower=bound))
        for method,yhat in scores.items():
            loss = .5*(y-yhat)**2
            for i in range(len(y)):
                detail.append(dict(regime=name,task=grp[i],seed=origins[i],
                                   method=method,risk=loss[i].mean(),**dict(zip(KEYS,loss[i]))))
            grouped = np.array([loss[origins==i].mean() for i in ids])
            evaluations.append((name,method,grouped))
        print(name, 'fitted',len(y),flush=True)
    table(save,'polarity',polarities)
    table(save,'limits',restrictions)
    table(save,'loadings',correlations)
    save_means(save,'by_task',detail,('regime','task','method'))
    for r in detail:
        r.pop('task')
    save_means(save,'archives',detail,('regime','method'))
    return {(a,b):vals for a,b,vals in evaluations},ids


def evaluate(cost,ids,out):
    def c(name,k):
        return cost[(name,k)]
    h,q,e = 'home','new','objective'
    tests = [
        ('control_grade',c(e,'grade'),'<',.0005),
        ('grade_earns',c(h,'constant')-c(h,'grade'),'>',.03),
        ('profile_over_grade',c(h,'grade')-c(h,'focused'),'>',.0025),
        ('two_over_one',c(h,'grade')-c(h,'dual'),'>',.001),
        ('five_over_four',c(h,'focused')-c(h,'extended'),'>',.0003),
        ('bigger_gap',c(q,'grade')-c(q,'focused')-c(h,'grade')+c(h,'focused'),'>',.005),
        ('learned_vs_repeat',c(h,'raw')-c(h,'linear'),'>',.0002),
        ('centers',c(h,'grade')-c(h,'pattern'),'>',.002),
        ('linear_over_scalar',c(h,'pca')-c(h,'linear'),'>',.004)
    ]
    grade(out,'archive_tests',tests,ids)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('train',type=Path)
    p.add_argument('future',type=Path)
    p.add_argument('--development',action='store_true')
    a = p.parse_args()
    costs,ids = compare(a.train,a.future,a.future)
    if not a.development:
        evaluate(costs,ids,a.future)
