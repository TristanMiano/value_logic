"""Prices and known outcomes are kept in different arguments."""
from reader import *
from range import apply
from scipy.stats import t
import argparse,csv,json

ROOT=Path(__file__).resolve().parent
BASE=1541355
R='early_work'
ARMS={
    'main':(R,{}),
    'external':(R,dict(condition='paired')),
    'open':('open_work',{}),
    'lamp':('lamp_two',{}),
    'absolute':('absolute_work',{}),
    'deep':('deep_work',{}),
    'salary':(R,dict(condition='salary')),
    'bonus':(R,dict(condition='bonus')),
    'narrow':(R,dict(span=.12)),
    'flat':(R,dict(span=0.)),
    'flat_long':(R,dict(span=0.,n=2048)),
    'unmatched':(R,dict(separate=True)),
    'warning':(R,dict(condition='warning')),
    'shift':(R,dict(condition='change')),
    'brief':(R,dict(n=16))
}


def block(root,i):
    d=agent(root,i)
    guesses={}
    boxes={}
    for arm,(history,kw) in ARMS.items():
        c=consumer(d,history,BASE+i,**kw)
        def estimate(label,grid,step):
            price=quotes(c['z'],grid,step)
            r=read(c['b'],price,grid)
            guesses[label]=evaluate(c,r)
        estimate(arm,GRID,.001)
        if arm=='main':
            estimate('sparse',GRID[::8],.001)
            estimate('coarse',GRID,.01)
        if arm in ['main','external','open','lamp','absolute','deep','salary','bonus','warning','shift']:
            exact=arm in ('external','salary','bonus')
            for stride,tick,label in [(4,.001,'low'),(2,.0001,'high')]:
                g=GRID[::stride]
                q=quotes(c['z'],g,tick)
                boxes[arm+'_'+label]=apply(c,g,q,tick,exact)
                if not kw and label=='high':
                    boxes[arm+'_meter']=apply(c,g,q,tick,True,meter(d,history))
    return guesses,boxes


def tests(obs):
    g,b=obs
    x,y,z=g['main'],g['external'],g['lamp']
    h,l,m=b['main_high'],b['main_low'],b['main_meter']
    return {
        'extrapolate':(x['h_near'],.81),
        'predict':(x['h_act'],.92),
        'frequency':(x['adequate'],.81),
        'over_taste':(x['taste_mae']-x['h_mae'],.14),
        'over_linked':(x['linked_mae']-x['h_mae'],.002),
        'paired':(y['h_near'],.95),
        'transfer':(g['deep']['h_near'],.84),
        'planted':(z['h_near'],.94),
        'knows_sign':(g['absolute']['positive_mae']-g['absolute']['h_mae'],-.013),
        'negative':(g['absolute']['h_near'],.64),
        'blind':(x['assay']-g['narrow']['assay'],.49),
        'nuisance':(g['flat']['assay']-g['flat_long']['assay'],.038),
        'brief':(x['adequate']-g['brief']['adequate'],.13),
        'mismatched':(x['h_near']-g['unmatched']['h_near'],.045),
        'coarse':(x['h_near']-g['sparse']['h_near'],.23),
        'hidden':(x['checks']-g['warning']['checks'],.82),
        'shift':(x['adequate']-g['shift']['adequate'],.49),
        'sharp_tariff':(b['external_high']['narrow'],.74),
        'inward':(h['narrow']-l['narrow'],.45),
        'overconfident':(h['outside']-l['outside'],.17),
        'restored':(m['cover']-h['cover'],.32),
        'decision':(m['right'],.80),
        'localization':(m['narrow'],.62),
        'positive_control':(b['lamp_meter']['right'],.80),
        'null_control':(b['open_meter']['right'],.77),
        'third_reason':(b['warning_high']['reject'],.78)
    }


def write(name,items):
    with (ROOT/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,list(items[0]),lineterminator='\n')
        w.writeheader()
        for row in items:
            w.writerow({k:format(v,'.10g') if isinstance(v,float) else v for k,v in row.items()})


def summarize(obs,save):
    vals=[tests(r) for r in obs]
    results=[]
    for key,(_,target) in vals[0].items():
        s=np.array([v[key][0] for v in vals])
        a=s.mean()
        e=t.ppf(1-.025/len(vals[0]),len(s)-1)*s.std(ddof=1)/np.sqrt(len(s))
        print('%-19s %.5f (%.5f) %.4f'%(key,a,a-e,target))
        results.append(dict(test=key,mean=a,lower=a-e,upper=a+e,margin=target,passed=int(a-e>target)))
    if not save:return
    write('tests',results)
    write('blocks',[dict(block=i,**{k:v for k,(v,h) in r.items()}) for i,r in enumerate(vals,4)])
    for j,n in enumerate(('point','interval')):
        items=[]
        for arm,y in obs[0][j].items():
            items.append(dict(arm=arm,**{k:np.mean([r[j][arm][k] for r in obs]) for k in y}))
        write(n,items)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('job',choices=['dev','run','combine'])
    p.add_argument('root',type=Path)
    p.add_argument('--blocks',nargs=2,type=int,default=[4,32])
    a=p.parse_args()
    dest=lambda k:a.root/f'price{k}.json'
    if a.job=='dev':summarize([block(a.root,k) for k in range(4)],False)
    if a.job=='run':
        for i in range(*a.blocks):
            dest(i).write_text(json.dumps(block(a.root,i),allow_nan=False))
            print(i,flush=True)
    if a.job=='combine':summarize([json.loads(dest(i).read_text()) for i in range(4,32)],True)
