"""Portfolio of interviews on held-out offices. See plan.md. One CPU process."""
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from train import BLOCKS, SIZE, ROSTER, KEY, conditions
from check import HERE, coordinates, elicit, test_menus
from copies import intervals, shift, diff, tasks
from reader import book_query, committee, formula, guess, sign


def archive(folder):
    paths = sorted(folder.glob('stock_*.npz'))
    assert len(paths)==BLOCKS
    settings = json.loads((folder/'settings.json').read_text())
    assert settings['steps']==768 and settings['n']==192 and settings['pop']==48
    assert settings['schools']=={k:v.__dict__ for k,v in conditions().items()}
    values = []
    for row,path in enumerate(paths):
        with np.load(path) as block:
            assert list(block['names'])==list(conditions())
            assert block['stages'][-1]==768
            assert np.array_equal(block['keys'],KEY+row*SIZE+np.arange(SIZE))
            values.append(block['genome'][-1])
    return np.concatenate(values,axis=1)


def questions(old):
    judges = old.reshape(-1,52)
    bit = np.array([sign(w) for w in judges])
    new = shift(judges,0.)
    assert np.all(new[:,1]==0) and np.all(new[:,5::6]==0)
    tree = committee(HERE/'questions.json')
    from states import TYPES
    l,b = np.array([TYPES[book_query(w,tree)[0]] for w in new]).T
    s,h = np.array([guess(w) for w in new]).T
    use = {'coded':coordinates(l,b,bit),'continuous':coordinates(s,h,bit)}
    answers = elicit(new,1025,.0015,True)
    for name,k,strength in [('q4',4,1.),('q8',8,1.),('avg',8,.6)]:
        co = answers[k-1]
        use[name] = np.column_stack([co,co[:,2]*strength*bit])
    return use


def rows(old,roster=ROSTER,start=KEY):
    assert old.shape==(36,BLOCKS*SIZE,52)
    use = questions(old)
    xs,y,original = test_menus(old,roster,start)
    key = np.arange(BLOCKS*SIZE)
    world = np.arange(len(roster))
    l,b,e,a = np.array(roster).T
    n = len(key)
    raw = {name:r.reshape(-1,n,5) for name,r in use.items()}
    raw['oracle'] = np.repeat(coordinates(l,b,.6*e)[:,None,:],n,axis=1)
    # Cross-check the feature representation against the original evaluator.
    x = tasks(start,1024)
    for j,(u,h,r,t) in enumerate(roster):
        assert np.max(abs(diff(formula(x,u,h,r*t))-y[j,0]))<1.e-11
    d = dict(world=world.repeat(n),batch=np.tile(key//SIZE,len(world)),
             key=np.tile(key+start,len(world)),strength=a.repeat(n))
    policies = {'old':original}
    for name,c in raw.items():
        policies[name] = np.einsum('kmd,wkd->wkm',xs,c)
    for name,v in policies.items():
        hit = v>0
        d[name] = (hit==(y>0)).mean(axis=2).ravel()
        d[name+'_loss'] = (1.e6*(np.maximum(0.,y)-hit*y)).mean(axis=2).ravel()
        d[name+'_match'] = (hit==(original>0)).mean(axis=2).ravel()
    return pd.DataFrame(d)


def forecast(d):
    by = d.groupby(['strength','batch']).mean()
    a,b = by.loc[1.],by.loc[.2]
    both = d.groupby('batch').mean()
    assert len(a)==len(b)==len(both)==BLOCKS
    return intervals([
        ('menu',a.coded_loss-a.q4_loss,50.),
        ('menu_weak',b.coded_loss-b.q4_loss,50.),
        ('short',a.old_loss-a.q4_loss,0.),
        ('longer',a.q4_loss-a.q8_loss,5.),
        ('long',a.old_loss-a.q8_loss,8.),
        ('weak',b.q8_loss-b.old_loss,10.),
        ('shrink',b.q8_loss-b.avg_loss,14.),
        ('cost',a.avg_loss-a.q8_loss,7.),
        ('both',both.old_loss-both.avg_loss,0.),
        ('price',both.continuous_loss-both.q8_loss,15.),
        ('oracle',both.avg_loss-both.oracle_loss,8.),
    ])


def save(d,out):
    out.mkdir(parents=True,exist_ok=True)
    checks = forecast(d)
    print(checks.round(4).to_string(index=False))
    for name,fields in [('batches',['strength','batch']),('means',['strength']),('states',['world'])]:
        keep = d.drop(columns=['key'])
        data = keep.groupby(fields).mean().reset_index()
        if name=='means':
            print(data.filter(regex='_loss$').round(4).to_string(index=False))
        data.to_csv(out/(name+'.csv'),index=False,float_format='%.10g',lineterminator='\n')
    checks.to_csv(out/'tests.csv',index=False,float_format='%.10g',lineterminator='\n')


if __name__=='__main__':
    path = Path(sys.argv[1])
    path.mkdir(parents=True,exist_ok=True)
    if len(sys.argv)>2:
        g = archive(Path(sys.argv[2]))
        np.savez_compressed(path/'offices.npz',g=g)
    else:
        g = np.load(Path(__file__).resolve().parent/'tables'/'offices.npz')['g']
    save(rows(g.astype(float)),path)
