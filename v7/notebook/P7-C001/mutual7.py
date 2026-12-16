"""How costly is disagreement on lesson identity?"""
from pathlib import Path
import sys
import numpy as np
from purpose_test import load,NAMES,PAID,C,T,WORLD,save,se

FEE=.005


def populations():
    return [(g,101,64) for g in NAMES[:2]]+[(g,6101,48) for g in NAMES[4:]]


def grouping(z,choice):
    if choice=="same":return z
    if choice=="channel":
        return np.concatenate([z[:,:C],z[:,C:].reshape(len(z),3,T,12,2).max(1)],axis=1)
    if choice=="pair":
        return np.concatenate([z[:,:C],z[:,C:].reshape(len(z),3,T//2,2,12,2).max((1,3))],axis=1)
    if choice=="paid":
        return z[:,C:]
    raise KeyError(choice)


def agreement(work,g,first,n):
    data,ceiling,levels=load(work,g,first,n)
    rows=[]
    for j,h in enumerate(levels):
        z=data[:,j,1,0,:,1]-PAID[None,:,None,None]*FEE
        for k in ("same","channel","pair","paid"):
            # Each judge can read whichever part is best within the chosen group.
            q=grouping(z,k)
            regret=q.max(1,keepdims=True)-q
            both=regret.max(-1).min(1)
            ordinary=regret.mean(-1).min(1)
            assert (ordinary<=both+1.e-12).all() and (both<=2*ordinary+1.e-12).all()
            common=(regret.max(-1)<1e-10).any(1)
            best=q.round(11).argmax(1)
            unit=ordinary.mean(1)
            any_id=(best[:,:,0]!=best[:,:,1])
            # How often does self-interested selection change if one loses a penny?
            for gap in [0.,.001,.005,.01,.02]:
                can=both<=gap+1.e-10
                rows.append(dict(game=g,n=h,rules=k,tolerance=gap,agree=can.mean(),
                       se=se(can.mean(1)),common=common.mean(),changed=any_id.mean(),
                       average=unit.mean(),avg_se=se(unit),guaranteed=both.mean(),
                       p90=np.quantile(both,.90),worst=both.max(),
                       costly=(any_id&~can).mean()))
    return rows


def report(work,out):
    save(out/"direction.csv",[r for g,i,n in populations() for r in agreement(work,g,i,n)])


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
