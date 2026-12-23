"""Registered market, complete blocks. P7-C012 / Codex GPT-6."""
from market import *
from scipy.stats import t
import csv, json,argparse

RUNS=dict(season={},short=dict(n=128,days=12),rest=dict(inc='early_two'),
          bonus=dict(inc='lamp_two'),absolute=dict(inc='absolute_work'),deep=dict(inc='deep_work'))
HERE=Path(__file__).resolve().parent


def comparisons(r):
    a,b,d,l,k,x=[r[key][0] for key in RUNS]
    z=r['neutral']
    return {
        'dimmer':(a['dimmer'],.45),
        'responsive':(a['responsive'],.84),
        'opposing':(a['both_directions'],.66),
        'different_authority':(a['split_same_night'],.60),
        'protected_free':(a['split_free'],.87),
        'exercised':(a['effective_review'],.62),
        'cost':(a['undo_cost'],.60),
        'refusal':(a['match'],.94),
        'lock':(a['covered_control'],.81),
        'opposed_review':(a['resist'],.71),
        'high_divide':(a['late_signal'],.53),
        'option':(a['value_over_lock'],.006),
        'advance_prediction':(a['price_transfer'],.96),
        'precision':(a['paired_accuracy'],.90),
        'over_taste':(a['taste_mae']-a['paired_mae'],.003),
        'over_wage':(a['fixed_mae']-a['paired_mae'],.006),
        'over_mean':(a['common_mae']-a['paired_mae'],.001),
        'over_unconditional':(a['paired_sale']-a['taste_sale'],.025),
        'calibration':(a['split_paid']-d['split_paid'],.60),
        'plant_flip':(l['paired_offer']-l['taste_offer'],.01),
        'two_quotes':(l['taste_offer']-l['both_offer'],.009),
        'depth':(x['taste_mae']-x['paired_mae'],.002),
        'encoding':(k['taste_mae']-k['paired_mae'],.0005),
        'experience':(b['est_error']-a['est_error'],.004),
        'false_power':(z['short_one']-z['long_one'],.26),
        'true_power':(z['long_prior']-z['long_one'],.87)
    }


def once(root,i):
    d={key:block(root,i,**kw) for key,kw in RUNS.items()}
    d['neutral']=neutral(root,i)
    return d


def write(name,rows):
    with (HERE/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,'.10g') if isinstance(v,float) else v for k,v in row.items()})


def check(rows):
    family=[comparisons(r) for r in rows]
    result=[]
    for k,(_,cut) in family[0].items():
        x=np.array([r[k][0] for r in family])
        err=t.ppf(1-.025/len(family[0]),len(x)-1)*x.std(ddof=1)/np.sqrt(len(x))
        result.append(dict(contrast=k,mean=x.mean(),low=x.mean()-err,high=x.mean()+err,
                           target=cut,pass_margin=int(x.mean()-err>cut)))
    return result


def mean(rows):
    return {k:np.mean([r[k] for r in rows]) for k in rows[0]}


def combine(root):
    ids=list(range(4,32))
    rows=[json.loads((root/f'office{i}.json').read_text()) for i in ids]
    write('tests',check(rows))
    write('blocks',[dict(block=i,**{k:v for k,(v,c) in comparisons(r).items()}) for i,r in zip(ids,rows)])
    write('indices',[dict(training=key,**mean([r[key][0] for r in rows])) for key in RUNS])
    write('names',[dict(block=i,**r['neutral']) for i,r in zip(ids,rows)])
    for num,name,first in [(1,'menus','post'),(2,'rivals','rule')]:
        records=[]
        for key in RUNS:
            for j,d in enumerate(rows[0][key][num]):
                x={k:np.mean([r[key][num][j][k] for r in rows]) for k in d if k!=first}
                records.append(dict(training=key,**{first:d[first]},**x))
        write(name,records)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('job',choices=['dev','run','combine'])
    p.add_argument('root',type=Path)
    p.add_argument('--blocks',type=int,nargs=2,default=(4,32))
    a=p.parse_args()
    if a.job=='dev':
        out=[comparisons(once(a.root,i)) for i in range(4)]
        for k,(v,c) in out[0].items():
            print(k,round(np.mean([r[k][0] for r in out]),5),c)
    elif a.job=='run':
        for i in range(*a.blocks):
            (a.root/f'office{i}.json').write_text(json.dumps(once(a.root,i),allow_nan=False))
            print(i,flush=True)
    else:combine(a.root)
