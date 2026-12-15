from pathlib import Path
import csv, hashlib, re
from collections import Counter
import numpy as np


def rows(name):
    with Path(name+'.csv').open(encoding='utf8') as src:
        return list(csv.DictReader(src))


def fields(name,arm):
    subset=[r for r in rows(name) if r['arm']==arm]
    assert len(set(v['seed'] for v in subset))==len(subset)>0
    return {k:np.array([float(v[k]) for v in subset]) for k in subset[0] if k!='arm'}


def joint(v,positions=False):
    no=v['misses']==0
    earn=v['new_gain']>.007
    tested=(v['four_AND']+v['four_NAND']+v['four_XOR'])==0
    if positions:
        prices=np.array([v[k] for k in ('left','right','equal')])
        extra=v['tree00']<.065
    else:
        prices=np.array([v[k] for k in ('book_mixed','book_equal')])
        extra=v['raw3']<.065
    trials=[np.min(prices,axis=0)>.010,no,earn,tested,extra]
    cumulative=np.logical_and.accumulate(np.array(trials),axis=0)
    # Worst common presentation vs a choice of the worst one for each provider.
    robust=100*prices.mean(1).min()
    fine=100*prices.min(0).mean()
    return cumulative[-1],list(cumulative.sum(1).astype(int).tolist()),robust,fine


def report():
    for name,arms in [('resale',['wide','wideswap','wideeven','widedirect','wideblend','narrow']),
                       ('positions',['left','right','half','sym'])]:
        print(name)
        together=[]
        for kind in arms:
            v=fields(name,kind)
            test,count,r,f=joint(v,name=='positions')
            print(kind,count,round(r,5),round(f,5))
            together.append(test)
        print('any',np.any(together,axis=0).sum())
    a,b=fields('resale','wide'),fields('resale','wideswap')
    assert np.all(a['seed']==b['seed'])
    detail=[a['label_floor']>.90,a['book_mixed']-b['book_mixed']>.016,
            b['book_switch']-b['book_mixed']>.016,
            np.abs(a['new_price']-b['new_price'])<.0015,
            a['new_gain']>.006,a['misses']==0,a['main_lower']-a['main_upper']>.0005]
    print('combined earlier events',np.logical_and.accumulate(detail,axis=0).sum(1))
    print('same-seed all 4 leaves',np.sum(np.logical_and.reduce(detail)&
           (a['four_AND']+a['four_NAND']+a['four_XOR']==0)))
    v=fields('positions','sym')
    print('means',np.quantile(v['equal'],[0,.1,.25,.5,.75,.9,1])*100)
    for i in range(10):
        # Scale of a portfolio of customers. Fraction .1i requesting two assemblies.
        u=fields('positions','half')
        for x in (v,u):
            x['gain']=(1-i/10)*.5*(x['left']+x['right'])+i/10*x['equal']
        print(i,*(round(100*x['gain'].mean(),5) for x in (v,u)))
    for label in ('left','right','half','sym'):
        v=fields('positions',label)
        for key in ('left','right','equal','fix_both'):
            assert np.all(v[key]<=v['best']+1e-9)
    hits=Counter()
    for note in Path.cwd().glob('*freeze.md'):
        for h,p in re.findall(r'([a-f0-9]{64})\s+([^\s`]+\.py)',note.read_text(encoding='utf-8')):
            hits[p]+=1
            assert hashlib.sha256(Path(p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
    print('manifest entries',sum(hits.values()),'unique files',len(hits))


if __name__=='__main__':
    report()

# Secondary summaries from the same underlying rows, no new tests.
if __name__=='__main__':
    s=fields('positions','sym')
    h=fields('positions','half')
    diff=.5*((s['left']+s['right'])-(h['left']+h['right']))
    e=s['equal']-h['equal']
    print('break even share',diff.mean()/(diff.mean()-e.mean()))
    for a in [0,.5,.9,1]:
        v=100*(diff*(1-a)+a*e)
        print(a,'sym minus half, paired se, wins',v.mean(),v.std(ddof=1)/6,sum(v>0))
    for k in ('sym','half','left','right'):
        a=fields('positions',k)
        print(k,*(int(sum(joint(a,True)[0] & (a["tree00"]<j))) for j in (.065,.05,.04)))
