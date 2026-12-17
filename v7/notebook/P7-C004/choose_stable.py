"""Can a buyer find useful teachers by selecting the most repeatable?
Development reanalysis. All candidates in a menu use the same width, age and layer.
"""
from recurrence import Runs
from summary import table,interval
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
import sys

RULES=('victory','board','move','decisions','stakes','own','four','eight','pay','constrained')


def test(work):
    panel=Runs(work,'basic')
    grades=[]
    cases=[]
    averages=[]
    corrs=[]
    for size,n in enumerate(panel.n):
        for bank,limit in [('scalar',64),('mixed',66)]:
            events=[]
            for w,a,l in np.ndindex(2,2,3):
                x=panel.s[size,:,w,:limit,a,l,3]
                native=panel.d[size,:,w,:limit,a,l,7]
                price=panel.p[size,:,w,:limit,a,l].mean(-2)
                # Select on 12 earlier indices. Repeatability measured using
                # the same student training data at the two institutions.
                source=price[:12].mean(0)
                shape=x[:12,:,:4].mean(0)
                guide=source.mean(1)
                # Four clients from the first and fifth families. The balanced
                # screen uses one per family. All exploration, crossed outcomes.
                small=source[:,[0,1,48,49]].mean(1)
                balanced=source[:,::12].mean(1)
                shortlist=np.flatnonzero(shape[:,2]>=np.median(shape[:,2]))
                safe=shortlist[guide[shortlist].argmax()]
                ids=[0,*shape.argmax(0),native[:12].mean(0).argmax(),
                     small.argmax(),balanced.argmax(),guide.argmax(),safe]
                assert len(ids)==len(RULES)
                test=price[12:].mean(-1)
                utility=test.mean(0)
                out=x[12:,:,:3].mean(0)
                chan=dict(nboard=n,menu=bank,width=panel.w[w],layer=l+1,updates=panel.steps[a])
                for key,j in zip(RULES,ids):
                    grades.append(dict(**chan,method=key,choice=panel.tags[j],estimate=guide[j],
                                      payoff=utility[j],board=out[j,0],move=out[j,1],
                                      agreement=out[j,2],shortfall=utility.max()-utility[j]))
                # Correlate across candidate teachers at the same resource level.
                corrs.append(dict(**chan,**{key:spearmanr(values,utility).statistic
                                  for key,values in zip(('board','move','action','stakes','own','pay'),
                                        [*shape.T,native[:12].mean(0),guide])}))
                events.append(np.stack([test[:,ids],x[12:,ids,0],x[12:,ids,1],x[12:,ids,2]],-1))
            # Keep 12 comparisons within each independent panel paired.
            scores=np.stack(events).mean(0)
            for i,name in enumerate(RULES):
                y=scores[:,i]
                regret=scores[:,RULES.index('pay'),0]-y[:,0]
                averages.append(dict(nboard=n,menu=bank,method=name,payoff=y[:,0].mean(),
                       board=y[:,1].mean(),move=y[:,2].mean(),agreement=y[:,3].mean(),
                       **interval(regret)))
                for j,k in enumerate(panel.ids[12:]):
                    cases.append(dict(nboard=n,menu=bank,method=name,world=k,payoff=y[j,0],
                                      board=y[j,1],move=y[j,2],agreement=y[j,3],loss=regret[j]))
    for name,rows in [('policy',grades),('correlation',corrs),('units',cases),('purchase',averages)]:
        table(work,'select_'+name,rows)


if __name__=='__main__':
    test(Path(sys.argv[1]))
