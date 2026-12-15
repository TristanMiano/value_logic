"""Paired success proportions in a fixed study of argument use."""
from role_run import ROLE,FIRST,LAST,output
from office_summary import interval,load
from pathlib import Path
import sys
import numpy as np


def grouped(rows):
    data={}
    for key in ROLE:
        a=[row for row in rows if row['arm']==key]
        assert [v['seed'] for v in a]==list(range(FIRST,LAST))
        data[key]={k:np.array([u[k] for u in a]) for k in a[0] if k not in ('seed','arm')}
    return data


def events(data):
    a,b,c,d=[data[k] for k in ROLE]
    full=lambda v:np.minimum.reduce([v[k] for k in ('left','right','equal')])
    gap=lambda v:v['tree_cal']-v['tree_best']
    return [
        ('trained',(a['left']>.011)&(b['right']>.011),.60),
        ('roles',np.maximum(a['left']-b['left'],b['right']-a['right'])>.006,.32),
        ('equal',np.maximum(a['left']-a['equal'],b['right']-b['equal'])>.006,.32),
        ('fixed',np.maximum(a['fix_both']-a['equal'],b['fix_both']-b['equal'])>.010,.20),
        ('tree',np.maximum(a['tree00']-a['tree_cal'],b['tree00']-b['tree_cal'])>.04,.20),
        ('select',np.maximum(gap(a),gap(b))<.025,.35),
        ('wrong',np.minimum(a['tree_other']-a['tree_cal'],b['tree_other']-b['tree_cal'])>.025,.35),
        ('mix',full(c)>.010,.35),
        ('symmetric',full(d)>.010,.50),
        ('symmetric_tree',d['tree00']<.065,.45),
        ('symmetric_truth',(d['misses']==0)&(d['new_gain']>.007),.50)]


def describe(data):
    tasks=events(data)
    for name,test,cut in tasks:
        _,lo,hi=interval(test,len(tasks),True)
        print(name,int(test.sum()),round(lo,6),round(hi,6),'PASS' if lo>cut else 'MISS')
    print(*data)
    for k in ('left','right','equal','fix_l','fix_r','fix_both','price_l','price_r',
              'reverse_l','reverse_r','tree00','tree01','tree10','tree11','tree_cal','tree_best',
              'tree_other','seen','new_price','new_gain','misses','new_drift','raw3','reissue3',
              'four_AND','four_NAND','four_XOR'):
        print(k,*(round(o[k].mean(),6) for o in data.values()))
    for key,v in data.items():
        cfg=2*v['reverse_l']+v['reverse_r']
        print(key,'counts',*(int(sum(cfg==j)) for j in range(4)), 'accurate',
           *(int(sum(v[x]>.010)) for x in ('left','right','equal','fix_both')),
           'full',int(sum(np.minimum.reduce([v[k] for k in ('left','right','equal')])>.010)),
           'pairs',int(sum(v['misses']==0)),'four',int(sum(
               v['four_AND']+v['four_NAND']+v['four_XOR']==0)))
        for j in range(4):
            if np.any(cfg==j):
                print(j,*(round(v[k][cfg==j].mean(),5) for k in
                  ('left','right','equal','fix_both','tree00','tree_cal','tree_best')))
        print('tree',np.round(np.quantile(v['tree00'],[.1,.5,.9]),5))


if __name__=='__main__':
    rows=[]
    for i in range(FIRST,LAST):
        rows.extend(load(Path(sys.argv[1])/f'role{i}.csv'))
    data=grouped(rows)
    output(Path('positions.csv'),rows)
    describe(data)
