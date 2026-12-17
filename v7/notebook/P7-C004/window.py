"""Price ranges that allow a strict renewable convention without forced service."""
from commission import prices,DUE,CHANGE,KEYS
from incumbent import MENU
from separate_grade import files
from summary import interval,table
import numpy as np
from pathlib import Path
import sys


def check(y,m,w,j):
    d=1.-m[j,j]
    assert d>0
    begin,end=prices(y,m,j)
    outside=(y[:,j].min()-DUE)/d
    roof=min(end,outside)
    reform=max(begin,((y[:,j]-DUE-w)/d).max())
    # Re-evaluate at probes on either side of boundaries and a fixed grid.
    pts=[.001,.002,.005,.01,.02,.04,.08,.16,.32]
    for p in [begin,end,outside,reform]:
        if p>0 and np.isfinite(p):
            pts.extend([p+1.e-7,p*.99999])
    for p in pts:
        r=y[:,j]-DUE-p*d
        confirmed=(r>0.).all()
        for h in MENU['open']:
            if h!=j:
                after=y[:,h]-p*(1.-m[[h,j],[j,h]])
                confirmed=confirmed and (after<r).all()
        assert bool(confirmed)==(begin<p<roof)
        assert bool(confirmed and (w>r).all())==(reform<p<roof)
    assert np.isfinite([begin,roof,reform]).all()
    return begin,roof,reform,float(roof<end),outside


def main(work):
    records,rows,stats=[],[],[]
    for n in (8,12):
        db=list(files(work,n,KEYS))
        for j in (4,7):
            for shared,index in [(0,0),(256,-1)]:
                label=dict(nboard=n,arm=j,shared=shared)
                out=[]
                for k,(g,v,pub) in zip(KEYS,db):
                    a,b,c,exit_cap,participate=check(g[index],v[index],pub[1,2]-CHANGE,j)
                    item=dict(open_at=a,close_at=b,reform_at=c,limited=exit_cap,
                              possible=int(b>a),both=int(b>c),length=max(b-a,0.),
                              reform_length=max(b-c,0.),outside=participate)
                    records.append(dict(**label,world=k,**item))
                    out.append(item)
                for key in out[0]:
                    vals=np.array([x[key] for x in out])
                    stats.append(dict(**label,metric=key,median=np.median(vals),**interval(vals)))
                for fee in [.002,.005,.010,.020,.040,.080,.160,.320,.640]:
                    good=np.mean([v['open_at']<fee<v['close_at'] for v in out])
                    joint=np.mean([v['reform_at']<fee<v['close_at'] for v in out])
                    rows.append(dict(**label,price=fee,renew=good,better=joint))
    table(work,'window',stats)
    table(work,'window_units',records)
    table(work,'window_rates',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
