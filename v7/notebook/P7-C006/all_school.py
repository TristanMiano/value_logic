"""Unrestricted opportunity audit. Search only after both earlier panels."""
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from itertools import combinations
from seats import PICKS,CLIENT,PLAN
import seat_search as search
from support import np,Path,table
from audience import inputs,primary
import sys
import csv


def cover(a):
    # Max common increase in all three returns when the original point has no cost.
    b=np.column_stack((-a.T,np.ones(3)))
    out=[]
    for i,x in enumerate(PLAN@a[PICKS]):
        res=linprog(np.r_[np.zeros(72),-1.],b,-x,np.r_[np.ones(72),0.][None],[1.])
        assert res.success
        hit=np.flatnonzero(res.x[:72]>1.e-7)
        out.append(dict(menu=i,increase=-res.fun,schools=' '.join(map(str,hit)),
                        shares=' '.join(format(res.x[k],'.9g') for k in hit)))
    return out


def short(a,allowed):
    out=set()
    for task in combinations(range(26),3):
        x=a[:,task]
        hull=ConvexHull(x)
        for ids,eq in zip(hull.simplices,hull.equations):
            if min(eq[:3])>0. and set(ids)<=allowed:
                out.add((tuple(sorted(ids.tolist())),task))
    return out


def screen(path):
    mats=[primary(inputs(path,k,3600,384)) for k in (8,12)]
    with (path/'tables/seats_teachers.csv').open() as f:
        labels=list(csv.DictReader(f))
    allowed=set(k for k in range(72) if min(float(t['all_layers']) for t in labels if int(t['school'])==k)>.90)
    grids=[m.mean(0) for m in mats]
    rows=[]
    for n,a in zip((8,12),grids):
        rows.extend(dict(size=n,**z) for z in cover(a[:,CLIENT]))
    table(path,'cover_check',rows)
    both=short(grids[0],allowed)&short(grids[1],allowed)
    search.IDS=np.arange(72)
    rec=[]
    for ids,task in sorted(both):
        plan,b=search.joint_walk(np.stack([a[:,task][list(ids)] for a in grids]))
        if b<.001:continue
        h=[search.calculations(z[:,:,task],ids,plan) for z in mats]
        score=min(min(t['charge'],t['floor'],t['weight']) for t in h)
        rec.append((score,ids,task,plan,h))
    print('available',len(both),'above .001',len(rec))
    for r in sorted(rec,reverse=True)[:6]:
        score,ids,task,plan,h=r
        print(round(score,6),ids,task,'prices',np.round([[t[i] for i in ('price','charge','weight','floor')] for t in h],5).ravel(),plan.round(5).ravel())


if __name__=='__main__':screen(Path(sys.argv[1]))
