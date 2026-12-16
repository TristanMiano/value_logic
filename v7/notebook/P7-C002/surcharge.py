"""Reprice neural services with full rivals. Sensitivity to test-date weights."""
from pathlib import Path
import sys
import numpy as np

from rivals_test import (SITES, WIDTHS, FAMILIES, S, C, N, archive, location)
from tutor_market import PLUS, RIVAL
from school import save


def assess(series):
    # Schools x buyer x date. Keep histories intact when reweighting outcomes.
    dates=series.mean((0,1))
    end=len(dates)
    assert end>28
    runs=np.convolve(dates,np.ones(28),'valid')
    omit=(dates.sum()-runs)/(end-28)
    school=series.mean(-1)
    chunks=np.array([x.mean() for x in np.array_split(dates,4)])
    return dict(net=dates.mean(),length=end,mid=school[:,0].mean(),
                quiet=school[:,1].mean(),days=(dates>0).mean(),
                both=(school.min(1)>0).mean(),either=(school.max(1)>0).mean(),
                min_omit=omit.min(),max_omit=omit.max(),
                worst_window=runs.min()/28,best_window=runs.max()/28,
                early=chunks[0],late=chunks[-1],segments=(chunks>0).sum())


def test(work,key,w):
    with np.load(work/f"rivals_{key}.npz") as banks,np.load(location(work,key,w)) as fitted:
        d=int(banks['delay'])
        m=fitted["update"]
        x=np.concatenate([m]+[banks[name+"_update"] for name in FAMILIES],axis=-1)
        est,real,span=archive(x,d)
        starts=np.arange(d,x.shape[2],7)
        for mode in ('fixed','update'):
            pred=fitted[mode]
            series=pred[:,:,d:,S+PLUS]-pred[:,:,d:,S+RIVAL]
            yield dict(site=key,width=w,menu=mode,fee=0.,use=1.,**assess(series))

    def buy(items,extra):
        j=np.array(items)
        surcharge=(j>=S)&(j<C)
        scored=(est[...,j]-surcharge*extra).round(10)
        choice=j[scored.argmax(-1)]
        a,b,t=np.indices(choice.shape)
        service=(choice>=S)&(choice<C)
        path=real[a,b,t,choice]-extra*service
        k=np.repeat(choice,span,axis=-1)
        days=np.arange(d,x.shape[2])
        ix,iy=np.indices(k.shape[:2])
        # Recover fee from the price-adjusted weekly mean and actual daily values.
        value=x[ix[...,None],iy[...,None],days,k]
        weekly=np.add.reduceat(value,starts-d,axis=2)/span
        charged=weekly-path
        assert charged.min()>-1.e-7
        flows=value-np.repeat(charged,span,axis=2)
        assert np.max(abs(flows.mean(2)-np.average(path,axis=-1,weights=span)))<1.e-7
        return flows,np.average(service,axis=-1,weights=span).mean()

    base=[0,1]+list(range(C+1,x.shape[-1]))
    incumbent=buy(base,0)[0]
    for tag,items in [('inclusive',list(range(x.shape[-1]))),
                      ('trained',[j for j in range(x.shape[-1]) if j!=C])]:
        for fee in ([0.] if tag=='inclusive' else [0.,.01,.02,.04,.08,.16]):
            path,share=buy(items,fee)
            yield dict(site=key,width=w,menu=tag,fee=fee,use=share,
                       **assess(path-incumbent))


if __name__=='__main__':
    work,out=map(Path,sys.argv[1:])
    save(out/'surcharge.csv',(row for k in SITES for h in WIDTHS for row in test(work,k,h)))
