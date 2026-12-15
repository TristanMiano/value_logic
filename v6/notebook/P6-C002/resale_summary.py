"""Prospective tests on independent runs, not on correlated sales."""
from resale_test import ARMS,START,END,output
from office_summary import load,interval
import numpy as np
from pathlib import Path
import sys


def groups(rows):
    data={}
    for name in ARMS:
        arm=[r for r in rows if r['arm']==name]
        assert [r['seed'] for r in arm]==list(range(START,END))
        data[name]={k:np.array([r[k] for r in arm]) for k in arm[0] if k not in ('seed','arm')}
    return data


def tests(data):
    a,s,e,d,b,n=[data[k] for k in ARMS]
    z=a['book_mixed']
    return [
        ('preserve',a['label_floor']>.90,.55),
        ('direct',z-d['book_mixed']>.004,.35),
        ('even',z-e['book_mixed']>.004,.30),
        ('narrow',z-n['book_mixed']>.004,.40),
        ('swap',z-s['book_mixed']>.016,.45),
        ('rescue',s['book_switch']-s['book_mixed']>.016,.45),
        ('prices',abs(a['new_price']-s['new_price'])<.0015,.50),
        ('earlier',a['main_lower']-a['main_upper']>.0005,.35),
        ('noisy',a['coarse_lower']-a['coarse_upper']>.0005,.40),
        ('fine',a['fine_upper']>=a['fine_lower'],.45),
        ('action',a['new_gain']>.006,.45),
        ('gates',a['misses']==0,.40),
        ('both',np.minimum(b['book_mixed'],b['book_equal'])>.010,.25)]


def report(data):
    cases=tests(data)
    for k,x,t in cases:
        _,lo,hi=interval(x,len(cases),True)
        print(k,int(x.sum()),round(lo,5),round(hi,5),'PASS' if lo>t else 'MISS')
    print(*ARMS)
    for metric in ['best','blind','opportunity','book_mixed','book_equal','book_switch',
        'book_replace','bid_mixed','bid_equal','label_floor','panel_gap','rms','ideal_panel',
        'main_upper','main_lower','coarse_upper','coarse_lower','fine_upper','fine_lower',
        'sale_fresh','sale_even','sale_swap','sale_direct','seen','new_price','new_max','new_gain',
        'new_ask','new_use','new_err_main','new_paid_opposite','new_paid_renamed','new_drift',
        'raw1','raw2','raw3','flipped1','flipped2','flipped3','reissue3','misses','lost_short',
        'lost_padded','four_AND','four_NAND','four_XOR']:
        print(metric,*(round(np.mean(v[metric]),6) for v in data.values()))
    for arm,v in data.items():
        print(arm,'10 50 90',*(np.round(np.quantile(v['book_mixed'],[.1,.5,.9]),5)),
              'counts',*(int(np.sum(a)) for a in [v['misses']==0,v['raw3']<.06,
                v['book_mixed']>.010,v['book_equal']>.010,
                np.minimum(v['book_mixed'],v['book_equal'])>.010]))
        assert np.max(abs(v['book_mixed']-v['book_rescue']))<1.e-8
        assert np.max(abs(v['book_switch']-v['book_lost']))<1.e-8


if __name__=='__main__':
    rows=[]
    for seed in range(START,END):
        rows.extend(load(Path(sys.argv[1])/f'resale{seed}.csv'))
    assert len(rows)==(END-START)*len(ARMS)
    g=groups(rows)
    output(Path('resale.csv'),rows)
    report(g)
