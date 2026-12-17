"""Paired population and single-board comparisons for the final right."""
from pathlib import Path
import sys,csv
from collections import defaultdict
from fractions import Fraction as F
import numpy as np
from finalists import H,N,CASES,KEYS,POINTS,FIELDS,RATES,CHARGE
from last_claim import solution
from book import grade,table

MENUS=('all','two')
REASONS=('never','possible','gap2','without','separated','discretion','both_always')


def parse(s):
    return tuple((F(x),int(b),int(m)) for x,b,m in (t.split(':') for t in s.split()))


def verify(row):
    v,z=solution([parse(row[a]) for a in ('up','down')],CHARGE)
    for name in ('mixed','point','early','possible','never'):
        assert v[name]==F(row[name])
    return v


def witness(row,key,depth,menu,tag):
    v=verify(row)
    bits={k:row[k] for k in ['case','code','end','count','alternate','up','down']}
    return dict(depth=depth,menu=menu,key=key,tag=tag,**bits,
                uniform=str(v['early']),peak=str(v['point']),prior=str(v['mixed']),
                width=str(v['later']))


def ballots(work,depth,menu,out):
    results=[]
    first=set()
    for i in KEYS:
        with open(work/'last'/str(depth)/f'{i}_{N}_{menu}.csv',encoding='utf8') as f:
            t=list(csv.DictReader(f))
        assert len(t)==N and all(len(r['code'])==64 for r in t)
        verify(t[0])
        for r in t:
            for tag in REASONS:
                if tag not in first and int(r[tag])==1:
                    first.add(tag)
                    out['witness'].append(witness(r,i,depth,menu,tag))
        if menu=='all':
            out['volume'].append(dict(depth=depth,index=i,boards=len(t),
                prefixes=int(t[-1]['attempts']),nodes=sum(int(r['nodes']) for r in t),
                leaves=sum(int(r['leaves']) for r in t)))
        results.append({k:np.array([float(F(r[k])) for r in t]) for k in t[0]
                        if k not in ('case','code','end','alternate','attempts','nodes','leaves','up','down')})
    z={k:np.stack([r[k] for r in results]) for k in results[0]}
    assert np.all(z['supported']<=z['strict'])
    for j in range(5):
        ix=(z['count']==j+1) if j in (1,2,3) else (z['count']>=5 if j else z['count']>0)
        out['polls'].append(dict(depth=depth,menu=menu,options=('all','2','3','4','5+')[j],
              n=ix.sum(),**{k:v[ix].mean() for k,v in z.items() if k!='count'}))
    for r in REASONS:
        out['rare'].append(dict(depth=depth,menu=menu,tag=r,count=int(z[r].sum()),
                                denominator=z[r].size))
    return z


def panel(work,depth,out,tests):
    result=[ballots(work,depth,m,out) for m in MENUS]
    a,b=result
    blocks=[]
    ledgers=[]
    for i in KEYS:
        with np.load(work/'last'/str(depth)/f'{i}_{N}.npz') as f:
            assert tuple(f['fields'])==FIELDS and tuple(f['terms'])==RATES
            blocks.append(f['play'])
            ledgers.append(f['ledger'])
    z=np.stack(blocks)
    gene=np.stack(ledgers)
    weight=gene[:,:2,:,H]*np.array([1.,-1.])[None,:,None]
    if depth==CASES[0]:
        for k,name in enumerate(('more','less')):
            tests.append((name+'_signed',weight[:,k,3],'>',.05))
        tests.append(('both_sign',(weight[:,:,3]>0).all(1).astype(float),'>',.45))
    def add(tag,v,cut=0.,direction='>',exact=False):
        tests.append((str(depth)+'_'+tag,v,direction,cut,exact))
    for m,menu in enumerate(MENUS):
        y=result[m]
        add('coin_'+menu,y['atcoin'].mean(1),.01 if m==0 else .10)
        add('possible_'+menu,y['possible'].ravel(),.002,'<',True)
        add('uniform_'+menu,y['never'].ravel(),.001,'<',True)
        selected=y['strict'].astype(bool)
        assert selected.sum()>1
        add('witness_'+menu,y['supported'][selected],.95,'>',True)
        for j,rate in enumerate(POINTS):
            u=z[:,:,j,m]
            v=u[:,:,:,0].prod(2)
            perfect=u[:,:,:,4].prod(2)
            weak=u[:,:,:,5].prod(2)
            high=u[:,:,:,8]
            joint={'atlow':0,'atcoin':1,'athigh':2}
            strict=(high>float(CHARGE)).all(2)
            assert np.array_equal(strict,y[tuple(joint)[j]].astype(bool))
            mask=strict&v.astype(bool)
            out['joint'].append(dict(depth=depth,menu=menu,rate=float(rate),
                n=v.size,take=v.mean(),optimal=perfect.mean(),weak=weak.mean(),paid=strict.mean(),
                intersection=mask.mean(),correct_given_take=mask.sum()/max(v.sum(),1),
                act_given_paid=mask.sum()/max(strict.sum(),1)))
            for c,goal in enumerate(('more','less')):
                out['acts'].append(dict(depth=depth,menu=menu,rate=float(rate),goal=goal,
                  weight=weight[:,c,RATES[j]].mean(),
                  **{s:u[:,:,c,i].mean() for i,s in enumerate(FIELDS)}))
                if m==0:
                    if j==1:
                        add('choice_'+goal,(u[:,:,c,0]-u[:,:,c,1]).mean(1),.03)
                        add('earn_'+goal,u[:,:,c,6].mean(1))
                    elif j==2:
                        add('confirm_'+goal,u[:,:,c,6].mean(1))
            if j==1 and m==0:
                add('excess',v.mean(1)-strict.mean(1),.02)
    add('menu',(b['later']-a['later']).mean(1),.08)
    add('access',b['discretion'].mean(1))
    return gene


def main(work):
    tests=[]
    out=defaultdict(list)
    with open(work/'claim'/'7_1_512_0.5.csv',encoding='utf8') as f:
        r=list(csv.DictReader(f))[273]
    v=verify(r)
    assert v['point']==F(-2,15) and v['mixed']==2
    r.update(count=r['degree'],alternate='all')
    out['witness'].append(witness(r,1,7,'pilot','proposal'))
    left,right=[panel(work,depth,out,tests) for depth in CASES]
    np.testing.assert_array_equal(left,right)
    assert len(tests)==37
    for k,rows in out.items():
        table(work,'last_'+k,rows)
    grade(work,'last_tests',tests)
    table(work,'last_units',[dict(index=i,**{tag:v[j] for tag,v,*_ in tests
         if len(v)==len(KEYS)}) for j,i in enumerate(KEYS)])


if __name__=='__main__':
    main(Path(sys.argv[1]))
