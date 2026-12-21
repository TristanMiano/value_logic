"""Sensitivity to sparse outcomes and random stream isolation. P7-C009."""
from pathlib import Path
import sys
import csv
import numpy as np
from common import table


def read(out,name):
    with (out/'tables'/f'{name}.csv').open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def run(out,first):
    rows=[]
    for arm in ['permission','rotation','faculty']:
        old=read(first,arm+'_tests')
        now=read(out,arm+'_tests')
        cases=read(out,arm+'_tests_units')
        for x,y in zip(now,old,strict=True):
            assert x['test']==y['test']
            key=x['test']
            report=dict(family=arm,test=key,first=y['mean'],repeat=x['mean'],
                        change=float(x['mean'])-float(y['mean']),
                        any_positive='',product_upper='')
            if key in ('previous_stamp','easy_visibility','hard_visibility','hard_indicator',
                       'give_record','learned','erased','spending','add'):
                a=np.array([float(i[key]) for i in cases])
                assert a.min()>=0 and a.max()<=1
                # Upper-tail protection for the population mean. Independent
                # case streams. Allow the same 2-sided multiplicity budget.
                t=.9
                u=-np.expm1((np.log(.025/len(now))+np.log1p(-t*a).sum())/len(a))/t
                report.update(any_positive=int((a>0).sum()),product_upper=u)
            rows.append(report)
    table(out,'gate_precision',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
