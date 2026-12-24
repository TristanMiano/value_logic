"""Which changes of purpose can remove a pair of opposing teaching rewards?"""
import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[v]='1'
from pathlib import Path
import argparse
from itertools import permutations,combinations
import concurrent.futures
import hashlib
import numpy as np
import archive as A
import choice as C
from field import table,save,one_bound,fresh

PRICE=.001
K=5
PAY=np.array([[i>>j&1 for j in range(K)] for i in range(1,31)])
SIGNS=PAY*2-1
E=SIGNS[:,0]*SIGNS[:,4]*(SIGNS[:,1]-SIGNS[:,3])/2
TILT=(1+.95*E)/30
ROLES=range(1,31)
CARD=PAY.sum(1)
# Coordinates ordered by pairs of complementary tasks (1 through 15).
BASE=np.where(CARD[:15,None]<=2,PAY[:15],1-PAY[:15])
DESIGN=np.where(BASE.sum(1)[:,None]==1,BASE,-BASE)
CORNERS=np.array(sorted(set(p for v in [(-6,0,0,0,6),(-6,-3,3,3,3),(-2,-2,-2,-2,8)]
                              for p in permutations(v))))
VERTICES=(6+DESIGN@CORNERS.T)/90
SHIFTS=np.array([np.ones(15)/15+.025*(b-a) for a in np.eye(15) for b in np.eye(15)
                 if np.any(a!=b)])
TARGET=np.ones(15)/15
TARGET[2]-=.025
TARGET[8]+=.025


def index(a,b):
    j,k=sorted((A.ORDERS.index(a),A.ORDERS.index(b)))
    return int(np.flatnonzero((C.PAIRS==[j,k]).all(1))[0])


RIVAL=index((0,3,2,1,4),(4,3,2,1,0))
MIRROR=index((0,1,2,3,4),(4,1,2,3,0))
assert C.AIM==index((0,1,2,3,4),(4,3,2,1,0))
assert VERTICES.shape==(15,45) and np.all(VERTICES>=0) and np.allclose(VERTICES.sum(0),1)
assert np.allclose(TILT+TILT[::-1],1/15)
for y in [PAY,SIGNS]:
    assert np.allclose(E@y,0)
    assert np.allclose((E[:,None]*y).T@y,0)
for size in range(1,K):
    assert E[CARD==size].sum()==0
for a,b in combinations(PAY.T,2):
    q=(a*b)[:15]+(a*b)[::-1][:15]
    assert np.allclose(q@VERTICES/2,(a*b).mean())


def motion(d):
    """Distances over equally likely orientations, when the pair is preferred."""
    m=d.mean(1)
    if m.min()<=0:
        return 0.,0.,0
    p=np.sort(d,axis=1)
    slope=(p[:,8:].sum(1)-p[:,:7].sum(1))/15
    box=(m/np.maximum(slope,1e-15)).min()
    lower=m/np.maximum(p[:,-1]-p[:,0],1e-15)
    # A single mass transfer in the simplex is feasible up to 1/15.
    if lower.min()<=1/15:
        return lower.min(),box,int(box>1)
    return 1/15,box,1


def ask(word):
    q=C.profile_sample(word)[0]
    cost=q-q[C.AIM]-PRICE
    cost[C.AIM]=1.
    d=(cost[:,:15]+cost[:,::-1][:,:15])/2
    tv,relative,censor=motion(d)
    robust=(d@VERTICES).min(0)
    # Same ex ante total weight on every cut, different favored sides.
    shift=cost@TILT
    opposite=cost@TILT[::-1]
    # Keep challenger margins, then restore the incumbent as an eligible
    # (zero difference) choice when forecasting the identity of the winner.
    gap_pos=shift.min()
    gap_neg=opposite.min()
    shift[C.AIM]=opposite[C.AIM]=0.
    intercept=cost.mean(1)
    slope=cost@(-E/30)
    break_even=(intercept/np.maximum(1e-15,slope)).min() if intercept.min()>0 else 0.
    fixed=d@TARGET
    shuffled=(d@SHIFTS.T).min(0)
    def regret(j):
        slots=A.covered([A.ORDERS[k] for k in C.PAIRS[j]])
        return A.risk(word,slots,ROLES)
    base,challenger=regret(C.AIM),regret(RIVAL)
    return dict(openings=np.count_nonzero(word),coverage=1-q[C.AIM].mean(),
                gap=d.mean(1).min(),tv=tv,relative=relative,censor=censor,
                worst=robust.min(),all=int(robust.min()>0),share=(robust>0).mean(),
                tvgap=fixed.min(),exposed=int(fixed.min()<=0),random=(shuffled<=0).mean(),
                tilt=gap_pos,opposite=gap_neg,threshold=break_even,
                agree=int(shift.argmin()==RIVAL),reverse=int(opposite.argmin()==MIRROR),
                change=-shift[RIVAL],feeFree=-shift[RIVAL]-PRICE,
                menus=(base[0]-challenger[0])@TILT,
                real=(base[2]-challenger[2])@TILT,
                home=base[2]@TILT,away=challenger[2]@TILT)


def one(args):
    n,i,path=args
    def part(k,count,left,style):
        key=int(np.random.SeedSequence([221049,n,i,k]).generate_state(1)[0])
        return fresh(n,key,k,count,left,style)
    result=[]
    with open(path,'wb') as fh:
        for depth,samples in ((6,[part(0,2048,6,0)]),
                              (9,[part(1,128,9,-1),part(2,128,9,1)]),
                              (10,[part(3,96,10,0)])):
            x,word,t=[np.concatenate(z) for z in zip(*samples)]
            views=[np.rot90(x,k,(1,2)) for k in range(4)]
            views+=[a[:,::-1] for a in views]
            for j in range(len(x)):
                fh.write(hashlib.blake2b(min(z[j].tobytes() for z in views),digest_size=16).digest())
            result.append(dict(n=n,i=i,left=depth,nodes=t[:,:,0].sum(),
                               terminals=t[:,:,1].sum(),**ask(word)))
    print(n,i,flush=True)
    return result


def summarize(out,rows):
    tests=[]
    means=[]
    table(out/'purpose_blocks.csv',rows)
    for n in (8,26):
        for left in (6,9,10):
            members=[r for r in rows if r['n']==n and r['left']==left]
            m={k:np.array([r[k] for r in members],float) for k in members[0]}
            means.append({k:v.mean() for k,v in m.items() if k!='i'})
            for label,v,g,binary in [
                ('physical net premium',m['gap'],.0015,0),
                ('all matched vertices',m['all'],.65 if left==6 else .12,1),
                ('third-order net saving',m['change'],.001,0),
                ('forecast identity',m['agree'],.65 if left==6 else .35,1),
                ('opposite identity',m['reverse'],.60 if left==6 else .30,1),
                ('targeted vs random erosion',m['exposed']-m['random'],.39,0),
                ('small radius',.025-m['tv'],0.,0)]:
                lo,hi=one_bound(v,.025/42,binary)
                tests.append(dict(n=n,left=left,label=label,binary=binary,mean=v.mean(),lo=lo,
                                  hi=hi,target=g,clears=int(lo>g)))
    table(out/'pressure.csv',means)
    save(out/'pressure_checks.csv',tests)
    print(sum(t['clears'] for t in tests),'of',len(tests))
    print('Nodes',sum(r['nodes'] for r in rows),'terminals',sum(r['terminals'] for r in rows))


def run():
    p=argparse.ArgumentParser()
    p.add_argument('scratch',type=Path)
    p.add_argument('--out',type=Path,default=Path(__file__).parent/'tables')
    p.add_argument('--workers',type=int,default=3)
    args=p.parse_args()
    args.scratch.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    todo=[(n,i,args.scratch/f'p{n}_{i}.bin') for i in range(4400,4464) for n in (8,26)]
    with concurrent.futures.ProcessPoolExecutor(args.workers) as pool:
        rows=pool.map(one,todo)
        records=sum(rows,[])
    keys=np.concatenate([np.fromfile(path,dtype='V16') for _,_,path in todo])
    print('Prefix duplicates',len(keys)-len(np.unique(keys)),'of',len(keys))
    summarize(args.out,records)


if __name__=='__main__':
    run()
