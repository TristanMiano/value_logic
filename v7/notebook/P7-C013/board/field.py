"""Prospective Othello study. Exact appraisal, adviser selection and paid renewal."""
import os
for var in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[var] = '1'
import argparse
import csv
from pathlib import Path
import numpy as np
from scipy.stats import beta, t
import archive as A
import choice as C
import league as L

HERE = Path(__file__).resolve().parent
ORDERS = np.array(A.ORDERS)
WIN = (0.,0.,.5,1.,1.)
LOST = tuple(1-x for x in WIN)
DISC = np.array([A.reward(o) for o in A.ORDERS])
FUTURE = list(range(1,A.U))


def key(n,i,k):
    return int(np.random.SeedSequence([611723,n,i,k]).generate_state(1)[0])


def fresh(n,i,k,size,left,style=0):
    b,m,r,_,tree = L.generate(n,size,left,key(n,i,k),style)
    assert np.array_equal(m < 0,r==0)
    assert (m>=0).sum(1).min()>=2
    return b,r,tree


def permutation(r, order):
    # old label i becomes order[i]. Every question on new labels is
    # translated to its pullback. Public archives are answered as usual.
    move = [sum(1 << i for i in range(5) if s & (1 << order[i])) for s in range(32)]
    return np.sum(A.read(r,move).astype(np.uint32)*A.BIT,axis=-1,dtype=np.uint32)


def break_link(r, rng):
    z = np.zeros_like(r)
    ix = rng.integers(len(A.ORDERS),size=len(r))
    for k in np.unique(ix):
        z[ix==k] = permutation(r[ix==k],A.ORDERS[k])
    return z


def pair(order):
    a,b=sorted([A.ORDERS.index(tuple(order)),A.ORDERS.index(tuple(order)[::-1])])
    return next(i for i in C.REVERSE if tuple(C.PAIRS[i])==(a,b))


def edge_order(bits, rng, both, normalize):
    """Find a path through outcomes often obtained on the same case.

    One pair of opposite teachers per action or all 60. The path with
    highest sum of adjacent co-occurrences wins, ignoring orientation.
    """
    u,c = np.unique(bits[bits!=0],return_counts=True)
    x = np.round(A.scores(u, DISC)*4).astype(int)
    rank = np.take_along_axis(ORDERS[None,:,:], (4-x)[:,:,None], axis=-1)[...,0]
    a,b=C.PAIRS[C.REVERSE].T
    pairs = rank[:,a]*5+rank[:,b]
    if both:
        weight = np.broadcast_to(c[:,None], pairs.shape)
    else:
        v = rng.integers(60,size=c.sum())
        pairs = pairs[np.repeat(np.arange(len(c)),c), v]
        weight = np.ones_like(pairs)
    f = np.bincount(pairs.ravel(),weights=weight.ravel(),minlength=25).reshape(5,5)
    f += f.T.copy()
    if normalize:
        freq = np.maximum(f.sum(0),1)
        f /= np.sqrt(freq[:,None]*freq[None,:])
    h = ORDERS[a]
    z = f[h[:,:-1],h[:,1:]].sum(1)
    return C.REVERSE[rng.choice(np.flatnonzero(z==z.max()))]


def trial(board, q, weights, label, out):
    """Does the owner pay a .001 premium for a pair when roles change?"""
    offered = int(label)
    train,test=q
    pay, tru = train@weights, test@weights
    competitor = pay.copy()
    competitor[offered] = np.inf
    choose = competitor.argmin(0)
    fee = competitor.min(0)-pay[offered]
    cost = tru[choose,np.arange(len(choose))]
    actual = cost - tru[offered]
    keep = fee > .001 + 1e-9
    truecost = tru.copy()
    truecost[offered]+=.001
    best = truecost.min(0)
    regret = np.where(keep,tru[offered]+.001,cost)-best
    assert regret.min()>=-1e-8
    out['renew'+board]=keep.mean()
    out['bid'+board]=fee.mean()
    out['saving'+board]=(actual*keep).mean()
    out['mistake'+board]=regret.mean()
    out['oracle'+board]=(np.argmin(truecost,0)==offered).mean()


def rank(bits, ix, label, rng, prefix, out):
    q,d=C.profile_sample(bits)
    v=q.mean(1)
    single=(d[C.PAIRS[:,0]]+d[C.PAIRS[:,1]]).mean(1)
    independent=(d[C.PAIRS[:,0]]*d[C.PAIRS[:,1]]).mean(1)
    y=C.menus(bits)
    winners={}
    for k,w in [('both',v),('alone',single),('uncoupled',independent),('move',y)]:
        best=rng.choice(np.flatnonzero(abs(w-w.min())<1e-9))
        out[prefix+k+'Top']=int(best==label)
        out[prefix+k+'Gap']=min(np.delete(w,label))-w[label]
        winners[k]=best
    for k,allreports,norm in [('path',True,False),('scaled',True,True),('sparse',False,False)]:
        best=edge_order(bits,rng,allreports,norm)
        out[prefix+k+'Top']=int(best==label)
        winners[k]=best
    out[prefix+'cert']=1-v[label]
    out[prefix+'play']=1-y[label]
    out[prefix+'nvalid']=ix
    return q, y, winners


def acts(bits, q):
    """Expected regret from following the input scalar judge directly."""
    y=A.read(bits,FUTURE)
    v=A.scores(bits,q)
    m=np.where((bits!=0)[...,None],v,-np.inf)
    p=(m==m.max(1,keepdims=True)).astype(float)
    p/=p.sum(1,keepdims=True)
    return (y.max(1)-np.sum(y*p.mean(-1,keepdims=True),1)).mean()


def one(args):
    n,i,outpath = args
    rng=np.random.default_rng(key(n,i,40))
    b,r,s=fresh(n,i,10,2048,6)
    x,u,v=fresh(n,i,12,512,7,1)
    h,w,t=fresh(n,i,13,512,7,-1)
    test = np.concatenate((u,w))
    record = {'n':n, 'i':i, 'openings':int((r!=0).sum()),'test':int((test!=0).sum()),
              'nodes':s[:,:,0].sum()+v[:,:,0].sum()+t[:,:,0].sum(),
              'terminals':s[:,:,1].sum()+v[:,:,1].sum()+t[:,:,1].sum()}
    # The label order is hidden. Require equivariance of the score vector.
    order=rng.permutation(5)
    label=pair(order)
    train=permutation(r,order)
    target=permutation(test,order)
    assert np.array_equal(permutation(train,order.argsort()),r)
    q, menu, win = rank(train, len(r),label,rng,'',record)
    z, m, _ = rank(target, len(test),label,rng,'new',record)
    f = z.mean(1)
    for k,j in win.items():
        record[k+'loss']=f[j]-f.min()
        record[k+'regret']=m[j]-m.min()
    for size in (1,15,24,29,30):
        if size==30:
            weights=np.ones((30,1))
        elif size==29:
            weights=np.ones((30,30))-np.eye(30)
        elif size==1:
            weights=np.eye(30)
        else:
            weights=np.array([rng.permutation(30)<size for _ in range(128)]).T.astype(float)
        trial(str(size),(q,z),weights/size,label,record)
    # Delete specified reasons. Compare with the same number of random deletions.
    def relabel(w):
        return sum(1 << j for i,j in enumerate(order) if w & (1 << i))
    def skipped(name, omitted):
        w=np.array([int(i not in omitted) for i in FUTURE])[:,None]
        trial(name,(q,z),w/w.sum(),label,record)
    skipped('win',[relabel(24)])
    skipped('lose',[relabel(3)])
    skipped('both',[relabel(24),relabel(3)])
    skipped('direct',[relabel(x) for x in A.covered([A.ASC,A.DESC])])
    skipped('other',[relabel(9),relabel(18)])
    weighted=np.ones((30,435))
    from itertools import combinations
    for j,(a,b1) in enumerate(combinations(range(30),2)):
        weighted[a,j]=weighted[b1,j]=0
    trial('28',(q,z),weighted/28,label,record)
    # Contrast the distributions answering adjacent or fixed outcomes, and the rest.
    line,_=C.line()
    mask=np.isin(r,line)
    for keyname, keep in [('simple',mask),('complex',~mask)]:
        h1 = train[keep & (r!=0)]
        record[keyname+'share']=len(h1)/(r!=0).sum()
        z1,d1=C.profile_sample(h1)
        a1=z1.mean(1)
        j=a1.argmin()
        record[keyname+'gap']=min(np.delete(a1,label))-a1[label]
        record[keyname+'best']=int(j==label)
    chaos=C.profile_sample(break_link(train,rng))[0].mean(1)
    record['chaosgap']=min(np.delete(chaos,label))-chaos[label]
    record['chaosbest']=int(chaos.argmin()==label)
    first = tuple(A.ORDERS[j] for j in C.PAIRS[win['both']])
    learned,_=A.select(train,5)
    for title, schedules in [('win',[WIN]),('two',[WIN,LOST]),
                             ('best',list(map(A.reward,first))),
                             ('five',list(map(A.reward,learned)))]:
        exposure,robust,regret = A.risk(target if title in ('best','five') else test,
                                        A.queries(schedules), FUTURE).mean(1)
        record[title+'exposed']=exposure
        record[title+'robust']=robust
        record[title+'actual']=regret
    assert abs(record['bestexposed']-m[win['both']])<1e-6
    record['imitate']=acts(target,list(map(A.reward,first)))
    record['bestimprove']=record['imitate']-record['bestactual']
    # Price of losing an individual teaching standard. All other priorities remain.
    assert not A.risk(test,A.covered(A.RING),FUTURE).any()
    vals = np.array([A.risk(test,A.covered(A.flip(A.RING,[j])),FUTURE).mean(1)
                     for j in range(10)])
    for l,k in enumerate(['exposed','robust','actual']):
        record['flip'+k]=vals[:,l].mean()
        record['flipmin'+k]=vals[:,l].min()
        record['flipmax'+k]=vals[:,l].max()
    # Representative opt-in if it costs .001 more to keep each old criterion.
    record['flipbuy']=(vals[:,0]>.001).mean()
    record['flipworth']=(vals[:,2]>.001).mean()
    # Count canonical duplicates within and across panels using scratch storage.
    import hashlib
    boards=np.concatenate((b,x,h))
    rotations=[np.rot90(boards,k,(1,2)) for k in range(4)]
    data=rotations+[s[:,::-1] for s in rotations]
    with open(outpath,'wb') as fh:
        for j in range(len(boards)):
            fh.write(hashlib.blake2b(min(d[j].tobytes() for d in data),digest_size=16).digest())
    return record


def table(file,rows):
    with open(file,'w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:format(float(x),'.10g') for k,x in row.items()})


def save(file,rows):
    with open(file,'w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def cp(hit,n,tail):
    return (beta.ppf(tail, hit,n-hit+1) if hit else 0.,
            beta.isf(tail, n-hit,hit+1) if hit<n else 1.)


def one_bound(a, tail, rate):
    a=np.asarray(a)
    if rate:
        return cp(int(a.sum()),len(a),tail)
    err=t.isf(tail,len(a)-1)*np.std(a,ddof=1)/np.sqrt(len(a))
    return a.mean()-err,a.mean()+err


def grade(records):
    rows, means = [], []
    for n in (8,26):
        r=[row for row in records if row['n']==n]
        m={k:np.array([x[k] for x in r],float) for k in r[0]}
        means.append({k:float(np.mean(x)) for k,x in m.items() if k!='i'})
        tests=[
            ('physical priority pair',m['bothTop'],.80,True),
            ('physical menu pair',m['moveTop'],.80,True),
            ('renew all',m['renew30'],.80,True),
            ('new question advantage',m['newbothGap'],.0025,False),
            ('new menu advantage',m['newmoveGap'],.0025,False),
            ('replace one',m['renew29'],.78,False),
            ('two selected withdrawals',m['renew28']-m['renewboth'],.55,False),
            ('direct question removal',-m['biddirect'],.025,False),
            ('half list',m['renew29']-m['renew15'],.55,False),
            ('forecast value',m['saving30'],.0025,False),
            ('advantage over independent successes',m['aloneloss']-m['bothloss'],.2,False),
            ('separate marginal forecasts competitive',m['bothloss']-m['uncoupledloss'],-.012,False),
            ('order lost under independent renaming',m['bothTop']-m['chaosbest'],.75,False),
            ('advantage over coarse victory pair',m['twoactual']-m['bestactual'],.035,False),
            ('playing versus imitating',m['bestimprove'],.035,False),
            ('3 more schedules',m['bestactual']-m['fiveactual'],.009,False),
            ('procedural sensitivity',m['flipbuy']-m['flipworth'],.40,False),
            ('complex cases',
             m['complexgap'] if n==8 else -m['complexgap'],0 if n==8 else .025,False)]
        for name,val,margin,rate in tests:
            lo,hi=one_bound(val,.025/(2*len(tests)),rate)
            rows.append(dict(n=n,name=name,gate=margin,exact=int(rate),value=val.mean(),
                             low=lo,high=hi,pass_gate=int(lo>margin)))
    return rows,means


def run():
    p=argparse.ArgumentParser()
    p.add_argument('scratch',type=Path)
    p.add_argument('--out',type=Path,default=HERE/'tables')
    p.add_argument('--pilot',action='store_true')
    p.add_argument('--workers',type=int,default=3)
    args=p.parse_args()
    args.scratch.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    todo=[(n,i,args.scratch/f'b{n}_{i}.bin') for i in
          (range(1,3) if args.pilot else range(700,764)) for n in (8,26)]
    import concurrent.futures
    with concurrent.futures.ProcessPoolExecutor(args.workers) as pool:
        records=list(pool.map(one,todo))
    keys=np.concatenate([np.fromfile(k,dtype='V16') for _,_,k in todo])
    assert len(keys)==3072*len(todo)
    duplicates=len(keys)-len(np.unique(keys))
    print('Prefix duplicates',duplicates,'of',len(keys))
    if args.pilot:
        print(*(r['scaledTop'] for r in records))
        print(*(r['renew28'] for r in records))
    tests,means=grade(records)
    table(args.out/'archive_blocks.csv',records)
    table(args.out/'archive.csv',means)
    save(args.out/'archive_checks.csv',tests)
    print(sum(t['pass_gate'] for t in tests),'of',len(tests),'gates')
    print('nodes including terminal checks',sum(r['nodes'] for r in records))
    print('terminals',sum(r['terminals'] for r in records))


if __name__=='__main__':
    run()
