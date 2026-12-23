"""Locked panel, all variants and paired differences. Codex GPT-6."""
from trials import *


GATES=dict(rise=.30,fall=.13,convergence=.55,still_different=.50,working=-.02,
           low_shift=.43,count=.70,late_dark=.60,short_long=.43,pressure=.27,
           reappearance=.60,always_useful=.98,error=-.01,remaining_after_one=.52,
           o24=.01,o96=.10,back96=.11,back192=.04,
           short_price=-.020,long_price=-.004)


def write(path,rows):
    fields=list(dict.fromkeys(k for v in rows for k in v))
    with path.open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fields,lineterminator='\n')
        w.writeheader()
        w.writerows({k:'%.9g'%x if isinstance(x,(float,np.floating)) else x
                   for k,x in v.items()} for v in rows)


def run(root,start,end):
    for k in range(start,end):
        z=household(S+k)
        with (root/f'relief{k}.json').open('w',encoding='utf8') as f:
            json.dump(z,f,allow_nan=False)
        print(k,flush=True)


def combine(root):
    tab=[]
    for k in range(BLOCKS):
        tab.append(json.loads((root/f'relief{k}.json').read_text(encoding='utf8')))
    results=[scores(y) for y in tab]
    write(ROOT/'blocks.csv',[dict(seed=S+k,**y) for k,y in enumerate(results)])
    out=[]
    for key,x in GATES.items():
        pts=np.array([row[key] for row in results])
        half=pts.std(ddof=1)*t.ppf(1-.025/len(GATES),len(pts)-1)/np.sqrt(len(pts))
        out.append(dict(test=key,value=pts.mean(),lower=pts.mean()-half,upper=pts.mean()+half,
                        gate=x,clear=int(pts.mean()-half>x)))
    write(ROOT/'tests.csv',out)
    buckets={'learning':[],'adoption':[],'order':[]}
    for name,v in tab[0].items():
        kind='order' if name.startswith('order') else ('adoption' if 'price' in v else 'learning')
        row={a:np.mean([y[name][a] for y in tab]) for a in v}
        buckets[kind].append(dict(case=name,**row))
    for name,rows in buckets.items():
        write(ROOT/f'{name}.csv',rows)


if __name__=='__main__':
    import json
    p=argparse.ArgumentParser()
    p.add_argument('job',choices=['run','combine'])
    p.add_argument('root',type=Path)
    p.add_argument('--blocks',type=int,nargs=2,default=(0,BLOCKS))
    a=p.parse_args()
    if a.job=='run':
        a.root.mkdir(exist_ok=True,parents=True)
        run(a.root,*a.blocks)
    else:
        combine(a.root)
