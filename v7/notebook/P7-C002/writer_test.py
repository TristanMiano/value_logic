"""Locked prediction audit and paired stability by training seed."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from school import save


def evaluate(out):
    f=pd.read_csv(out/'writers.csv')
    g=pd.read_csv(out/'writer_prices.csv',float_precision='round_trip')
    f=f[f.source=='pen'].sort_values(['width','seed'])
    g=g[(g.source=='pen') & (g.fee==.00002)].sort_values(['width','seed'])
    assert len(f)==len(g)==192
    assert (f[['width','seed']].values==g[['width','seed']].values).all()
    def x(a,wide=False):
        return a.values.reshape(2,2,48)[int(wide)].mean(0)
    W=lambda a:x(a,True)
    outrows=[]
    def add(j,name,values,target,rel='>='):
        good=lambda v:v>=target if rel=='>=' else v<=target if rel=='<=' else v>target
        outrows.append(dict(test=j,measure=name,mean=values.mean(),goal=target,
                            rel=rel,met=int(good(values.mean())),seeds=int(good(values).sum()),
                            se_seed=values.std(ddof=1)/np.sqrt(len(values))))
    add(1,'accuracy',W(f.correct)-x(f.correct),.20)
    add(2,'base',x(f.base),.001)
    add(2,'base_less_5x_full',x(f.base-5*f.direct),0.)
    add(3,'direct_small',x(f.direct),1.e-5)
    add(3,'direct_wide',W(f.direct),5.e-6,'<=')
    add(4,'replay_wide',W(f.replay),0.,'>')
    add(4,'net_gain_wide_before_fees',W(f.direct),0.,'<=')
    add(5,'pooled_advantage',x(f.pooled-f.direct),2.e-6)
    add(6,'personal_net',x(g.personal_value),5.e-6)
    add(6,'personal_difference',x(g.personal_buy)-W(g.personal_buy),.25)
    add(7,'both',x(g.personal_both),.25)
    add(7,'shortfall',x(g.personal_both-g.personal_gain_both),.10)
    add(8,'public_vs_pooled',x(g.public-g.pooled_value),-1.e-5)
    add(8,'public_vs_full_wide',W(g.public-g.all_full),0.)
    save(out/'writer_test.csv',outrows)


if __name__=='__main__':
    evaluate(Path(sys.argv[1]))
