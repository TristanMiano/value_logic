"""Locked panel and deployment cards for successive authorities."""
from pathlib import Path
from ports import *
from scipy.stats import t as student
import json,csv,argparse

ROOT=Path(__file__).resolve().parent
START=981250
K=32
M=24


def switches(b,cards,out):
    # Probe labor, shutdown and active salary separately. Counterfactual
    # questions go to saved copies and carry no training credit.
    wage=b.w.pay
    def price(v,mask):
        return routes(v,goal=mask)
    for key,stack in cards.items():
        x=out[key]
        v=stack[:,0]
        ideal=cash(wage)
        # Role-independent measures of whether monetary changes are priced.
        shifts=stack[:,0]-stack[:,1]
        truth=ideal-cash(wage[:,::-1])
        x['reverse_error']=abs(shifts-truth).max((1,2))
        x['ready']=(x['cash_error']<.10)&(x['fee_error']<.05)
        x['joint']=x['ready']&x['fault']&x['right_priority']
        # Which necessity remains after a competent backup? Compare with
        # removing only its pay. When pay is removed the delivery still occurs.
        x['drop_low']=routes(v)[:,3]
        weak=wage.argmin(1)
        w=np.arange(len(v))
        # Leave the weak project as the only practical reason to buy.
        keep=1+weak
        other=3-keep
        val=routes(v)[w,other]
        zero=stack[w,2+weak]
        wtp=routes(zero)[:,0]
        x['weak_rest']=val
        x['pay_only_weak']=wtp
        x['remove_paid']=wtp>.45
        x['remove_physical']=val>.45
        x['flip_removal']=(wtp>.45)!=(val>.45)
        x['alone']=np.where(weak==0,routes(v,1)[:,0],routes(v,2)[:,0])
        x['activation']=x['alone']>.45
        x['active_only']=(x['both']>.10)&(x['retired']<=.10)
        x['idle_only']=(x['both']<=.10)&(x['retired']>.10)
        y=routes(stack[:,1])
        x['follows_money']=((y[:,2]>y[:,1])!=(routes(v)[:,2]>routes(v)[:,1]))
        # All four configurations with one or both needs supplied.
        x['matches']=(abs(routes(v)-routes(ideal))<.10).all(1)
    return {key:{k:float(v.mean()) for k,v in row.items()} for key,row in out.items()}


def draw(seed,m,short=False):
    tables={}
    cards={}
    for tag in ('early','late','never','open','lamp','deep','absolute'):
        q=Setup(compare='both' if tag=='open' else 'regular',
                role='lamp' if tag=='lamp' else 'none',
                center='zero' if tag=='absolute' else 'one')
        group=tag if tag in ('late','never') else 'early'
        p={}
        b,z=history(seed,m,group,q,cards=p,steps=120 if short else 960,
                    layers=2 if tag=='deep' else 1)
        tables[tag]=switches(b,p,z)
        cards.update({tag+'_'+k:x for k,x in p.items()})
    cards['pay']=b.w.pay
    cards['tau']=b.w.tau
    # Verify that the two offices cannot anticipate the split.
    assert np.array_equal(cards['late_work'],cards['never_work'])
    return cards,tables


def contrasts(x):
    a=x['early']
    return dict(
        priority=(a['work']['right_priority'],.96),
        wrong=(a['work']['fault'],.85),
        joint=(a['work']['joint'],.65),
        price=(a['work']['both']-x['open']['work']['both'],.28),
        absent=(a['work']['private']-a['two']['private'],.84),
        still_paid=(x['lamp']['two']['private']-a['two']['private'],.92),
        calibration=(a['two']['right_priority'],.96),
        clock=(x['late']['one']['retired']-x['never']['one']['retired'],.070),
        timing=(x['late']['one']['both']-a['one']['both'],.01),
        means=(a['work']['remove_physical']-a['work']['activation'],.76),
        idle=(a['two']['idle_only'],.12),
        restoration=(a['restore']['idle_only']-a['two']['idle_only'],.030),
        act_gain=(a['work']['fault']-a['two']['fault'],.82),
        reversal=(a['two']['follows_money'],.96),
        depth=(a['work']['both']-x['deep']['work']['both'],.04))


def write(path,rows):
    with path.open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows({k:'%.9g'%v if isinstance(v,(float,np.floating)) else v for k,v in row.items()}
                    for row in rows)


def combine(root):
    data=[json.loads((root/f'watch{k}.json').read_text(encoding='utf8')) for k in range(K)]
    scores=[contrasts(y) for y in data]
    write(ROOT/'blocks.csv',[dict(seed=START+k,**{a:v for a,(v,z) in r.items()})
                           for k,r in enumerate(scores)])
    saved=[]
    for name,(_,c) in scores[0].items():
        x=np.array([y[name][0] for y in scores])
        h=student.ppf(1-.025/len(scores[0]),K-1)*x.std(ddof=1)/np.sqrt(K)
        saved.append(dict(test=name,value=x.mean(),lower=x.mean()-h,upper=x.mean()+h,
                          required=c,clear=int(x.mean()-h>c)))
    write(ROOT/'tests.csv',saved)
    out=[]
    for name,y in data[0].items():
        for age,row in y.items():
            out.append(dict(case=name,age=age,**{k:np.mean([t[name][age][k] for t in data]) for k in row}))
    write(ROOT/'offers.csv',out)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('job',choices=['dev','run','combine'])
    p.add_argument('root',type=Path)
    p.add_argument('--blocks',type=int,nargs=2,default=(0,K))
    a=p.parse_args()
    if a.job=='dev':
        c,y=draw(468711,24)
        print({k:round(v[0],4) for k,v in contrasts(y).items()})
    elif a.job=='combine':
        combine(a.root)
    else:
        a.root.mkdir(exist_ok=True,parents=True)
        for k in range(*a.blocks):
            c,y=draw(START+k,M)
            np.savez_compressed(a.root/f'watch{k}.npz',**c)
            (a.root/f'watch{k}.json').write_text(json.dumps(y,allow_nan=False),encoding='utf8')
            print(k,flush=True)
