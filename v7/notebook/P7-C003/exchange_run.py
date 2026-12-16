"""Forecast signs and timing, and compare individual versus realized benefits."""
from pathlib import Path
import numpy as np
import sys

from exchange import N, draw, initial, inner, bill, other, study, check
from measure import table, contrasts

DATES=(0,1,8,16,24,32,40,64,128,256)

ARMS=dict(primary={},arbitrary={'name':'random'},independent={'rate':1.},
           balanced={'opening':0.},original={'anchor':True},nofee={'c':0.},
           slow={'eta':.125},tiny={'opening':.0001},
           short={'M':1,'eta':.10},selective={'h':.25},united={'rate':.1},
           fragments={'rate':.95},match={'name':'one'})


def world(x,params):
    # Evaluate all actual choices, including customers' decisions, by
    # the original criteria, holding realized conditions common.
    p,M,h=params.get('c',.25),params.get('M',20),params.get('h',1.)
    u=initial()
    self_loss=-.5*inner(x-u,x-u)
    suppliers=x.swapaxes(-1,-2)
    b=x@suppliers/16.
    a=u@suppliers/16.
    initial_value=u@u.T/16.
    pay=M*other(bill(a,b,p,h))
    old=M*other(bill(initial_value,initial_value,p,h))
    return self_loss.mean(axis=1),(pay-old).mean(axis=1)


def simulate(seed,arm):
    kw=ARMS[arm].copy()
    eta=kw.get('eta',.25)
    name=kw.pop('name','last')
    frames=np.stack([draw(k,name) for k in seed])
    X,log=study(seed,frames,audit=True,**kw)
    stat=inner(X.mean(axis=2),frames[:,None])
    first=stat[:,0]
    ahead=np.ceil(np.log(.1/np.maximum(1.e-16,abs(first)))/np.log1p(eta)).clip(0)
    now=np.where((abs(stat)>=.1).any(axis=1),(abs(stat)>=.1).argmax(axis=1),-1)
    earlier=np.arange(X.shape[1])[None,:]<=now[:,None]
    surprise=np.any(earlier&(log[:,:,:3].sum(axis=-1)>0.),axis=1)
    baseline=world(np.broadcast_to(initial(),X[:,0].shape),kw)
    bank=log[:,0,6]
    assert np.allclose(baseline,0.)
    out=[]
    for j in DATES:
        state=X[:,j]
        score=inner(state,frames[:,None])
        a,b=world(state,kw)
        now_income=log[:,min(256,j+1),6] if j<256 else None
        if now_income is None:
            from exchange import income
            now_income=income(state,kw.get('c',.25),kw.get('M',20),kw.get('h',1.))
        raw=stat[:,j]
        own=inner(state,state).mean(axis=1)
        mean=inner(state.mean(axis=1),state.mean(axis=1))
        out.append(dict(alignment=abs(raw),orientation=raw,others=mean-raw**2,
           residual=own-mean,private=(2*score*np.sign(first[:,None])>.6).all(axis=1)*1.,
           in_favor=(2*score>.6).all(axis=1)*1.,
           same=(first*raw>0)*1.,income=now_income,extra=now_income-bank,
           buyer=b,personal=a,welfare=a+b+now_income-bank,
           rate=log[:,j,3],advantage=log[:,j,4],actual=log[:,j,5],
           unfavorable=(log[:,j,5]<-1.e-10)*1.))
    forecast=dict(start=abs(first),eta=ahead,actual_step=now,
           reached=(now>=0)*1.,agreement=(now==ahead)*1.,
           exact=(~surprise&(now>=0))*1.,blocked=surprise*1.,
           adopted=log[:,0,3],after_change=stat[:,-1])
    return out,forecast


def gather(work,arm):
    seeds=np.arange(79451101,79451101+256)
    blocks=[simulate(a,arm) for a in np.array_split(seeds,8)]
    def cat(dicts):
        return {k:np.concatenate([u[k] for u in dicts]) for k in dicts[0]}
    a=[cat([b[0][j] for b in blocks]) for j in range(len(DATES))]
    stats={k:np.stack([u[k] for u in a],axis=1) for k in a[0]}
    horizon=cat([b[1] for b in blocks])
    np.savez(work/f'exchange_{arm}.npz',**stats,**horizon)
    print(arm,flush=True)


def report(work):
    rows,forecasts,store=[],[],{}
    for arm in ARMS:
        v=dict(np.load(work/f'exchange_{arm}.npz'))
        store[arm]=v
        for j,t in enumerate(DATES):
            rows.append(dict(arm=arm,step=t,**{k:x[:,j].mean() for k,x in v.items() if x.ndim==2}))
        mask=v['actual_step']>=0
        forecasts.append(dict(arm=arm,
          mean_time=np.mean(v['actual_step'][mask]) if mask.any() else np.nan,
          **{k:w.mean() for k,w in v.items() if w.ndim==1 and k not in ('eta','actual_step')},
          mean_prediction=np.mean(v['eta'][mask]) if mask.any() else np.nan))
    table(work,'exchange_time',rows)
    table(work,'exchange_sign',forecasts)
    def f(a='primary',k='alignment'):
        y=store[a][k]
        return y if y.ndim==1 else y[:,-1]
    check=[
       ('fourth',f(),'>',.75),
       ('arbitrary',f('arbitrary'),'>',.70),
       ('buy',f(k='private'),'>',.80),
       ('time',f(k='agreement'),'>',.90),
       ('entries',f()-f('independent'),'>',.50),
       ('balance',f('balanced'),'<',.001),
       ('control',f()-f('original'),'>',.40),
       ('begin',f(k='start'),'<',.001)]
    tests=contrasts(work,'exchange_tests',check)
    print(sum(x['cleared'] for x in tests),'of',len(tests))


if __name__=='__main__':
    work=Path(sys.argv[1])
    if len(sys.argv)>2:
        check()
        for arm in sys.argv[2:]:
            gather(work,arm)
    else:
        report(work)
