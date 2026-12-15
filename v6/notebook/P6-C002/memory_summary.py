"""Paired seed success rates and descriptive full distributions."""
from memory_run import METHODS,START,END,output
from office_summary import load,interval
from pathlib import Path
import sys
import numpy as np


def groups(rows):
    data={}
    for name in METHODS:
        arm=[r for r in rows if r['arm']==name]
        assert [r['seed'] for r in arm]==list(range(START,END))
        data[name]={k:np.array([r[k] for r in arm]) for k in arm[0] if k not in ('seed','arm')}
    return data


def events(data):
    k,s,f,p,b,l,c,w,r,t=[data[a] for a in METHODS]
    return [
        ('paid',k['new_gain']>.008,.65),
        ('gates',k['misses']==0,.65),
        ('depth',k['raw3']<.06,.65),
        ('unmarked',k['new_gain']-f['new_gain']>.008,.55),
        ('prices',k['new_gain']-p['new_gain']>.008,.55),
        ('match',(abs(k['seen']-s['seen'])<.001)&(abs(k['new_price']-s['new_price'])<.0015),.65),
        ('sign',k['new_gain']-s['new_gain']>.035,.65),
        ('parity',(s['raw1']-s['flipped1']>.15)&(s['flipped2']-s['raw2']>.10)&
                  (s['raw3']-s['flipped3']>.07),.60),
        ('pad',(s['lost_short']-s['lost_padded']>.015)&
               (abs(k['lost_short']-k['lost_padded'])<.004),.60),
        ('rename',(k['new_gain']-k['new_paid_opposite']>.035)&
                  (abs(k['new_paid_renamed']-k['new_gain'])<.003),.60),
        ('width',w['raw3']-r['raw3']>.025,.50),
        ('repair',r['raw3']<.06,.60)]


def report(data):
    tests=events(data)
    for name,test,cut in tests:
        y,lo,hi=interval(test,len(tests),True)
        print(name,int(sum(test)),'of',len(test),round(lo,6),round(hi,6),
              'PASS' if lo>cut else 'MISS')
    print(*data)
    for metric in ('first','seen','first_rate','seen_rate','new_price','new_gain','new_max',
                   'new_ask','new_use','new_paid_opposite','new_paid_renamed','new_reg_main',
                   'new_reg_erase','new_err_main','new_err_peak','new_drift','misses',
                   'four_XOR','four_AND','four_NAND','raw1','flipped1','raw2','flipped2',
                   'raw3','flipped3','reissue3','bid3','deep_gain','deep_max','deep_drift',
                   'cross_short','cross_left','cross_padded','lost_short','lost_padded'):
        print(metric,*(round(np.mean(z[metric]),6) for z in data.values()))
    for metric in ('raw3','new_gain'):
        print(metric,'10th / median / 90th, entire gates, four-leaf suite')
        for arm,z in data.items():
            print(arm,*(round(v,6) for v in np.quantile(z[metric],[.1,.5,.9])),
                  np.sum(z['misses']==0),np.sum(z['four_XOR']+z['four_NAND']+z['four_AND']==0))


if __name__=='__main__':
    rows=[]
    for seed in range(START,END):
        rows.extend(load(Path(sys.argv[1])/f'memory{seed}.csv'))
    assert len(rows)==(END-START)*len(METHODS)
    data=groups(rows)
    output(Path('memory.csv'),rows)
    report(data)
