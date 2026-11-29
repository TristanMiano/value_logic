"""Can a circle of fallible readers choose one reader to hire on later cases?"""
from itertools import combinations

import numpy as np
from scipy.optimize import least_squares
from scipy.special import expit

from bird_challenges import sample


def agreements(votes):
    signs=2.*votes-1.
    return signs.T@signs/len(votes)


def one_factor(m):
    n=len(m)
    upper=np.triu_indices(n,1)
    eig,vec=np.linalg.eigh(m-np.diag(np.diag(m)))
    starting=vec[:,-1]*np.sqrt(eig[-1])
    if starting.mean()<0:
        starting=-starting
    target=m[upper]
    def error(x):
        return x[upper[0]]*x[upper[1]]-target
    fit=least_squares(error,np.clip(starting,-.98,.98),bounds=(-.999,.999))
    assert fit.success
    return fit.x if fit.x.mean()>=0 else -fit.x


def latent_fit(votes,skill):
    """Binary Dawid–Skene with symmetric Beta(2,2) priors on each probability."""
    rng=np.random.default_rng(6623)
    x=votes.astype(float)
    z=(2*x-1)@skill
    first=[expit(4.*(x.mean(axis=1)-.5)),expit(z)]
    first.extend(expit(z+rng.normal(0.,4.,size=len(x))) for _ in range(8))
    best=None
    for weights in first:
        value=-np.inf
        for _ in range(1500):
            mass=weights.sum()
            prior=(1.+mass)/(2.+len(x))
            yes=(1.+weights@x)/(2.+mass)
            no=(1.+(1.-weights)@x)/(2.+len(x)-mass)
            pos=np.log(prior)+x@np.log(yes)+(1.-x)@np.log1p(-yes)
            neg=np.log1p(-prior)+x@np.log(no)+(1.-x)@np.log1p(-no)
            norm=np.logaddexp(pos,neg)
            arr=np.r_[prior,yes,no]
            objective=norm.sum()+np.sum(np.log(arr)+np.log1p(-arr))
            assert objective>value-1e-8
            weights=np.exp(pos-norm)
            if objective-value<1e-9:
                break
            value=objective
        if (yes-no).mean()<0:
            weights,prior,yes,no=1.-weights,1.-prior,no,yes
        item=(objective,weights,prior,yes,no)
        if best is None or best[0]<objective:
            best=item
    return best[1:]


def verified(v,y):
    return .5*((1.+v[y].sum(axis=0))/(2.+y.sum())+(1.+(~v[~y]).sum(axis=0))/(2.+(~y).sum()))


def performance(pred,y):
    return np.array([(pred==y).mean(),.5*(pred[y].mean()+(~pred[~y]).mean())])


def select_tetrad(m,n):
    four=np.array(list(combinations(range(len(m)),4)))
    a,b,c,d=four.T
    probs=np.stack((m[a,b]*m[c,d],m[a,c]*m[b,d],m[a,d]*m[b,c]),axis=1)
    spreads=probs.max(axis=1)-probs.min(axis=1)
    i=spreads.argmax()
    return four[i],int(probs[i].argmax()),int(probs[i].argmin()),spreads[i]*n/(n-1)


def difference(x,four,high,low):
    a,b,c,d=four
    m=agreements(x)
    ps=np.array([m[a,b]*m[c,d],m[a,c]*m[b,d],m[a,d]*m[b,c]])
    return (ps[high]-ps[low])*len(x)/(len(x)-1)


def paid_hire(train,truth,test,actual,order,method):
    n,h=train.shape
    q=np.ones(h)/h
    pair=(1.+agreements(train))/2
    like=.15+.70*train
    left=np.ones(n,dtype=bool)
    result=[]
    for budget in range(n+1):
        scores=pair@q
        hire=np.round(scores,12).argmax()
        if budget in (0,2,4,8,16,32,54):
            result.append(performance(test[:,hire],actual))
        if budget==n:
            break
        if method=="random":
            priority=np.zeros(n)
        elif method=="split":
            bit=like@q
            priority=np.minimum(bit,1.-bit)
        elif method=="hire":
            # Joint probability-weighted accuracy of each possible later single hire.
            yes=(like*q[None,:])@pair.T
            no=((1.-like)*q[None,:])@pair.T
            priority=yes.max(axis=1)+no.max(axis=1)
        else:
            raise ValueError(method)
        priority=np.where(left,np.round(priority,12),-np.inf)
        idx=order[priority[order].argmax()]
        q*=like[idx] if truth[idx] else 1.-like[idx]
        q/=q.sum()
        left[idx]=False
    return np.array(result)


def main():
    x,y=sample()
    y=y.astype(bool)
    ix=np.arange(len(x))%2==0
    all_out={}
    paid={}
    residuals=[]
    rng=np.random.default_rng(43229)
    for tr in (ix,~ix):
        train,truth=x[tr],y[tr]
        test,actual=x[~tr],y[~tr]
        mt,mx=agreements(train),agreements(test)
        skill=one_factor(mt)
        _,prior,yes,no=latent_fit(train,skill)
        # Prediction of an uncentered agreement under the latent-class model.
        expected=(prior*np.outer(2.*yes-1.,2.*yes-1.)
                  +(1.-prior)*np.outer(2.*no-1.,2.*no-1.))
        triangle=np.triu_indices(mt.shape[0],1)
        residuals.append([np.mean(abs((mt-mx)[triangle])),np.mean(abs((np.outer(skill,skill)-mx)[triangle])),
                          np.mean(abs((expected-mx)[triangle]))])
        methods={"agreement":mt.sum(axis=1),"symmetric factor":skill,
                 "latent classes":yes-no,"verified":verified(train,truth)}
        for key,values in methods.items():
            j=values.argmax()
            pred=test[:,j]
            all_out.setdefault(key,[]).append((pred,actual))
            print("fold start, selected rule, name index, accuracy, balanced",int(np.flatnonzero(tr)[0]),
                  key,j,performance(pred,actual))
        all_out.setdefault("panel",[]).append((test.mean(axis=1)>.5,actual))
        quad,high,low,train_gap=select_tetrad(mt,len(train))
        observed=difference(test,quad,high,low)
        bootstrap=[]
        for _ in range(1200):
            chosen=rng.integers(0,len(test),len(test))
            bootstrap.append(difference(test[chosen],quad,high,low))
        print("tetrad, training contrast, held-out contrast, held-out picture bootstrap interval",
              quad,train_gap,observed,np.quantile(bootstrap,[.025,.975]))
        perms=[rng.permutation(len(train)) for _ in range(160)]
        for method in ("random","split","hire"):
            vals=np.array([paid_hire(train,truth,test,actual,pr,method) for pr in perms])
            paid.setdefault(method,[]).append(vals.mean(axis=0))
    for key,pairs in all_out.items():
        p=np.concatenate([v for v,_ in pairs])
        a=np.concatenate([u for _,u in pairs])
        panel=np.concatenate([v for v,_ in all_out["panel"]])
        votes=np.concatenate([x[~ix],x[ix]])
        split=np.minimum(votes.mean(axis=1),1.-votes.mean(axis=1))>=.25
        print("all",key,performance(p,a),"accuracy when at least 1/4 dissent or fewer",len(p[split]),
              (p[split]==a[split]).mean(),(p[~split]==a[~split]).mean(),
              "correct among panel mistakes",sum((p==a)&(panel!=a)))
    print("unseen pair absolute residual, training agreement, symmetric factor, latent class",
          np.mean(residuals,axis=0))
    for method,parts in paid.items():
        print("training gold 0/2/4/8/16/32/54; average fold accuracy and balanced accuracy",method,
              np.round(np.mean(parts,axis=0),4).tolist())


if __name__=="__main__":
    main()
