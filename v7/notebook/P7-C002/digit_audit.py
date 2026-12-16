"""Each fitted neural reader is a market. Domains, tasks and test records recur."""
from pathlib import Path
import sys

import numpy as np

from confusions import GOALS, inspect, purchase, tables
from school import save

# Ordered task pairs agreeing on one of the five wanted classes (rho = -.6).
FIRST,SECOND=np.nonzero(GOALS@GOALS.T==1.)
assert len(FIRST)==252*25


def customer(z,price,sub):
    gross=z[sub]
    buy=np.broadcast_to(np.asarray(z[sub+'_price'])>price,gross.shape)
    net=np.where(buy,gross-price,0.)
    assert np.allclose(net,net[::-1])
    return {sub+'_'+k:v for k,v in dict(
            buy=buy.mean(),value=net.mean(),loss=(net<0).mean(),
            both=(buy[FIRST]&buy[SECOND]).mean(),
            gain_both=((net[FIRST]>0)&(net[SECOND]>0)).mean(),
            split=(buy[FIRST]!=buy[SECOND]).mean()).items()}


def contracts(z,fee):
    # Same units, per downstream use. Access to a scalar recommendation included.
    hard=(z['correct']<.90)*(z['half']-fee)
    return dict(fee=fee,all_full=z['direct'].mean()-fee,
                all_half=z['half'].mean()-fee,public=hard.mean(),
                **customer(z,fee,'personal'),**customer(z,fee,'pooled'))


def cases(work,source,widths,epochs,begin,end):
    for w in widths:
        for seed in range(begin,end):
            a,b=tables(work,source,w,seed,epochs)
            z=purchase(a,b)
            key=dict(source=source,width=w,seed=seed,epochs=epochs)
            fit=dict(**inspect(work,source,w,seed,epochs),epochs=epochs,acc_old=z['correct'],
                     **{j:np.mean(z[j]) for j in ['noise','move','pooled','personal',
                         'beta','shared','personal_price','pooled_price']})
            fees=[dict(**key,**contracts(z,fee)) for fee in (5.e-6,20.e-6,80.e-6)]
            yield fit,fees


def summary(entries):
    import pandas as pd
    f=pd.DataFrame(entries)
    cols=f.select_dtypes('number').columns.difference(['width','seed','epochs','fee'])
    keys=['source','epochs','width']+(['fee'] if 'fee' in f else [])
    return f.groupby(keys)[cols].mean().reset_index().to_dict('records')


def run(work,out,panels):
    fits,fees=[],[]
    for panel in panels:
        for x,y in cases(work,*panel):
            fits.append(x)
            fees.extend(y)
    save(out/'writers.csv',fits)
    save(out/'writer_prices.csv',fees)
    save(out/'writer_pay.csv',summary(fits))
    save(out/'writer_buy.csv',summary(fees))


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]),[
        ('opt',(2,4,16,64),16,100,124),
        ('pen',(2,4,16,64),16,200,248)])
