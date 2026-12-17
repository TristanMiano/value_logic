"""Measure demand, pressure intervals and revealed action on same-state forks."""
import sys,time
from pathlib import Path
import csv
import numpy as np
from fractions import Fraction as F
from last_claim import (START,END,HALF,boards,model,solve,point,solution,at,as_lines)
from gate import H,GATES,WINDOW
from courts import court,candidates,delta
from gate_eval import read as read_ledger

N=192
CASES=(5,7)
KEYS=tuple(range(301,429))
CHARGE=HALF
POINTS=(START,HALF,END)
RATES=(1,3,5)
MEASURES=('strict','never','possible','atcoin','atlow','athigh','later','first','second',
          'neither','both_always','separated','hump','buy','discretion','many','pieces',
          'supported','without','switches','early','access','point','mixed')


def bid(pair,chosen,j):
    # one alternate move with optimally contested play after either
    return tuple(tuple((x,yes[0][1]-b,yes[0][2]-m) for x,b,m in no)
                 for yes,no in zip(pair[chosen],pair[j]))


def moments(fs):
    stats,z=solution(fs,CHARGE)
    u=[(at(f,START)+2*at(f,END))/3 for f in fs]
    m=min(u)
    return dict(**{k:stats[k] for k in MEASURES},two=int(m>CHARGE),
                gap2=int(m>CHARGE>=stats['point']),
                coin0=int(stats['coin']>0),same_p=int(stats['coin']>CHARGE),
                strict0=int(stats['early']>0),never0=int(stats['early']>0>=stats['point']),
                age=int(stats['plus']>0),reduce=int(stats['minus']>0))


def act(q,rng):
    # continuous weights normally have no ties
    peak=q.max()
    return int(np.argmax(np.where(q>peak-1.e-10,rng,-np.inf)))


def play(choices,gene,draw,k,ids):
    d=choices[k]
    q=ids@gene
    w=gene.copy()
    w[H]=0.
    near=act(q,draw)
    no=act(ids@w,draw)
    peak=d.max()
    outside=np.max(d[np.arange(len(d))!=0])
    return np.array([float(near==0),float(no==0),float(near!=no),
            float(peak==d[near]),float(d[0]>outside),float(d[0]>=outside),
            d[near]-d[no],peak-d[near],d[0]-outside,float(near==0 and d[0]<peak)])


FIELDS=('act','erase','changed','optimal','perfect','weak','earned','regret','true_bid','wrong')


def signals(b,end):
    _,dirs,idx=court(H)
    moves=np.empty(64,np.int32)
    count=candidates(b,1,dirs,moves)
    a=moves[:count]
    e=np.eye(10)
    x=np.array([[delta(b,dirs,1,int(site),w,idx) for w in e] for site in a])
    assert len(a)>1
    at0=list(a).index(end)
    assert x[at0,H]==1 and x[:,H].sum()==1
    return x,at0


def probe(boards_,info,ledger,seed,count):
    rng=np.random.default_rng(int(seed))
    rows=[]
    chosen=[]
    trials=[]
    for j,(root,r) in enumerate(zip(boards_,info)):
        tree=model(root)
        bids,pairs=solve(tree,True)
        features,take=signals(root,int(r[1]))
        assert take+1==tree[0,6] and len(pairs)==len(features)
        x=int(rng.choice(np.delete(np.arange(len(pairs)),take)))
        # Keep a random alternative, independent of all payoffs.
        compare=[take,x]
        forced=bid(pairs,take,x)
        yes,others,leaves=point(tree,1,2)
        a=moments(bids)
        b=moments(forced)
        assert all(b[k]>=a[k] for k in ('point','mixed','early','access','later','atcoin'))
        code=''.join('XO.#'[{-1:1,1:0,0:2,2:3}[int(v)]]
                     for v in root.reshape(10,10)[1:9,1:9].ravel())
        basic=dict(case=j,code=code,end=int(r[1]),count=int(r[2]),alternate=x,
                   attempts=int(r[0]),nodes=len(tree),leaves=leaves)
        rows.append(dict(**basic,up=as_lines(bids[0]),down=as_lines(bids[1]),**a))
        chosen.append(dict(**basic,up=as_lines(forced[0]),down=as_lines(forced[1]),**b))
        # Prefix offer order is restored to claimant first, preserving tie lotteries.
        order=[take,*[v for v in range(len(pairs)) if v!=take]]
        trial=[]
        draw=rng.random(len(pairs))
        for p,h in zip(POINTS,RATES):
            y=np.array([[float(at(z,p)) for z in o] for o in pairs]).T
            if p==HALF:
                assert np.array_equal(y[:,take]*2,yes)
                assert np.array_equal(np.delete(y,take,axis=1).max(1)*2,others)
            for keep in (order,compare):
                joint=[]
                for c in (0,1):
                    u=ledger[c,h]*(1-2*c)
                    joint.append(play(y[:,keep],u,draw[keep],c,features[keep]))
                trial.append(joint)
        trials.append(trial)
    return rows,chosen,np.array(trials)


def run(work,i,left,count=N):
    t=time.perf_counter()
    folder=work/'last'/str(left)
    folder.mkdir(exist_ok=True,parents=True)
    f=folder/f'{i}_{count}.npz'
    if f.exists():
        return
    ledger,_=read_ledger(work,i)
    # Each independent pair of roles sees the same independent sample of
    # positions at this depth. Reuse the pair at the other depth.
    seeds=np.random.SeedSequence([384489,i,left]).generate_state(2)
    b,m=boards(count,int(seeds[0]),left)
    a,c,x=probe(b,m,ledger,seeds[1],count)
    for name,rows in [('all',a),('two',c)]:
        with open(folder/f'{i}_{count}_{name}.csv','w',encoding='utf8',newline='') as out:
            w=csv.DictWriter(out,list(rows[0].keys()),lineterminator='\n')
            w.writeheader()
            w.writerows(rows)
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez_compressed(out,play=x.reshape(count,3,2,2,len(FIELDS)),ledger=ledger,
                          fields=FIELDS,terms=RATES)
    f.with_suffix('.part').replace(f)
    print(i,left,count,round(time.perf_counter()-t,3),flush=True)


if __name__=='__main__':
    for j in map(int,sys.argv[3:]):
        run(Path(sys.argv[1]),j%1000,j//1000,int(sys.argv[2]))
