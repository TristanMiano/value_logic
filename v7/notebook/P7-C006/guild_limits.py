"""Test individual response to common change, with experience held fixed."""
from guild_install import *


def check(out,panel,seeds):
    x=panel[0].set_index(['index','plan','ledger']).unstack(['plan','ledger'])
    y=panel[1].set_index(['index','source','tests']).unstack(['source','tests'])
    def h(key,what='live',k=64):return x[what][key,k].loc[seeds].values
    def c(what,which='public',k=1024):return y[what][which,k].loc[seeds].values
    def mean(key):return .5*(h(key,'first',64)+h(key,'first',0))
    x0='fair'
    low='posted'
    high='personal'
    cap='posted_max'
    allin='personal_max'
    tests=[
        ('unilateral',c('single'),'<',.005,True),
        ('both',c('right'),'>',.93,True),
        ('archive',c('right')-c('right','sample'),'>',.30),
        ('mature',c('right')-c('right',k=8),'>',.25),
        ('solo_error',c('single','sample'),'>',.08,True),
        ('price',c('gain'),'>',.00065),
        ('cost',c('misread'),'<',-.0016),
        ('member',mean('group')-mean(x0),'>',.00065),
        ('free',mean(x0),'>',.014),
        ('forecast',c('high_error'),'<',.0015),
        ('reachable',h(allin),'>',.80,True),
        ('break_even',h(allin)-h(cap),'>',.43),
        ('supplier',h(high)-h(low),'>',.23),
        ('overreach',mean(high)-mean(x0),'<',-.037),
        ('sponsors',h(high,'pair')-h(x0,'pair'),'>',.12),
        ('externality',h('group')-h(x0),'>',.008),
        ('audit',h(x0)-h(x0,k=0),'>',.095),
        ('replace',h(x0)-h(low,k=0),'>',.065),
        ('sacrifice',mean(allin),'<',-.098),
    ]
    grade(out,'launch_tests',tests,seeds)


if __name__=='__main__':
    out=sys.argv[1]
    check(out,*run(out,*map(int,sys.argv[2:])))
