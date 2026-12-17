"""Sensitivity to the number of stable candidates granted a trial."""
from recurrence import Runs
from summary import table,interval
from pathlib import Path
import numpy as np
import sys


def grade(work):
    p=Runs(work,'basic')
    details,units=[],[]
    for j,n in enumerate(p.n):
        for name,t in [('scalar',64),('mixed',66)]:
            for col,typ in enumerate(['board','move','student']):
                for sz in [1,2,4,8,16,32,t]:
                    batch=[]
                    for w,a,l in np.ndindex(2,2,3):
                        benefit=p.p[j,:,w,:t,a,l].mean((-1,-2))
                        prior=benefit[:12].mean(0)
                        scores=p.s[j,:,w,:t,a,l,3,:3]
                        best=prior.argmax()
                        ids=np.argsort(-scores[:12,:,col].mean(0),kind='stable')[:sz]
                        h=ids[prior[ids].argmax()]
                        gain=benefit[12:,h]
                        error=benefit[12:,best]-gain
                        price=scores[12:,h,2]-scores[12:,best,2]
                        batch.append(np.stack([gain,error,price,scores[12:,h,2],
                                               np.full(12,h==best)],-1))
                    g=np.stack(batch).mean(0)
                    row=dict(size=n,menu=name,criterion=typ,shortlist=sz)
                    details.append(dict(**row,payoff=g[:,0].mean(),agreement=g[:,3].mean(),
                                    change=g[:,2].mean(),same=g[:,4].mean(),**interval(g[:,1])))
                    for idx,v in zip(p.ids[12:],g):
                        units.append(dict(**row,world=idx,loss=v[1],gain=v[0],change=v[2]))
    table(work,'select_limits',details)
    table(work,'select_sensitivity',units)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
