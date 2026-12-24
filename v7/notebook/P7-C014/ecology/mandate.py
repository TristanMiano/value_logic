"""A voluntary change of judgment. P7-C014, Codex (GPT-6).
Run python -B mandate.py DEST [3] in this directory.
"""
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path
import sys

import numpy as np
from scipy.special import expit

import field as f


M = f.M
m = M[f.IDX,f.NEXT]
z = np.mean(m)
g = z*z/2
CONS = .25
FEE = .15
PILOT = 32768
NTRAIN = 512
NVALID = 256
NTEST = 128
REPS = 256
TYPES = (-1,1)
HABITATS = (0,1,-.5)
LENGTHS = (32,2048)
SOURCES = ('own','renamed','reversed')
NAMES = ('prior','wins','six','differences','mean','buyer','bayes','one','oracle')
FIELDS = ('net','center','archive','estimate')


def legacy(role):
    u = np.array([.08,-.08,0.])*role
    b = m + f.D.T @ u
    return b,u


def gross(x,y,s,u):
    return .5+f.net(x,y,s)+np.dot(f.composition(x),u)


@lru_cache(maxsize=None)
def archive_probs(role,s):
    b,_ = legacy(role)
    actions = np.stack([.5+b,.5-b],axis=1)
    own = M @ f.composition(b)
    independent = np.stack([own,own[f.NEXT]],axis=1)
    same = m[:,None]*np.stack([.5-b,-.5-b],axis=1)
    p = .5+(1-s)*independent+s*same
    event = np.stack([1-p,p],axis=-1)*actions[:,:,None]/3
    assert np.min(event)>0 and abs(np.sum(event[:,:,1])-.5)<1.e-13
    return event.reshape(-1)


def archive(rng,n,num,role,s):
    return rng.multinomial(n,archive_probs(role,s),size=num).reshape(num,3,2,2)


def design(counts):
    wins = counts[...,1]
    total = counts.sum(axis=-1)
    rates = (wins+.5)/(total+1)
    diff = rates[:,:,0]-rates[:,:,1]
    return [np.zeros((len(wins),0)), (wins.sum(axis=(1,2))/total.sum(axis=(1,2)))[:,None],
            rates.reshape(len(wins),6), diff, diff.mean(axis=1,keepdims=True)]


def pilots(rng,role,h,s):
    old,u = legacy(role)
    cent = old-old.mean()
    rival = cent if h else old
    before = np.array([.45+.5*gross(old,old,v,u) for v in (0,1)])
    after = np.array([.45+.5*gross(cent,rival,v,u) for v in (0,1)])
    dif = rng.binomial(PILOT,after[s])-rng.binomial(PILOT,before[s])
    return 2*dif/(PILOT*g)


def fit(rng,role,h,n):
    s = rng.integers(0,2,size=NTRAIN+NVALID)
    targets = pilots(rng,role,h,s)
    counts = np.empty((len(s),3,2,2),dtype=int)
    for j in (0,1):
        counts[s==j] = archive(rng,n,(s==j).sum(),role,j)
    coefficients, scores = [],[]
    for k,X in enumerate(design(counts)):
        x,y = X[:NTRAIN],targets[:NTRAIN]
        mu = x.mean(axis=0)
        U = x-mu
        slope = np.linalg.solve(U.T@U+1.e-6*np.eye(U.shape[1]),U.T@(y-y.mean()))
        intercept = y.mean()-mu@slope
        forecast = X[NTRAIN:]@slope+intercept
        scores.append(np.mean((forecast>CONS)*(targets[NTRAIN:]-CONS))-FEE*(k>1))
        coefficients.append((slope,intercept))
    return coefficients,int(np.argmax(scores))


def act(models,X):
    coef,k = models
    forecast = np.stack([x@v+i for x,(v,i) in zip(X,coef)],axis=0)
    return forecast,k


def bayes(role,counts,h):
    lr = np.log(archive_probs(role,1)/archive_probs(role,0))
    odds = counts.reshape(len(counts),-1) @ lr
    return 1-2*(1-h)*expit(odds)


def classify(rng,n,role,s):
    a = archive(rng,n,NTEST,role,s)
    opposite = archive(rng,n,NTEST,-role,s)
    shifted = np.roll(opposite,1,axis=1)
    flipped = shifted[:,::-1,::-1,:]
    return [a,shifted,flipped],opposite


def evaluate(models,X,ref,role,h,s):
    """Compared models share evaluation records. The informed reader knows translation."""
    estim,k = act(models,X)
    # Exact probability of directly observing two different offers.
    # Under the training prior the voter only centers after a mismatch, unless h=1.
    one = 1 if h else (1-s)*2/3
    expected = 1-2*s*(1-h)
    full = np.vstack([estim,estim[k],bayes(role,ref,h),np.full(NTEST,expected)])
    paid = np.array([0,0,1,1,1,k>1,1,0],dtype=float)
    votes = (full>CONS).astype(float)
    rate = votes.mean(axis=1)
    net = rate*(expected-CONS)-paid*FEE
    result = np.column_stack([net,rate,paid,full.mean(axis=1)])
    # Last two rivals are free. One direct observation and an oracle.
    direct = [one*(expected-CONS),one,0,1 if h else (one+(1-one)*(-.5))]
    return np.vstack([result[:-1],direct,result[-1]]),votes[5]


def block(i):
    history = np.zeros((2,2,2,3,3,len(NAMES),len(FIELDS)))
    purchases = np.zeros((2,2,2,5))
    votes = np.empty((2,2,2,3,3,NTEST))
    for ir,role in enumerate(TYPES):
        rng = np.random.default_rng(np.random.SeedSequence([140275,i,ir]))
        for il,n in enumerate(LENGTHS):
            models = [fit(rng,role,h,n) for h in (0,1)]
            for h in (0,1):
                purchases[ir,il,h,models[h][1]] = 1
            for j,s in enumerate(HABITATS):
                cases,opp = classify(rng,n,role,s)
                for a,c in enumerate(cases):
                    X = design(c)
                    for h in (0,1):
                        recipient = role if a==0 else -role
                        ref = cases[0] if a==0 else opp
                        row,decision = evaluate(models[h],X,ref,recipient,h,s)
                        history[ir,il,h,j,a] = row
                        votes[ir,il,h,j,a] = decision
    joint = np.stack([(1-votes[:,1,0,1,0])*votes[:,1,1,1,0],
                      votes[:,1,0,0,0]*votes[:,1,1,0,0]])
    return history.mean(axis=0),purchases.mean(axis=0),joint.mean(axis=(1,2))


def main(dest,jobs):
    dest.mkdir(parents=True,exist_ok=True)
    if jobs>1:
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            out = list(pool.map(block,range(REPS),chunksize=4))
    else:
        out = [block(i) for i in range(REPS)]
    Y,purchases,joint = (np.stack(x) for x in zip(*out))
    rows = []
    means = Y.mean(axis=0)
    for n,h,j,a,k in np.ndindex(means.shape[:-1]):
        rows.append([LENGTHS[n],h,HABITATS[j],SOURCES[a],NAMES[k],*means[n,h,j,a,k]])
    f.write(dest/'votes.csv',['records','authority','s','source','reader',*FIELDS],rows)
    purchases = purchases.mean(axis=0)
    f.write(dest/'purchases.csv',['records','authority',*NAMES[:5]],
            ([LENGTHS[n],h,*purchases[n,h]] for n,h in np.ndindex(2,2)))
    f.write(dest/'paired.csv',['block','private_no_public_yes_shared','both_yes_independent'],
            ([i,*row] for i,row in enumerate(joint)))
    def metric(n=1,h=0,j=None,provider=0,reader='buyer',key='net'):
        x = Y[:,n,h,:,provider,NAMES.index(reader),FIELDS.index(key)]
        return x[:,:2].mean(axis=1) if j is None else x[:,j]
    def bp(n):
        return metric(n=n,reader='bayes')+FEE-metric(n=n,reader='one')
    bought = metric(key='archive')
    mean = metric(reader='mean')
    away = metric(reader='mean',provider=1)
    series = [bought,metric(h=1,key='archive'),metric(j=1,key='center'),
              metric(h=1,j=1,key='center'),metric(j=0,key='center'),metric(),
              bought-metric(n=0,key='archive'),metric()-metric(reader='wins'),bp(0),bp(1),
              mean-away,mean-metric(reader='mean',provider=2),
              away-metric(reader='six',provider=1),metric(reader='mean',j=2,key='estimate')]
    names = ('ask common alone bind center net extra wins short long '
             'rename reverse summary different').split()
    margins = [('>',.93),('<',.12),('<',.08),('>',.91),('>',.90),('>',.17),
               ('>',.50),('>',.15),('<',-.08),('>',.06),('<',.05),('>',.30),
               ('>',.06),('>',1.70)]
    f.contrasts(dest,names,series,margins)
    print('Private no and public yes when sharing, both yes if independent',joint.mean(axis=0))


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 3)
