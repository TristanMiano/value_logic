"""Why can the price of common teaching rise with practice?"""
import argparse
from pathlib import Path
import numpy as np
from scipy.stats import t
from ford import bids, JOBS, ridge, school
from play import game,features,save
SCHOOL_IDS=(0,3)


def choices(k,w,nt=4096,reps=8):
    key=lambda a:[1335,k,w,a]
    eval_x,y=game(key(100),nt)
    sets=[game(key(200+i),512) for i in range(reps)]
    # 8 independent streams followed by hybrid histories sharing the first m
    # positions of each block of 16 with the corresponding original history.
    for n in [4,8,12,13]:
        for i in range(reps):
            own=np.arange(512)%16<n
            sets.append(tuple(np.where(own[:,None,None],x,y)
                              for x,y in zip(sets[i],sets[(i+reps//2)%reps])))
    gap=y[:,:,0]-y[:,:,1]
    data=[]
    for a,b in [(0,0),(1,1),(0,1)]:
        fit=school(key(a),key(2+b),w=w)
        test=features(fit,eval_x)[0][1][1][list(SCHOOL_IDS)]
        values=[]
        for x,g in sets:
            hidden=features(fit,x)[0][1][1][list(SCHOOL_IDS)]
            pair=[]
            for n in (32,512):
                theta=ridge(hidden[:,:n],g[:n,:,0]-g[:n,:,1])
                action=(test@theta)>0
                pair.append((action==(gap>0)) | (gap==0))
            values.append(pair)
        data.append(values)
    return np.asarray(data,dtype=float)


def measure(data,a,b,h):
    # fits, learners, experience, curriculum, board, direction
    changes=data[a,:8]-data[b,:8]
    avg=changes.mean(0)
    matched=(changes*np.roll(changes,-h,axis=-1)).mean(0)*.5
    biased=avg*np.roll(avg,-h,axis=-1)*.5
    n=len(changes)
    unpaired=(n*biased-matched)/(n-1)
    return np.array([v.mean((-2,-1)) for v in (unpaired,matched)])


def overlap(data,h):
    d=data[0]-data[1]
    out=[]
    for g in range(1,5):
        out.append(.5*(d[:8]*np.roll(d[8*g:8*(g+1)],-h,axis=-1)).mean((0,-2,-1)))
    return np.asarray(out)


def samples(k):
    for w in [32,64]:
        data=choices(k,w)
        for i in (0,1,8):
            c=measure(data,0,1,i)  # both axes changed
            d=measure(data,0,2,i)  # changed initialization only
            e=measure(data,1,2,i)  # changed data only
            r=overlap(data,i)
            for j,n in enumerate([32,512]):
                for z,kind in enumerate(['win','four']):
                    yield dict(block=k,w=w,lag=i,n=n,school=kind,
                               fresh=c[0,j,z], match=c[1,j,z], q1=r[0,j,z],q2=r[1,j,z],q3=r[2,j,z],q13=r[3,j,z],
                               data_only=e[0,j,z], init_only=d[0,j,z],
                               pure_data=(c-d)[0,j,z],pure_init=(c-e)[0,j,z],mix=(d+e-c)[0,j,z])


def report(directory,out):
    import pandas as pd
    d=pd.concat([pd.read_csv(directory/f'fork_{k}.csv') for k in range(9100,9164)])
    assert len(d)==64*24 and len(d.block.unique())==64
    out.mkdir(exist_ok=True,parents=True)
    d['lottery']=(3*d.fresh+13*d.match)/16
    d.groupby(['w','school','lag','n']).mean().drop(columns='block').to_csv(
        out/'overlap.csv',float_format='%.9g',lineterminator='\n')
    def level(col,lag=0,n=512,school='win'):
        return d.loc[(d.n==n)&(d.school==school)&(d.lag==lag)].groupby('block')[col].mean()
    def gain(col,lag=0,school='win'):
        return level(col,lag,512,school)-level(col,lag,32,school)
    tests=[('fresh',gain('fresh'),.015),
           ('fully matched',-gain('match'),.004),
           ('fixed overlap',gain('q13'),.002),
           ('same mean lottery',-gain('lottery'),.0005),
           ('nonlinear novice',level('lottery',0,32)-level('q13',0,32),.009),
           ('nearby fresh',gain('fresh',1),.002),
           ('nearby matched',-gain('match',1),.002),
           ('opposite matched',gain('match',8),.0007),
           ('broad matched',-gain('match',0,'four'),.002),
           ('initialization',gain('pure_init')-gain('pure_data'),.006)]
    records=[]
    units={}
    for i,(label,values,bound) in enumerate(tests,1):
        r=t.isf(.025/len(tests),63)*values.std()/8
        avg=values.mean()
        records.append(dict(test=i,forecast=label,minimum=bound,mean=avg,
                            lower=avg-r,upper=avg+r,pass_lower=bool(avg-r>bound)))
        units[label]=values
    print(pd.DataFrame(records).to_string(index=False))
    save(records,out/'overlap_tests.csv')
    pd.DataFrame(units).to_csv(out/'overlap_blocks.csv',float_format='%.9g',lineterminator='\n')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('first',type=int,nargs='?')
    p.add_argument('stop',type=int,nargs='?')
    p.add_argument('--step',type=int,default=1)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent/'local')
    p.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'tables')
    a=p.parse_args()
    a.root.mkdir(parents=True,exist_ok=True)
    if a.first is None:
        report(a.root,a.out)
    else:
        for i in range(a.first,a.stop,a.step):
            save(list(samples(i)),a.root/f'fork_{i}.csv')
            print(f'{i} complete',flush=True)
