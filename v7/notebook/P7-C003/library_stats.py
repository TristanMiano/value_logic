"""Cash from decisions with and without future tasks. Codex (GPT-6)."""
from pathlib import Path
from itertools import product
import sys
import numpy as np
from measure import table,contrasts


def pairs(y):
    return y.reshape(-1,2).mean(axis=-1)


def together(y):
    return np.all(y.reshape(-1,2),axis=-1).astype(float)


def score(sale,probe,Q,T,cost=.004,alpha=.9):
    paid,pay=sale.T
    general=alpha*paid-pay
    conditional=alpha*(paid-pay)-cost
    own=(general>0.)&(general>conditional)
    act=(general>0.)|(conditional>0.)
    p=probe*own[:,None]
    blank,direct,exclude,reveal,coin=p.T
    premium=direct-exclude
    sgn=np.tile([1.,-1.],len(p)//2)
    pref=premium*sgn
    b=np.clip(Q,0,1)*act[:,None,None]
    acq=Q*own[:,None,None]
    stake=b*own[:,None,None]
    bid=(acq*stake-.5*stake**2).mean(axis=-1)
    spent=.5*(stake**2).mean(axis=-1)
    gain=(b*T-.5*b**2).mean(axis=-1)
    opt=.5*(T**2).mean(axis=-1)
    perf=gain/opt
    best=np.maximum(0,np.maximum(alpha*(b*T).mean(axis=-1)-.5*(b**2).mean(axis=-1),
                                alpha*gain-cost))
    earn=alpha*gain-(1-alpha)*spent-(act&~own)[:,None]*cost
    buy=(coin>.08)
    assert np.allclose(blank,0.)
    assert np.all(bid>=-1.e-12)
    assert np.allclose(T[::2,0],T[1::2,0])
    assert np.all(perf<1+1e-10)
    def fork(q):
        return np.mean(np.abs(q[0::2]-q[1::2]),axis=-1)
    result=dict(own=own,act=act,book=general,fee=conditional,
         gap=pref,absolute=abs(premium),guess=direct,veto=exclude,
         reveal=reveal,coin=coin,accept=buy,choose=pref>.06)
    out={k:pairs(x) for k,x in result.items()}
    out.update(buy=together(buy),choose_pair=together(pref>.06),
               full=reveal[::2]-reveal[1::2],
               full_g=reveal[::2],full_a=reveal[1::2],
               asymmetry=pairs(abs(probe[:,1]-probe[:,2])),
               future=(act&~own).reshape(-1,2).mean(axis=1))
    for j,k in enumerate(('binary','transfer')):
        out[k]=pairs(perf[:,j])
        out['money_'+k]=pairs(gain[:,j])
        out['retention_'+k]=pairs(bid[:,j])
        out['loss_'+k]=pairs(spent[:,j])
        out['paid_'+k]=pairs(earn[:,j])
        out['choice_regret_'+k]=pairs(best[:,j]-earn[:,j])
        out['same_'+k]=fork(acq[:,j])
        out['raw_error_'+k]=pairs(abs(Q[:,j]-T[:,j]).mean(axis=-1))
        out['truth_'+k]=fork(T[:,j])
        out['clip_'+k]=pairs(((Q[:,j]>1)|(Q[:,j]<0)).mean(axis=-1))
    return out


def result(work,label,d,depth,marked,price):
    data=np.load(work/f'lib_{label}_{d}_{depth}_{marked}.npz')
    return score(**data,cost=price)


def scores(work):
    values,summary={},[]
    for d,depth,b,c in product((3,5),(0,1,2),(0,1),(.004,0.)):
        x=result(work,'primary',d,depth,b,c)
        assert all(np.issubdtype(v.dtype,np.floating) for v in x.values())
        values[d,depth,b,c]=x
        summary.append(dict(d=d,depth=depth,marked=b,cost=c,
                         **{k:v.mean() for k,v in x.items()}))
    table(work,'library_stats',summary)

    def y(k,depth=2,b=1,d=0,c=.004):
        if d:
            return values[d,depth,b,c][k]
        return (values[3,depth,b,c][k]+values[5,depth,b,c][k])/2
    tests=[
       ('paid_pooled',y('binary',b=0),'>',.84),
       ('paid_marked',y('binary'),'>',.84),
       ('both',y('buy'),'>',.80),
       ('three',y('gap',d=3),'>',.09),
       ('five',y('gap',d=5),'>',.09),
       ('directions',y('choose_pair'),'>',.60),
       ('aliased',y('absolute',b=0),'<',.07),
       ('shallow',y('absolute',depth=1),'<',1.e-5),
       ('full',y('full',d=5),'>',.30),
       ('transfer',y('transfer')-y('transfer',b=0),'>',.01),
       ('free',y('buy')-y('buy',c=0.),'>',.75),
       ('simpler',y('transfer',depth=0)-y('transfer'),'>',.008)]
    tests=contrasts(work,'library_tests',tests)
    print(sum(x['cleared'] for x in tests),'of',len(tests))


if __name__=='__main__':
    scores(Path(sys.argv[1]))
