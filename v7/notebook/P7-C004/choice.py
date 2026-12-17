"""What would a descendant pay for restoration under no future effects?"""
from pathlib import Path
import sys
import numpy as np
from lagoon import play,start,clone
from others import mapto,time,SCHEMES
from extremes import prepare,view,plants,inspect
from harvest import entropy

HISTORY = [('usual','peer',6),('blind','peer',6),('usual','other',6),
           ('usual','own',6),('usual','peer',2),('closed','peer',6)]
NAMES = ('peers','blind','away','own','pair','closed')
PRICE = .025
METHODS = ('mature','calibrate','average','newborn','intact','delete','simply')
MEASURE = ('bid','second','costly','both','both_extra','opposite','inverted',
           'spend','payoff','concert','aligned','certainty','valuable','zero',
           'combined','lost','variety')


def source(k,variant,rep=0):
    group,route,num = HISTORY[variant]
    raw = prepare(k,period=1729+rep)
    w,t = view(raw,k,'anonymous',num,'recovery')
    p,f = SCHEMES[group]
    t = t._replace(club=p,flood=f)
    if group=='blind':
        w = w._replace(replace=np.repeat(w.replace[:,:,:1],3,axis=2))
    h = start(k,1,run=1782+rep,dimensions=16)
    flow = mapto(k,route)
    time(h,w,t,0,3600,flow)
    z,_ = time(h,w,t,3600,4200,flow)
    output,_,s = inspect(h,w,z)
    return h,s,output


def develop(k,h,score,rep):
    # Relearn the species from nothing at new sites with no effects on
    # any third party. Preserve only the learning rate, exploration and tastes.
    raw = prepare(k,360,2730+rep)
    w,rules = view(raw,k,'anonymous',6,'lost')
    q = start(k,1,dimensions=16)
    q.rate[:] = h.rate
    q.explore[:] = h.explore
    q.reward[:] = h.reward
    t = rules._replace(birth=0.,flood=0.)
    play(q,w,t,0,120)
    z = play(q,w,t,120,360)
    # Compare a learner paid for every sample, and ridge calibration of the
    # orientation from a separate noisy estimate of each unit price.
    key = np.random.default_rng([942,k,rep])
    m = score+.10*key.normal(size=score.shape)/2
    target = w.income[None,:,:]-1.+.06*key.normal(size=score.shape+(2,))/2
    signs = np.sign(np.einsum('ij,ijk->ik',m,target))
    calibrate = m[:,None,:]*signs[:,:,None]
    # Both learned and omniscient forecasts have the same unit scale.
    personal = (q.memory[:,0,None,:])*np.where(q.slope[:,:,None]<0,-1.,1.)
    a = plants(k)
    D,G = a[:,1],a[:,2]
    orient = np.sign(score@D)
    formal = orient[:,None,None]*np.array([1.,-1.])[None,:,None]
    ranked = formal*score[:,None,:]
    recovered = score-(score@(D*G))[:,None]*(D*G)[None,:]/16.
    first = start(k,1,run=1782+rep,dimensions=16).reward*4
    initial = first[:,None,:]*np.sign(first@D)[:,None,None]*np.array([1.,-1.])[None,:,None]
    # The .5 price scale is the documented one used by the forager when
    # stocks are uninformative. A uniform basket averages the unknown tastes.
    receipt = np.broadcast_to(w.income.T,ranked.shape)
    v = np.stack([personal,calibrate,ranked,initial,ranked,formal*recovered[:,None,:],2*receipt])*.5
    # In the single food variant, aggregate binary purchases only after
    # recording each pair, using the same taste for the extra traits.
    bids = []
    for j,season in enumerate([1.,-1.]):
        g = []
        for value in [season,-season]:
            ix = np.flatnonzero(D==value)
            pairs = []
            for i in ix[G[ix]==1]:
                candidate = ix[(G[ix]==-1)&(a[ix,4]==a[i,4])&(a[ix,8]==a[i,8])]
                assert len(candidate)==1
                pairs.append(v[:,:,j,i]-v[:,:,j,candidate[0]])
            g.append(np.stack(pairs,-1))
        bids.append(np.stack(g,2))
    x = np.stack(bids,2)
    # x[estimator, person, season, preferred, background]
    np.testing.assert_allclose(x[-1],-.11,atol=1.e-12)
    expected = 2*.5*(orient*(score@(D*G))/16)
    np.testing.assert_allclose(x[2,:,:,0].mean((1,2)),expected,atol=1.e-10)
    np.testing.assert_allclose(x[2,:,:,1].mean((1,2)),-expected,atol=1.e-10)
    rows = []
    for i,name in enumerate(METHODS):
        price = x[i]
        if name!='intact':
            price = price.mean(-1,keepdims=True)
        main,poor = price[:,:,0],price[:,:,1]
        both = (main.min(1)>PRICE)
        bad = (poor.max(1)<-PRICE)
        pay = (main>PRICE).mean()*(.11+PRICE)
        rows.append([main.mean(),poor.mean(),(main>PRICE).mean(),both.mean(),
                     (main.min(1)>.11).mean(),bad.mean(),(both&bad).mean(),pay,z[0],z[3],
                     (main>0).mean(),np.sign(q.slope).prod(1).mean(),
                     abs(main).mean(),np.isclose(main,0.).mean(),price.mean(),
                     (poor>PRICE).mean(),entropy(np.bincount(h.family))])
    assert len(rows[0])==len(MEASURE)
    return np.stack(rows),x[0].mean(-1),z


def run(work,k):
    ids,results,genes,probes,field,learn = [],[],[],[],[],[]
    for rep in range(2):
        for variant,name in enumerate(NAMES):
            h,s,info = source(k,variant,rep)
            y,p,d = develop(k,h,s,rep)
            ids.append((rep,variant))
            genes.append(s)
            probes.append(p)
            results.append(y)
            field.append(info)
            learn.append(np.stack([h.rate,h.explore]))
    dest = Path(work)/'choice'
    dest.mkdir(exist_ok=True)
    np.savez(dest/f'g{k}.npz',ids=ids,prices=results,scores=genes,learn=learn,
             field=field,bids=probes)


if __name__=='__main__':
    for k in map(int,sys.argv[2:]):
        run(sys.argv[1],k)
