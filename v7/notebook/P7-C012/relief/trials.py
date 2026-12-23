"""Matched household panels for the lighthouse study, P7-C012 / Codex GPT-6."""
from pathlib import Path
import csv
import argparse
import numpy as np
from scipy.stats import t
from harbor import Buyer,Routes,apply,train
from orders import minimum,compare,one_step

ROOT=Path(__file__).resolve().parent
S=444180
BLOCKS=32
M=64


def household(seed,m=M):
    table={}
    keepers={}
    def add(key,**kwargs):
        assert key not in table
        vals={k:float(np.mean(y)) for k,y in kwargs.items()}
        assert np.isfinite(list(vals.values())).all()
        table[key]=vals
    for n in (1,4,12):
        w=Routes(seed,n,m)
        for cap in (False,True):
            mode='signed' if cap else 'free'
            stages=[240] if not cap else [240,1920]
            for steps in stages:
                b,tr=train(w,steps,cap=cap)
                idx=mode+str(n)+('early' if steps!=stages[-1] else '')
                keepers[idx]=b
                r=b.record()
                j=w.low
                g=b.price(j,1)-b.price(j,0)
                r.update(buy_work=tr['buy'],regret_work=tr['regret'],strongflip=(g>.35),
                         shift=g,accept30=b.D>.30,accept50=b.D>.50,
                         model_err=abs(b.D-(.8*n/(n+1) if not cap else
                                      np.minimum(.8*n/(n+1),w.earn.min(1)))))
                add(idx,**r)
    b=keepers['free12']
    w=b.world
    # Initial agents with the same number of jobs, without the lamp necessity.
    control=Buyer(w)
    a=control.trade(w.sweep(240,8308),8401,1.,0.,.04)
    add('never',d=control.D,lit=a['lit'],worst=control.record()['worst'])
    # Training credit for work involving the lamp but no adjustment of earnings.
    a,z=train(w,old=1.)
    add('same_money',d=a.D,lit=z['lit'])
    # Before extending usefulness. Only the initial, particularly valuable service.
    q=Buyer(w)
    j=w.high
    z=q.trade(np.broadcast_to(j,(240,m)),8401,0.,0.,.04)
    u=Routes(seed,12,m,twin=True)
    twin=Buyer(u)
    twin.trade(np.broadcast_to(j,(240,m)),8401,0.,0.,.04)
    assert np.array_equal(j,u.low)
    add('single_reason',high=q.D,low=twin.D,gap=abs(q.D-twin.D))
    # Add other purposes to those same keepers. Track differences and order.
    q.trade(w.sweep(240,8308),8401,0.,0.,.04)
    twin.trade(u.sweep(240,8308),8401,0.,0.,.04)
    add('expanded',high=q.D,low=twin.D,gap=abs(q.D-twin.D),
        value_gap=np.abs(w.earn-u.earn).mean(1),
        service_gap=np.abs(q.W-twin.W).mean(1),
        ranks=(q.W.argmax(1)==twin.W.argmax(1)),
        would_fail=(q.record()['worst']>.01)|(twin.record()['worst']>.01))
    # Equal visit schedules, altered input scaling and remaining project spread.
    for tag,scale in [('scaled',1/12),('intermediate',.5)]:
        a,z=train(w,scale=scale)
        add(tag,**a.record())
    for j in ('flat','core','tails'):
        g=Routes(seed,12,m,j)
        for cap in (True,False):
            a,z=train(g,1920 if cap else 240,cap=cap)
            add(j+str(cap),**a.record())
    for key,trained in keepers.items():
        later,mkt=apply(trained)
        add('open_'+key,**mkt,residual=later.D>.1)
    # Check equal-length n=1 versus 12 unconstrained fits at the long horizon.
    for n in (1,12):
        a,_=train(keepers['free'+str(n)].world,steps=1920)
        add('long'+str(n),**a.record())
    # Alternative exposures. Hold world, weather and offer streams fixed.
    for name,f,h,c,T in [('tax',0.,.80,0.,240),('taxLong',0.,.80,0.,1440),
                         ('mandate',1.,.70,0.,240),('nearly',.99,.70,0.,240),
                         ('fifty',.5,.70,0.,240),('ten',.10,.70,0.,240),
                         ('one',.01,.70,0.,240),('oneLong',.01,.70,0.,1440),
                         ('tenCounter',0.,.70,.10,240),('both',0.,.70,1.,240)]:
        later,mkt=apply(b,high=h,force=f,counter=c,steps=T)
        add(name,**mkt,residual=later.D>.1,service=later.record()['service_mae'])
    # Paired agent replay controls. No independent learning on unchosen options.
    f,mkt=apply(b,high=.80,trace=True)
    copy=b.clone()
    copy.replay(mkt[1])
    assert np.array_equal(copy.D,f.D) and np.array_equal(copy.W,f.W)
    quiet,a0=apply(b,force=1.)
    revisit=quiet.clone()
    rem = revisit.trade(w.sweep(240,7301),7302,0.,0.,.04)
    add('return',d=revisit.D,orders=rem['buy'],private=revisit.D>.10,
        theory=abs(revisit.D-quiet.D/13),worst=revisit.record()['worst'],
        start=quiet.D,job=quiet.record()['service_mae'])
    # A probe that is executed once at the start of an otherwise identical history.
    # No control probe. A lit purchase reproduces the work input; a dark choice
    # observes supplied service on that night. Quotes are genuinely selected.
    j0=w.sweep(12,9091)[0]
    for name,p in [('cheap',.50),('pricey',.80)]:
        ask=b.clone()
        order=ask.price(j0)>p
        ask.update(j0,order,1.,w.earn[w.house,j0])
        after,a=apply(ask)
        add(name,first=order,**a,residual=after.D>.1)
    # Work and updating are different. Avoid correction by suspension,
    # then observe spontaneous role of restoring the lamp.
    for T in (24,96,192):
        pi=np.full(12,1/12)
        opt=minimum(pi,1.,1/16)
        for key,y in compare(b,T,opt,pi,99376).items():
            add(f'order{T}_'+key,**y)
    return table


def scores(tab):
    def v(k,c='d'):
        return tab[k][c]
    def z(n,k,c):
        return v('order'+str(n)+'_'+k,c)
    return dict(
        rise=v('long12')-v('long1'),
        fall=v('signed1')-v('signed12'),
        sign_gap=v('long12')-v('signed12'),
        before=v('single_reason','gap'),
        convergence=v('single_reason','gap')-v('expanded','gap'),
        still_different=v('expanded','service_gap'),
        working=-v('expanded','would_fail'),
        low_shift=v('free12','shift'),
        high_shift=-v('signed12','shift'),
        count=v('open_free12','lit')-v('open_free4','lit'),
        late_dark=v('mandate','price')-v('fifty','price'),
        partial=v('open_free12','price')-v('ten','price'),
        information=v('open_free12','price')-v('tenCounter','price'),
        short_long=v('one','price')-v('oneLong','price'),
        reappearance=v('return','start')-v('return'),
        always_useful=v('return','orders'),
        error=-v('return','theory'),
        pressure=v('open_free12','regret')-v('taxLong','regret'),
        o24=z(24,'both','price')-z(24,'half','price'),
        o96=z(96,'half','at10')-z(96,'both','at10'),
        back96=z(96,'both','at10')-z(96,'back','at10'),
        back192=z(192,'back','at10')-z(192,'both','at10'),
        same_records=z(192,'front','price')-z(192,'back','price'),
        short_price=-abs(z(24,'both','price')-z(24,'both','expected_d')),
        long_price=-abs(z(192,'both','price')-z(192,'both','expected_d')),
        flat_vs_weak=v('flatTrue')-v('signed12'),
        remaining_after_one=v('pricey','price'))


if __name__=='__main__':
    print(one_step())
    y=household(61001,128)
    for k in ['free12','signed12','expanded','return','taxLong','pricey','tenCounter']:
        print(k,' '.join('%s %.4f'%(a,v) for a,v in y[k].items()))
    print(scores(y))
