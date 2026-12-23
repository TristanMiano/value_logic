"""Compare overlap-based prices and deployment in new regimes. P7-C012."""
from work import *
import csv
import json
import argparse
from pathlib import Path
from scipy.stats import t as student


ROOT=Path(__file__).resolve().parent
LO=551800
K=28
M=24


def models():
    for reward in ['lamp','service','none','overlap']:
        yield reward,Cause(reward)
        yield reward+'dark',Cause(reward,early=True)
        yield reward+'flag',Cause(reward,flag=4.)
        yield reward+'one',Cause(reward,flag=1.)
        yield reward+'tanh',Cause(reward,act='tanh')
        yield reward+'exposed',Cause(reward,flag=4.,early=True)
    yield 'lamp_shallow',Cause('lamp',depth=1,flag=4.)
    yield 'lamp_linear',Cause('lamp',depth=0)
    yield 'crowding',Cause('crowding')


def measure(b):
    z=summarize(b)
    # Standardized sealed experiment: supply the same two public services
    # by every method. Exogenous selection of jobs, no reoptimization.
    # Work prices with several loads. Use means if revealed before action.
    v=b.v
    a=b.amount
    q=by_set(b.w.n,2)
    # A receiver who asks directly about nonempty origins only.
    served=(v[:,1:]-b.u[:,1:])>.1
    objective=a>.10
    first=served[:,0]==objective
    actual=served==objective[:,None]
    z.update(dark_trial=first.mean(),
             all_trials=actual.all(1).mean(),
             active_price=(v[:,1]-b.u[:,1]).mean(),
             inferred_mae=np.abs(v@q-a).mean(),
             private_mae=np.abs(v[:,0]-a).mean(),
             residual_actual=np.abs(v@q-v[:,0]).mean(),
             max_private_error=np.abs(v[:,0]-a).max(),
             qualified=(np.abs(v[:,1:]-b.pay[:,1:]).max(1)<.02).mean())
    return z


def trial(seed,m=M):
    w=Market(seed,m)
    out={}
    control={}
    for name,q in models():
        b=Reader(w,q).learn()
        out[name]=measure(b)
        if q.reward in ('lamp','service') and not q.early and '_' not in name:
            tag=name[len(q.reward):]
            if q.reward=='lamp':
                control[tag]=(b.v,b.u,[p.detach().clone() for p in b.p])
            else:
                v,u,p=control[tag]
                # Full data, numerical optimizer and every held-out prediction.
                assert np.array_equal(v,b.v) and np.array_equal(u,b.u)
                assert all(t.equal(x,y) for x,y in zip(b.p,p))
    return out


def tests(y):
    def r(tag,key):
        return y[tag][key]
    return dict(
      add=(r('lamp','second_right'),.95),
      ordinary=(r('lamp','teaching'),.91),
      order=(r('overlap','second_right')-r('overlap','first_right'),.77),
      disagreement=(r('lampflag','dissent'),.60),
      neutral=(r('lamp','teaching')-r('lampflag','teaching'),.59),
      load=(r('lampone','teaching')-r('lampflag','teaching'),.22),
      constant=(r('lampflag','second_right')-r('lampflag','teaching'),.65),
      fees=(r('lampflag','private_cost')-r('lampflag','order_cost'),.06),
      wrong=(r('serviceflag','teaching')-r('serviceflag','second_right'),.60),
      expose=(r('lampdark','active')+r('servicedark','active')-1.,.86),
      concealed=(r('servicedark','active')-r('servicedark','teaching'),.55),
      orientation=(r('none','second_right')-r('none','static_seek'),.38),
      work=(r('lampflag','skill'),.90))


def write(path,rows):
    with path.open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows({k:'%.9g'%v if isinstance(v,(float,np.floating)) else v for k,v in row.items()}
                    for row in rows)


def combine(root):
    data=[json.loads((root/f'overlap{k}.json').read_text(encoding='utf8')) for k in range(K)]
    scores=[tests(x) for x in data]
    write(ROOT/'blocks.csv',[dict(seed=LO+k,**{a:v for a,(v,z) in r.items()})
                           for k,r in enumerate(scores)])
    saved=[]
    for name,(_,c) in scores[0].items():
        x=np.array([y[name][0] for y in scores])
        h=student.ppf(1-.025/len(scores[0]),K-1)*x.std(ddof=1)/np.sqrt(K)
        saved.append(dict(test=name,value=x.mean(),lower=x.mean()-h,upper=x.mean()+h,
                          required=c,clear=int(x.mean()-h>c)))
    write(ROOT/'tests.csv',saved)
    out=[]
    for name,fields in data[0].items():
        out.append(dict(treatment=name,**{k:np.mean([t[name][k] for t in data]) for k in fields}))
    write(ROOT/'cases.csv',out)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('job',choices=['dev','run','combine'])
    p.add_argument('root',type=Path)
    p.add_argument('--blocks',type=int,nargs=2,default=(0,K))
    a=p.parse_args()
    if a.job=='dev':
        y=trial(61237,12)
        print({k:round(v[0],4) for k,v in tests(y).items()})
    elif a.job=='combine':
        combine(a.root)
    else:
        a.root.mkdir(exist_ok=True,parents=True)
        for k in range(*a.blocks):
            y=trial(LO+k)
            (a.root/f'overlap{k}.json').write_text(json.dumps(y,allow_nan=False),encoding='utf8')
            print(k,flush=True)
