"""Read atomic ledger results. Unit is a matched seed."""
from ledger_run import ARMS,START,END,output
from office_summary import interval,load
import numpy as np
import sys
from pathlib import Path


def groups(rows,verify=True):
    data={}
    for arm in ARMS:
        v=[r for r in rows if r['arm']==arm]
        if verify:
            assert [r['seed'] for r in v]==list(range(START,END))
        data[arm]={k:np.array([r[k] for r in v]) for k in v[0] if k not in ('arm','seed')}
    return data


def checks(d):
    a,w,b,r,t,u,c,l,o=[d[k] for k in ARMS]
    return [
        ('paid',a['center_gain'],.0038,1),
        ('move',a['center_plan'],.00065,-1),
        ('action',a['center_use'],.00065,-1),
        ('caution',a['null_stop'],.90,1),
        ('invert',(a['A_invert']-a['A_live'])-(a['C_invert']-a['C_live']),.025,1),
        ('reenter',w['after']-b['after'],.015,1),
        ('net_reentry',b['center_gain']-w['center_gain'],.0008,1),
        ('transfer',a['alt_gain'],.0007,1),
        ('stakes',a['after']-t['after'],.004,1),
        ('reversal',u['high_correct']-a['high_correct'],.25,1),
        ('option',u['room_gain']-u['room_first'],.0002,1),
        ('lookahead',u['center_gain']-u['now_gain'],.000025,1),
        ('uncommon',a['rare']-u['rare'],.10,1),
        ('method',l['center_star']-l['center_gain'],.0001,-1)]


def report(d):
    targets=checks(d)
    for k,v,y,sign in targets:
        mean,lo,hi=interval(v,len(targets))
        ok=(lo>y if sign==1 else hi<y)
        print(k,*(round(x,8) for x in (mean,lo,hi)),'PASS' if ok else 'MISS')
    print(*ARMS)
    for k in d[ARMS[0]]:
        print(k,*(round(a[k].mean(),7) if k in a else '-' for a in d.values()))


if __name__=='__main__':
    rows=[]
    for seed in range(START,END):
        rows.extend(load(Path(sys.argv[1])/f'ledger{seed}.csv'))
    d=groups(rows)
    output(Path('ledger.csv'),rows)
    report(d)
