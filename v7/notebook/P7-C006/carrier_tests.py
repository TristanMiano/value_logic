"""Limits for the one-message prospect."""
from support import Path,grade,np
import sys
import pandas as pd


def main(out,start,n):
    keys=list(range(start,start+2*n,2))
    data=pd.concat([pd.read_csv(Path(out)/'carry'/(str(i)+'.csv')) for i in keys])
    def select(p=.5,r=0,d=3,t=480000):
        z=data[(data.prob==p)&(data.stick==r)&(data.width==d)&(data.steps==t)]
        return z.set_index('index').loc[keys].reset_index()
    rare=select(.36)
    often=select(.64)
    fair=select()
    linked=select(.5,.55)
    coupled=select(.36,.55)
    rich=select(.5,.55,6)
    short=select(.5,.55,3,24000)
    tests=[
        ('order',rare.old,'>',.99),
        ('goods',often.goods,'>',.99),
        ('old_value',rare.value/rare.best,'>',.98),
        ('new_value',often.value/often.best,'>',.98),
        ('switch',select(.53).goods-select(.47).goods,'>',.6),
        ('certified',rare.certified-often.certified,'>',.95),
        ('tie',fair.gap,'<',.003),
        ('tie_span',fair.aligned,'<',.60),
        ('tie_diff',fair.difference,'>',.23),
        ('acquired',linked.cka,'>',.98),
        ('competence',linked.value-short.value,'>',.018),
        ('agreement',linked.aligned-fair.aligned,'>',.40),
        ('transfer',fair.difference-linked.difference,'>',.22),
        ('blended',abs(linked.ac-.5),'<',.023),
        ('dependence',linked.old_effect,'>',.22),
        ('more_harm',linked.bad-fair.bad,'>',.012),
        ('less_error',coupled.certified-rare.certified,'<',-.095),
        ('cost',coupled.price,'>',.065),
        ('interference',coupled.revive,'>',.075),
        ('cause',coupled.old_effect,'>',.10),
        ('new_cost',rich.price,'<',.001),
        ('repair',linked.certified-rich.certified,'>',.47),
        ('audit',abs(coupled.other-coupled.old_effect),'<',.004),
        ('repair_cause',rich.old_effect,'<',.002),
        ('reconstruct_1',rich.old,'>',.995),
        ('reconstruct_2',rich.goods,'>',.995),
        ('both_cases',select(.36,0.,6).goods-rare.goods,'>',.98),
        ('both_control',select(.64,0.,6).old-often.old,'>',.98)
    ]
    grade(out,'carry_tests',tests,keys)


if __name__=='__main__':main(sys.argv[1],*map(int,sys.argv[2:]))
