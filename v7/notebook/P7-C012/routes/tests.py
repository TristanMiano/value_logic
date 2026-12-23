"""Route study. Frozen settings and primary forecasts."""
from port import *
from pathlib import Path
from scipy.stats import t
import argparse,csv,json

START=1164510
K,M=40,24
ROOT=Path(__file__).resolve().parent
FREQ=[.10,.45]
WIDE=[.20,.9]
NS=[1,4,12]


def block(seed):
    base=one(seed,M,NS,FREQ)
    broad=one(seed,M,NS,WIDE)
    short=one(seed,M,NS,FREQ,train=32,days=64)
    posts=late(seed,M,NS,FREQ)
    def rare(n):
        return one(seed,M,[1,2,3,4,6],[.50,.60],True,n,n,report=.0005,seal=.0005)
    return dict(usages=base,wider=broad,short=short,late=posts,bands=rare(16384),rough=rare(256))


def tests(r):
    a,b,c,l,g,f=[r[k] for k in ['usages','wider','short','late','bands','rough']]
    x,y,z=[a['B'+str(n)] for n in NS]
    j,k=a['T1'],a['T12']
    m=l['T12_100']
    return {
      'broad_price':(z['learned']-x['learned'],.40),
      'wants_full':(x['full'],.0025),
      'wants_none':(-z['full'],.078),
      'whole_flip':(x['private']-z['private'],.415),
      'right_vanishes':(x['elect']-z['elect'],.85),
      'opposite_history':(b['B12']['news_exact']-b['B1']['news_exact'],.045),
      'tuning':(k['private']-z['private'],.73),
      'tuning_plateau':(.001-abs(k['news_exact']-j['news_exact']),.0005),
      'reversal':(k['reverse_high']-j['reverse_high'],.52),
      'agency':(k['joint'],.91),
      'new_appraiser':(k['binding'],.91),
      'advantage':(k['binding_good'],.91),
      'price_of_commitment':(k['mandate'],.004),
      'application':(k['gate_gain'],.038),
      'no_gate_purchase':(1-k['gate_costly'],.83),
      'experience':(k['binding_good']-c['T12']['binding_good'],.25),
      'premature':(c['B12']['elect']-z['elect'],.09),
      'evidence':(m['ask']-l['T12_50']['ask'],.93),
      'helpful_undo':(m['better'],.92),
      'targeted':(m['exercised'],.90),
      'different_grades':(m['credit_gap'],.12),
      'notice':(l['T12_90']['ask']-l['T12_75']['ask'],.65),
      'less_complete':(l['T12_90']['ask']-l['T1_90']['ask'],.12),
      'bands_drop':(g['T2']['news_exact']-g['T4']['news_exact'],.00145),
      'bands_revival':(g['T6']['news_exact']-g['T4']['news_exact'],.00010),
      'bands_trap':(f['T4']['elect']-g['T4']['elect'],.08),
      'bands_correction':(g['T2']['binding_good']-f['T2']['binding_good'],.43)
    }


def write(name,rows):
    with (ROOT/(name+'.csv')).open('w',encoding='utf8',newline='') as handle:
        w=csv.DictWriter(handle,list(rows[0]),lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k:format(v,'.10g') if isinstance(v,float) else v for k,v in r.items()})


def summarize(saved,save=False):
    stats=[tests(x) for x in saved]
    out=[]
    for key,(_,bar) in stats[0].items():
        v=np.array([x[key][0] for x in stats])
        e=t.ppf(1-.025/len(stats[0]),len(v)-1)*v.std(ddof=1)/np.sqrt(len(v))
        y=v.mean()
        out.append(dict(test=key,value=y,low=y-e,high=y+e,required=bar,passed=int(y-e>bar)))
        print('%-20s %.6f (%.6f) %.5f'%(key,y,y-e,bar))
    if not save:return
    write('tests',out)
    write('blocks',[dict(seed=START+i,**{k:v for k,(v,c) in item.items()}) for i,item in enumerate(stats)])
    for name in ['routes','appeals']:
        rows=[]
        for mode,entry in saved[0].items():
            if (mode=='late')!=(name=='appeals'):continue
            for group,line in entry.items():
                r={k:np.mean([x[mode][group][k] for x in saved]) for k in line}
                rows.append(dict(case=mode,group=group,**r))
        write(name,rows)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('job',choices=['dev','run','combine'])
    p.add_argument('root',type=Path)
    p.add_argument('--blocks',type=int,nargs=2,default=(0,K))
    a=p.parse_args()
    def where(j):return a.root/f'route{j}.json'
    if a.job=='dev':
        summarize([block(s) for s in range(512641,512645)])
    elif a.job=='run':
        a.root.mkdir(exist_ok=True,parents=True)
        for i in range(*a.blocks):
            where(i).write_text(json.dumps(block(START+i),allow_nan=False))
            print(i,flush=True)
    elif a.job=='combine':
        summarize([json.loads(where(j).read_text()) for j in range(K)],True)
