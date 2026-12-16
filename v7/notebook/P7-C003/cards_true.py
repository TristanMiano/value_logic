"""Corrected rank dynamics and new direct checks. P7-C003 · Codex (GPT-6)."""
from pathlib import Path
from scipy.optimize import root
from numba import get_num_threads,set_num_threads
import numpy as np
from measure import table,interval,contrasts
from cards import G,simulate,arms,rank_weights,DAYS,FIELDS
import sys


def sample():
    for name,p,r,direct,physical in arms():
        if not physical:
            yield name,p,r,direct,False,True,128
    for label in ['linear','correct','literal']:
        yield label,.135,G,False,label=='literal',label=='correct',192


def solve(p,r,nonlinear):
    B=np.array([[1,0,0],[0,1,0],[0,0,1],[1,-1,1]])
    freq=np.array([(1-p)/3]*3+[p])
    def gap(x):
        b=B@x
        return B.T@(freq*(b+float(nonlinear)*b**3-r))
    optimum=root(gap,r[:3])
    assert np.max(abs(gap(optimum.x)))<1.e-8
    v=B@optimum.x
    # Shift scores so they can all fit within the table.
    a,b,c,d=v
    assert np.ptp(np.array([b-a,b,0.,c]))<=1.+1.e-8
    return d


def run(work,subset):
    set_num_threads(min(get_num_threads(),6))
    for i,(name,p,r,direct,lit,adjusted,n) in enumerate(sample()):
        if 'all' in subset or name in subset:
            z=simulate(512,n,p,r,direct,lit,12131280+1000*i,adjusted)
            np.save(work/f'true_{name}.npy',z)
            print(name,z[:,-1,3].mean(),flush=True)
    for i,label in enumerate(['rank','lottery']):
        if 'all' in subset or label in subset:
            # Last 512 of 4,096 from the identical public score contest,
            # using a separate scalar runner.
            z=single(.9,i==1,12110000+1000*i)
            np.save(work/f'true_{label}.npy',z)
            print(label,z.mean(),flush=True)


from numba import njit,prange
from archive import vary
from ranking import contest


@njit(parallel=True)
def single(r,lottery,seed):
    out=np.zeros(64)
    for j in prange(64):
        np.random.seed(seed+j)
        x=np.zeros(256)
        y=x.copy()
        for t in range(4096):
            for i in range(len(x)):
                k=contest(x,r,0.,0. if lottery else .5,lottery,False,1.-2*(j%2))
                y[i]=vary(x[k],.04,.12)
            x,y=y,x
            if t>=3584:
                out[j]+=x.mean()/512.
    return out


def report(work):
    outcomes={}
    rows=[]
    for name,p,r,direct,lit,adjusted,n in sample():
        z=np.load(work/f'true_{name}.npy')
        outcomes[name]=z[:,-1,3]
        for time,m in zip(DAYS+('late',),z.transpose(1,0,2)):
            data=dict(zip(FIELDS,m.mean(axis=0)))
            if direct:
                expected=root(lambda b:b+b**3-r[3],.25).x[0] if p else np.nan
            else:
                expected=solve(p,r,lit or adjusted)
            data['projection']=expected
            rows.append(dict(mode=name,age=time,n=n,p=p,**data,between=m[:,3].std(),
                             left=m[::2,3].mean(),right=m[1::2,3].mean()))
    table(work,'cards_true',rows)
    u=lambda label:outcomes[label].reshape(-1,2).mean(axis=1)
    rec=u('rare_cards')
    contrasts(work,'cards_repeat',[
        ('reverse',rec,'<',-.1),('pair',u('rare_pair')-rec,'>',.25),
        ('frequency',u('balanced_cards'),'>',.04),
        ('novel',u('omit_cards'),'<',-.30),('common',u('equal_cards'),'>',.25),
        ('both',(outcomes['rare_cards'].reshape(-1,2).max(axis=1)<0.)*1.,'>',.65)])
    cor=outcomes['correct']
    rank,lottery=(np.load(work/f'true_{label}.npy') for label in ['rank','lottery'])
    table(work,'scalar_repeat',[dict(mode=label,**interval(v,2))
          for label,v in [('rank',rank),('lottery',lottery)]])
    tests=[('literal',cor-outcomes['literal'],'within',.04),
           ('sign',cor,'>',0.),('extra',cor-outcomes['linear'],'>',.025),
           ('rank',lottery-rank,'>',.12)]
    rows=[]
    for name,x,test,goal in tests:
        z=interval(x,4)
        ok=(max(abs(z['lower']),abs(z['upper']))<goal if test=='within' else z['lower']>goal)
        rows.append(dict(test=name,**z,rule=test,threshold=goal,cleared=int(ok)))
    table(work,'cards_independent',rows)


if __name__=='__main__':
    work=Path(sys.argv[1])
    if sys.argv[2:]:
        run(work,sys.argv[2:])
    else:
        report(work)
