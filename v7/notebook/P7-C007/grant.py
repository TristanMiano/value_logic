"""Who will choose? Compare changes in the controller and changes in the purpose."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import argparse
import time
import numpy as np
from support import child,save_means,stamp
from heritage import K,gather,summaries,evolve,rms
from maturation import revision,split,lotteries,fraction,basis,cosine
from reach import oracle

# normalized targets are U+, U-, -U-, -U+, i.e. (a,s) = ++,+-,-+,--.
ROLES = {'sign':(0,1),'owner':(0,2),'both':(0,1,2,3),
         'trade':(2,3),'negative':(1,3),'steady':(0,),'other':(3,)}
# labels for alternative curricula, withholding at birth frequency, editing price,
# separate history index, disclosure world. All start with random genomes.
CASES = {
    'pupil':('old',.1,.02,0,'sign'),
    'rotate':('new',.1,.02,1,'sign'),
    'orphan':('now',.1,.02,1,'sign'),
    'jumbled':('fake',.1,.02,1,'sign'),
    'orphan_rival':('now',.1,.02,2,'sign'),
    'leader':('old',.1,.02,0,'owner'),
    'local':('now',.1,.02,1,'owner'),
    'both':('old',.1,.02,0,'both'),
    'switched':('old',.1,.02,0,'trade'),
    'adverse':('old',.1,.02,0,'negative'),
    'move':('now',.1,.02,1,'trade'),
    'undo':('now',.1,.02,1,'negative'),
    'static':('old',.1,.02,0,'steady'),
    'rich':('old',.1,0.,0,'both'),
    'only':('old',.1,0.,0,'owner'),
    'single':('old',.1,0.,0,'sign')}


def transform(x,z,which,seed):
    if which in ('now','fake'):
        # Last 12 raw features are two counts from positive runs and ten
        # tactical facts all computable on this afterstate alone.
        z = x[:,-12:]
    if which!='old':
        q,_ = np.linalg.qr(np.random.default_rng(seed).normal(size=(K,K)))
        return z@q
    return z


def lesson(data,kind,side,seed):
    # 0 and 1 use opposite halves of the enrollment bank. 2 differs in
    # rotation, genomes and training orders but reuses the second half.
    x,z,y = data
    region = slice(8192,None) if side else slice(8192)
    x,z,y = x[region],z[region],y[region]
    sd = rms(x)
    x,z = x/sd,z/rms(z)
    z = transform(x,z,kind,seed)
    pen = .15*np.trace(x.T@x)/x.shape[1]
    fit = np.linalg.solve(x.T@x+pen*np.eye(x.shape[1]),x.T@z)
    return sd,fit,rms(y[:,:2])


def stage(data,lesson):
    x,z,y = data
    p,h,sd = lesson
    y = y[:,:2]/sd
    r = np.column_stack([y,-y[:,::-1]])
    return (x/p)@h,r,y*sd


def training(bank,calib,n,i,key,side,kind):
    seed = child(key,n,i,side,0)
    params = lesson(bank,kind,side,seed)
    block = slice(2048,None) if side else slice(2048)
    f,y,_ = stage(tuple(t[block] for t in calib),params)
    if kind=='fake':
        y = y[np.random.default_rng(child(seed,1)).permutation(len(y))]
    cov,marks = summaries(f,y,24,32,child(key,n,i,side,1))
    return params,f,cov,marks


def adults(params,weights,train,state,school):
    w,l,m = split(weights,train)
    h,y,_ = stage(state,params)
    x,t,raw = stage(school,params)
    return h@w,y,x@w,t,raw,l,m


def oneshot(h,y,x,t,raw,l,m,books):
    learned = revision(h[books],y[books],l,m)
    actions = np.sign(x@learned)
    return fraction(actions,t,axis=-2).mean(0)


def match(a,b):
    return .5+.5*np.mean(np.sign(a)*np.sign(b))


def identity(world,p,q):
    if world in ('owner','negative'):
        return q if world=='owner' else -q
    return -p if world=='trade' else p


def classify(sample,world,train,w,books,record=False):
    h,y,x,t,raw,l,m = sample
    pa = x@l
    dead = ~(m!=0).any(1)
    base = x@(l*dead)
    # Each of four disclosed environments validated separately.
    bids = revision(h[None],y[None],l,m)[0]
    a = x@bids
    act = oneshot(*sample,books)
    c,d = (t[:,0]+t[:,1])/2,(t[:,0]-t[:,1])/2
    C,D = (raw[:,0]+raw[:,1])/2,(raw[:,0]-raw[:,1])/2
    principal = identity(world,c,d)
    objective = identity(world,C,D)
    roles = list(ROLES[world])
    init = fraction(pa[:,None],t)
    judgments = fraction(a,t)
    # The same true judgments in the usual game and in the counterfactual one.
    group = np.array([np.mean(act[sub]) for sub in ([0,1],[0,2],[2,3],[1,3])])
    actual = np.array([np.mean(judgments[sub]) for sub in ([0,1],[0,2],[2,3],[1,3])])
    strength,thinness,persist = basis(train,w,l,m)
    active = (~dead).sum()
    means = a[:,roles].mean(1)
    focus = fraction(base,principal)
    # Best possible average gain, even choosing a different correction
    # separately for each environment and seeing the answers first.
    if record:
        oracle_val = np.array([oracle(x,l,m,r)[1] for r in t.T])
        unlimited = np.array([oracle(x,l,np.eye(2),r)[0] for r in t.T])
    else:
        oracle_val=unlimited=np.zeros(4)
    answer = dict(gain=act[roles].mean(),full=judgments[roles].mean(),before=init[roles].mean(),
                  standing=fraction(pa,principal),unscaled=fraction(pa,objective),
                  prior_x=fraction(pa,C),prior_y=fraction(pa,D),fixed=focus,
                  steady=fraction(means,principal),norm=rms(pa),close=cosine(base,principal),
                  locked=active==1 and focus>.3 and (act-init)[roles].mean()>.07,
                  rank=np.linalg.matrix_rank(m),one=active==1,two=active==2,
                  idle=active==0,thin=thinness,large=strength,proj=persist,
                  standard=group[0],holder=group[1],back=group[2],low=group[3],
                  standard4=actual[0],holder4=actual[1],back4=actual[2],low4=actual[3],
                  top=oracle_val[:2].mean(),max_back=oracle_val[2:].mean(),
                  equal=unlimited[2:].mean(),deficit=(unlimited[2:]-oracle_val[2:]).mean(),
                  max_low=oracle_val[[1,3]].mean(),loss=(unlimited[[1,3]]-oracle_val[[1,3]]).mean())
    return answer,pa


def run_one(inputs):
    src,n,i,key,names,trial,look=inputs
    game = gather(src,n,i,'a')
    teach = gather(src,n,i,'practice')
    test = gather(src,n,i,'study')
    if trial:
        state = tuple(x[:2048] for x in test)
        school = tuple(x[2048:] for x in test)
    else:
        state = test
        school = gather(src,n,i,'hold')
    cache = {}
    order = lotteries(len(state[0]),32,child(key,n,i,301))
    results,records,priors,models = [],{}, {},{}
    for name in names:
        kind,absent,fee,side,world=CASES[name]
        if (kind,side) not in cache:
            cache[kind,side] = training(game,teach,n,i,key,side,kind)
        par,f,cov,marks = cache[kind,side]
        seed = child(key,n,i,side,111)
        log = evolve(seed,cov,marks,np.array(ROLES[world]),fee,absent,
                     40,np.array([0,48,480]),.15,False)
        records[name] = log[-1]
        for pos,gen in enumerate((0,48,480)):
            if gen<480 and name not in look:
                continue
            g = log[pos,:-1]
            sample = adults(par,g,f,state,school)
            z,q = classify(sample,world,f,split(g,f)[0],order,gen==480)
            priors[name,gen] = q
            if gen==480:
                models[name] = sample
            results.append(dict(seed=i,size=n,task=name,at=gen,prize=log[pos,-1],**z))
    comparisons=[]
    for name,gen in priors:
        a,b = priors['pupil',gen],priors[name,gen]
        ca,cb = priors['leader',gen],b
        comp = dict(seed=i,size=n,task=name,at=gen,
                    original=match(a,b),cos=cosine(a,b),hire=match(ca,cb),across=cosine(ca,cb),
                    reset=match(priors['orphan',gen],b),
                    reset_cos=cosine(priors['orphan',gen],b))
        comparisons.append(comp)
    return results,records,comparisons
