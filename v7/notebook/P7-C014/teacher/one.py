"""Ten-price diagnostic on active racing crews. Run python one.py OUT."""
from itertools import combinations, permutations
from pathlib import Path
import sys

import numpy as np
from regatta import A,T,W,boats,weather,generator,dump,interval

N = 256
STEPS = (16,128,1024,8192)
SCHOOLS = ('fast','mean','min')
REPLIES = np.array([[int(t in yes) for t in range(T)]
                    for yes in combinations(range(T),T//2) if 0 in yes])
ALL_PAIRS = list(combinations(range(A),2))
QUARTETS = list(combinations(range(A),4))
ENTRY = np.array([[ALL_PAIRS.index(p) for p in combinations(q,2)] for q in QUARTETS])


def offers(n):
    assert n in (4,5)
    pairs = list(combinations(range(n),2))
    trips = list(combinations(range(n),3)) if n==4 else []
    index = {p:i for i,p in enumerate(pairs+trips)}
    positions=[]
    for order in permutations(range(n)):
        if order[0]>order[-1]:
            continue
        seq=[]
        for i,j,k in combinations(order,3):
            marks = [(i,j),(j,k),(i,k),(i,j,k) if trips else (i,k)]
            seq.append([index[tuple(sorted(x))] for x in marks])
        positions.append(seq)
    assert len(pairs+trips)==10
    return pairs+trips,np.array(positions)


OFFERS = {n:offers(n) for n in (4,5)}


def estimate(t,n):
    """Minimax expression in one.md. t has last dimension 10."""
    args = t[...,OFFERS[n][1]]
    bound = args[...,0]+args[...,1]-np.minimum(args[...,2],args[...,3])
    cheap = t[...,:6 if n==4 else 10].min(axis=-1)
    return np.minimum(cheap,bound.max(-1).min(-1))


def middle(i):
    rng = generator(4,i)
    L=72
    terrain = rng.integers(0,4,(L,W))
    path = boats(terrain+weather(A+1,L,2,rng))
    tide = weather(T,L,2,rng)
    ticks = (terrain+tide)[:,np.arange(L),path].sum(axis=-1)[:,:A]
    rank = (ticks[:,:,None]>ticks[:,None,:]).sum(-1)
    return ticks,rank


def reports(ticks,rank):
    # Report which half of the original fleet a fastest boat belongs to.
    groups = np.arange(A)
    yield (ticks.argmax(axis=1)<3).astype(int),groups
    # Rank in fifths of a prize. On pairs both opposing students value
    # the same information. Enumerate all unordered equal splits.
    u = REPLIES@rank
    v = rank.sum(0)-u
    pair = np.array(ALL_PAIRS)
    gain = u[:,pair].max(-1)+v[:,pair].max(-1)-rank.sum(0)[pair].max(-1)
    yield REPLIES[gain.sum(axis=1).argmax()],groups
    by4 = gain[:,ENTRY]  # report, quartet, pair
    key = by4.min(-1)*(T*5*6+1)+by4.sum(-1)
    j,k = np.unravel_index(key.argmax(),key.shape)
    q=QUARTETS[k]
    yield REPLIES[j],np.array(list(q)+[x for x in groups if x not in q])


def prices(counts,values,report,n):
    """Return integer numerator in cumulative fifths.
    counts shape record lengths, students, menu-specific histories, tides."""
    by_reply = np.einsum('skmt,ktb,tr->skmrb',counts,values,
                         np.eye(2,dtype=int)[report])
    x = np.zeros(by_reply.shape[:3],dtype=np.int64)
    for j,options in enumerate(OFFERS[n][0]):
        v = by_reply[:,:,j,:][...,list(options)]
        x[:,:,j] = v.max(-1).sum(-1)-v.sum(-2).max(-1)
    assert x.min()>=0
    return x


def records(i):
    # Independent buyer and offer histories, paired across tutors.
    streams = generator(5,i).integers(T,size=(2,10,STEPS[-1]))
    return np.array([[[np.bincount(r[:s],minlength=T) for r in person]
                       for person in streams] for s in STEPS])


def study(i):
    ticks,rank = middle(i)
    pupils = np.stack((rank,5-rank))
    local = records(i)
    shared = np.broadcast_to(local[:,:,:1],local.shape)
    metrics = []
    cases = []
    for key,(report,idx) in enumerate(reports(ticks,rank)):
        for n in ((4,5) if key<2 else (4,)):
            truth = prices(np.ones((1,2,10,T),dtype=int),pupils[:,:,idx],report,n)
            bottom = truth[0,0,:6 if n==4 else 10].min()
            if n==4:
                cases.append([int(bottom>0),bottom/(5*T)])
            for private,data in enumerate((shared,local)):
                x = prices(data,pupils[:,:,idx],report,n)
                den = np.array(STEPS)[:,None,None]*5
                # Nearest cent with ties up.
                quote = (200*x+den)//(2*den)
                h = estimate(quote,n)
                cheap = quote[:,:,:6 if n==4 else 10].min(-1)
                raw = estimate(x,n)
                if not private:
                    assert (raw==0).all() and (np.abs(h)<=1).all()
                assert np.array_equal(estimate(quote+4,n),h+4)
                for z,s in enumerate(STEPS):
                    below = h[z] < 2
                    above = h[z]+4 > 2
                    metrics.append((key,n,private,s,
                                    int(np.all(below&above)),
                                    int(np.all(cheap[z]<2)),
                                    np.abs(h[z]).mean()/100,
                                    cheap[z].mean()/100,
                                    np.abs(raw[z]).mean()/(5*s),
                                    np.mean(h[z]>2),np.mean(above),
                                    int(np.all(cheap[z]>0)),
                                    np.std(quote[z],axis=-1).mean()/100,
                                    int((h[z,0]>2)!=(h[z,1]>2))))
    cases=np.array(cases)
    metrics=np.array(metrics)
    def both(pupil,lr,t,col):
        row=metrics[(metrics[:,0]==pupil)&(metrics[:,1]==4)&(metrics[:,2]==lr)&(metrics[:,3]==t)]
        assert len(row)==1
        return row[0,col]
    tests = [cases[2,0],cases[0,0],1-both(2,0,8192,5),1-both(1,0,8192,5),
             1-both(2,1,16,4),1-both(2,1,8192,4)]
    return np.array(tests),cases,metrics


def run(dest):
    dest.mkdir(parents=True,exist_ok=True)
    tests,cases,metrics = map(np.stack,zip(*[study(i) for i in range(N)]))
    dump(dest/'pairs.csv','river fast mean min fee_fast fee_mean fee_min cheap_min cheap_mean early late',
         [[i,*row[:,0],*row[:,1],*tests[i,2:]] for i,row in enumerate(cases)])
    dump(dest/'probe.csv','pilot boats local trials success cheap error cheap_error exact_error false yes all_positive spread disagreement',
         [[SCHOOLS[int(k)],int(n),int(personal),int(s),*r] for k,n,personal,s,*r in metrics.mean(0)])
    rows=[]
    for j,(bound,sign) in enumerate([(.6,1),(.10,-1),(.35,1),(.20,-1),(.25,1),(.10,-1)]):
        lo,hi=interval(tests[:,j],jobs=6,binary=True)
        ok=lo>bound if sign>0 else hi<bound
        rows.append([j+1,int(tests[:,j].sum()),tests[:,j].mean(),lo,hi,bound,sign,int(ok)])
        print(*rows[-1])
    dump(dest/'trial_tests.csv','test n frequency lo hi margin direction pass',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
