"""Exploratory directions and implicit decompositions of study 6."""
from pathlib import Path
import sys
import numpy as np
from seller import ledger, SETTINGS, decisions
from evidence import table


def summarize(dest, start, n):
    seeds, hidden, par, fit, data = ledger(dest, start, n)
    hazards = np.array([a[0] for a in SETTINGS])[None, :, None, None]
    p = decisions(fit, hazards)
    rows = []
    for j,(s,count,arm) in enumerate(SETTINGS):
        for w,width in enumerate([16,48]):
            r = fit[:,j,w].reshape(n,3,4,2,2)[...,1]
            # D_x and H_y at fixed choices on failed records.
            d0 = r[...,2,0]-r[...,0,0]
            d1 = r[...,3,0]-r[...,1,0]
            h0 = r[...,1,0]-r[...,0,0]
            h1 = r[...,3,0]-r[...,2,0]
            q = p['swapped'][:,j,w]
            protection = p['base'][:,j,w,:,3]
            # Cost of remembering disagreement relative to erasure. Compare
            # the same calculation for inconvenience of a missing record.
            effect = r[...,1]-r[...,0]
            both = (effect[...,2]+effect[...,1]-effect[...,3]-effect[...,0])/2
            rows.append(dict(s=s,count=count,arm=arm,width=width,
                        new=q.mean(), paid=(q>0).mean(),
                        opposite=(protection<0).mean(), price=protection.mean(),
                        object_old=d0.mean(),object_new=d1.mean(),judge_shell=h0.mean(),
                        judge_cert=h1.mean(), inverse=(h0<0).mean(),
                        within=abs(d0-d1).mean(), incidence=both.mean(),
                        actualfit=abs(h1-(.4-par[:,0,None])).mean(),
                        nominal=abs(h0-(.4-par[:,0,None])).mean()))
    table(dest, 'judge_direction',rows)


if __name__ == '__main__':
    summarize(Path(sys.argv[1]), *map(int,sys.argv[2:]))
