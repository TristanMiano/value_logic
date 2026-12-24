"""P7-C014. A pilot who wants us to lose. Run python regatta.py OUT [1..3].

Only NumPy and SciPy. Use one BLAS thread, no raw trial dumps.
"""
from pathlib import Path
from itertools import combinations
from concurrent.futures import ProcessPoolExecutor
import sys
import csv
import numpy as np
from scipy.stats import beta, t

A, T, W = 6, 12, 9
MENUS = [np.array(list(combinations(range(A), k))) for k in (2, 3, A)]
CLIENTS = ('win','lose','rank','lowrank','cargo','waste','calm','rough')
PILOTS = ('win','lose','fast','slow','cargo','calm','vote','chosen')
BASE = ('raw','matched','full')
TRIALS = (8,64,512,4096)
N = 192
SEED = 1498371


def generator(*x):
    return np.random.default_rng([SEED, *x])


def weather(n, L, repeat, rng):
    return rng.integers(-5,6,(n,L//repeat,W)).repeat(repeat,axis=1)


def boats(charts):
    """Dynamic programming across lanes, free final lane.

    Each of the boats chooses its own best forecast path from the
    center. Backward pass resolves ties in favor of lower next lanes.
    """
    n,L,w = charts.shape
    follow = np.empty((L,n,w),dtype=np.int32)
    value = np.zeros((n,w),dtype=np.int64)
    i = np.arange(w)
    opts = np.stack((np.maximum(i-1,0),i,np.minimum(i+1,w-1)),axis=1)
    for step in reversed(range(L)):
        score = (charts[:,step]+value)[:,opts]
        choice = score.argmax(axis=-1)
        follow[step] = opts[i,choice]
        value = score.max(axis=-1)
    path = np.empty((n,L),int)
    idx = np.arange(n)
    pos = np.full(n,w//2)
    for j,row in enumerate(follow):
        pos = row[idx,pos]
        path[:,j] = pos
    assert np.all(np.abs(np.diff(path,prepend=w//2,axis=1))<=1)
    assert np.array_equal(charts[idx[:,None],np.arange(L),path].sum(1),value[:,w//2])
    return path


def river(law,number):
    # 0 discovery and 1 test use the short law. 2 is a long, persistent tide.
    rng = generator(0,law,number)
    L, repeat = (108,3) if law==2 else (36,1)
    terrain = rng.integers(0,4,(L,W))
    path = boats(terrain+weather(A+1,L,repeat,rng))
    wind = weather(T,L,repeat,rng)
    local = wind[:,np.arange(L),path]
    ticks = local+terrain[np.arange(L),path]
    score = ticks.sum(-1)
    win = (score[:,:A] > score[:,A,None]).astype(int)
    raw = score[:,:A]
    rank = (raw[:,:,None]>raw[:,None,:]).sum(-1)
    cargo = rng.integers(0,2,(T,L,W))[:,np.arange(L),path[:A]].sum(-1)
    calm = (local[:,:A]>-4).sum(-1)
    first = ticks[:,:A,:L//3].sum(-1)
    pupil = np.stack((win,1-win,rank/(A-1),1-rank/(A-1),
                      cargo/L,1-cargo/L,calm/L,1-calm/L))
    # Ties on every teacher's recommendation follow a common random
    # priority in each river, independent of the firm and both pupils.
    order = rng.permutation(A)
    feats = np.stack((win,raw,rank,cargo,calm,first),axis=0)
    return pupil, feats, order


def top(x,order):
    return order[np.argmax(x[...,order],axis=-1)]


def mixtures():
    # Fixed candidate bank, including neither other rivers' coefficients nor tides.
    return generator(1).normal(size=(64,6))


def recommend(feats,order,coefs=None):
    if coefs is not None:
        scale = feats.std(axis=(1,2),keepdims=True)
        feat = (feats-feats.mean(axis=(1,2),keepdims=True))/np.where(scale>0,scale,1.)
        return top(np.einsum('ih,htk->itk',coefs,feat),order)
    win, speed, _, cargo, calm, _ = feats
    tags = top(np.stack([win,-win,speed,-speed,cargo,calm]),order)
    votes = np.eye(A,dtype=int)[tags[[2,4,5]]].sum(axis=0)
    return np.vstack((tags,top(votes,order)))


def gross(pupil, messages, groups):
    """Number of goals x number of reports. Weighted joint per label then best legal act."""
    one_hot = np.eye(T if messages.max()>=A else A)[messages]
    tally = np.einsum('its,ctk->cisk',one_hot,pupil)
    plain = pupil.sum(axis=1)
    values = []
    for m in groups:
        v = tally[...,m].max(axis=-1).sum(2)  # C,I,M
        values.append((v-plain[:,m].max(-1)[:,None,:])/T)
    return values


def pooled(values):
    return np.mean([v.mean(axis=(0,2)) for v in values],axis=0)


def discover():
    coefs = mixtures()
    vals = []
    for sample in range(64):
        pupil, feats, order = river(0,sample)
        vals.append(pooled(gross(pupil,recommend(feats,order,coefs),MENUS)))
    values = np.mean(vals,axis=0)
    return coefs,values,int(values.argmax())


def matching_options():
    pairs = list(combinations(range(T),2))
    def rec(indices):
        if not indices:
            yield []
            return
        for j in indices[1:]:
            for rest in rec([s for s in indices[1:] if s!=j]):
                yield [pairs.index((indices[0],j))]+rest
    m = np.array(list(rec(list(range(T)))))
    assert m.shape==(10395,6)
    return np.array(pairs),m


PAIRS, MATCHINGS = matching_options()


def hindsight(pupil):
    # Group 12 tides into six pairs. Maximize equal-weight menu and client value.
    totals = pupil[:,PAIRS,:].sum(axis=2) # client, tide pair, boat
    weights = np.mean([totals[...,m].max(-1).mean(axis=(0,2)) for m in MENUS],axis=0)
    chosen = MATCHINGS[weights[MATCHINGS].sum(axis=1).argmax()]
    labels = np.empty(T,dtype=int)
    labels[PAIRS[chosen]]=np.arange(A)[:,None]
    return labels


def exposed(boats_pay):
    """Opposites differ on some lesson and some pair or triple.
    For binary winning this classifier can use unit-cube geometry.
    """
    rows = np.unique(boats_pay.T,axis=0)
    cross = any((a>b).any() and (a<b).any() for a,b in combinations(rows,2))
    # Crossing and >2 distinct vertices of a cube: active turn or another component.
    return int(cross and len(rows)>2)


def trained(win, msg, number, law):
    # Independent experience, tie order and pilot priorities for the two learners.
    # A label is an option to hear this pilot's report on a coming tide.
    # Every trial includes the race earnings of all boats and the pilot labels.
    # Use integer counts. Unknown state values are never read by the buyers.
    rngs = [generator(3,law,number,z) for z in (0,1)]
    streams = [r.integers(T,size=TRIALS[-1]) for r in rngs]
    available = [r.permutation(len(msg)) for r in rngs]
    priority = [r.permutation(A) for r in rngs]
    real = np.stack((win,1-win)).astype(int)
    assert msg.shape==(len(PILOTS),T)
    out = []
    previous = [None]*len(MENUS)
    for trials in TRIALS:
        actual = []
        for z,st in enumerate(streams):
            q = np.bincount(st[:trials],minlength=T)
            tally = np.einsum('its,t,tk->isk',np.eye(A,dtype=int)[msg],q,real[z])
            actual.append((q@real[z],tally))
        for k,group in enumerate(MENUS):
            agents = []
            for z,rng in enumerate(rngs):
                base,joint = actual[z]
                g = group
                # Sort group by private lifetime priority among actions
                g = np.take_along_axis(g,np.argsort(np.argsort(priority[z])[g],axis=1),axis=1)
                a0 = g[np.arange(len(g)),base[g].argmax(axis=1)]
                u = joint[...,g]
                action = g[np.arange(len(g)),u.argmax(-1)]  # pilots, labels, menus
                bids = u.max(axis=-1).sum(axis=1) - base[a0]
                assert bids.min()>=0
                teacher = available[z][bids[available[z]].argmax(axis=0)]
                price = bids.max(axis=0)/trials
                # Exact income from the chosen response chart, averaged over tides.
                taken = action[np.arange(len(msg))[:,None],msg]  # pilot, tide, menu
                income = real[z][np.arange(T)[None,:,None],taken]
                net = income.mean(axis=1)-real[z][:,a0].mean(axis=0)
                selected = taken[teacher,:,np.arange(len(g))]
                cash = net[teacher,np.arange(len(g))]
                old = real[z][:,a0].mean(axis=0)
                agents.append(dict(bids=bids/trials,chosen=teacher,price=price,
                                   net=net,selected=selected,cash=cash,old=old))
            x,y=agents
            common = np.minimum(1,np.minimum(x['price'],y['price'])*4)
            same = x['chosen']==y['chosen']
            bothsame = common*same
            def merge(metric):
                return np.stack([a[metric] for a in agents])
            rate = np.minimum(merge('price')*4,1)
            gain = rate*merge('cash') - rate*rate/8  # uniform fee, analytic expectation
            veto = 0.
            if k==2:
                forced = real[1][np.arange(T),msg[0]].mean()
                veto = (y['net'][0]+y['old'])[0]-forced
            switches = 0.
            if previous[k] is not None:
                old_rate,old_teacher = previous[k]
                switches = np.mean(np.minimum(old_rate,rate)*(old_teacher!=merge('chosen')))
            previous[k] = rate, merge('chosen')
            out.append([trials,len(group[0]),np.abs(x['bids']-y['bids']).mean(),
                        np.abs(x['price']-y['price']).mean(),rate.mean(),common.mean(),
                        bothsame.mean(),gain.mean(),veto,switches,
                        np.mean(bothsame[:,None]*(x['selected']!=y['selected'])),
                        np.mean(bothsame[:,None]*(real[0][np.arange(T),x['selected']]!=
                                                 real[0][np.arange(T),y['selected']])),
                        np.mean(merge('bids')-merge('net')),
                        np.mean(np.abs(merge('bids')-merge('net')))])
    return np.array(out)


def evaluate(job):
    law,i,coef = job
    pupil,feats,order = river(law,i)
    win = pupil[0].astype(int)
    msg = np.vstack((recommend(feats,order),recommend(feats,order,coef[None])))
    labels = np.vstack((msg, np.arange(T)//2, hindsight(pupil), np.arange(T)))
    values = gross(pupil,labels,MENUS)
    access = pooled(values)
    h = len(PILOTS)
    exact = []
    for group,v in zip(MENUS,values):
        exact.append(np.stack((v.mean(axis=(0,2)),v[0].mean(-1),v[1].mean(-1),
                               np.abs(v[0]-v[1]).mean(-1)),axis=-1))
    assert np.allclose(values[0][0],values[0][1])
    assert np.isclose(values[-1][0,0,0],values[-1][0,2,0])
    assert np.isclose(values[-1][0,0,0],values[-1][0,-1,0])
    assert np.all(values[0]>=-1e-8)
    fits = trained(win,msg,i,law)
    gap = np.max(np.abs(values[1][0,:h]-values[1][1,:h]))
    tested = [exposed(win),int(gap>=1/T-1e-9),
              np.mean(values[0][:,2]-values[0][:,0]),
              values[-1][0,0,0]-values[-1][0,1,0],
              access[h-1]-access[0],access[h+1]-access[h-1],
              fits[0,2]-fits[-3,2],fits[-2,2]-fits[-3,2],
              fits[-3,6]-fits[-1,6],fits[-1,8]]
    assert tested[0]>=tested[1]
    return np.array(tested),np.array(exact),fits


def dump(path,header,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(header.split())
        for line in rows:
            writer.writerow([f'{a:.9f}' if isinstance(a,(np.floating,float)) else a for a in line])


def interval(vals,jobs=10,binary=False):
    n = len(vals)
    p = .025/jobs
    if binary:
        yes = int(vals.sum())
        return (beta.ppf(p,yes,n-yes+1) if yes else 0.,
                beta.isf(p,yes+1,n-yes) if yes!=n else 1.)
    radius = t.isf(p,n-1)*np.std(vals,ddof=1)/n**.5
    return vals.mean()-radius,vals.mean()+radius


def run(dest,jobs):
    assert 1<=jobs<=3
    dest.mkdir(parents=True,exist_ok=True)
    coefs,val,k = discover()
    dump(dest/'discover.csv','index victory speed rank cargo calm early value chosen',
         [[i,*a,v,int(i==k)] for i,(a,v) in enumerate(zip(coefs,val))])
    print('Discovery',k,coefs[k],val[k],flush=True)
    exact,learning,panels,summary = [],[],[],[]
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for law in (1,2):
            measures,means,fits = map(np.stack,zip(*pool.map(evaluate,[(law,i,coefs[k]) for i in range(N)])))
            for i,row in enumerate(measures):
                panels.append([law,i,*row])
            for j,cut in enumerate([.90,.80,.005,.020,.005,.005,.035,.015,.05,.30]):
                lo,hi = interval(measures[:,j],binary=j<2)
                row = [law,j+1,measures[:,j].mean(),lo,hi,cut,int(lo>cut)]
                print(*row)
                summary.append(row)
            for a,group in zip(means.mean(0),MENUS):
                for tname,row in zip(PILOTS+BASE,a):
                    exact.append([law,len(group[0]),tname,*row])
            for line in fits.mean(axis=0):
                learning.append([law,int(line[0]),int(line[1]),*line[2:]])
    dump(dest/'truth.csv','law moves teacher mean win lose price_gap',exact)
    dump(dest/'pupils.csv','law races moves gap best_gap pay both same net veto switch disagree outcome bias abs',learning)
    dump(dest/'rivers.csv','law river '+' '.join('t'+str(i) for i in range(1,11)),panels)
    dump(dest/'tests.csv','law forecast mean lo hi margin above',summary)


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]))
