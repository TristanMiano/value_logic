"""Prospective evaluation of informed edits and disagreement over authority."""
import numpy as np
import pandas as pd

from crew import run
from stable import trial,Q,LAST,F
from market import intervals,HERE


COLUMNS=("start end take monopoly private buyers rest surplus win lose exclusive want "
         "support regret profitable change actual net sd endpoint center "
         "must robust harmed ceiling").split()
SCENARIOS={
    'half':(.5,1,0,0,-1.),
    'usual':(.63,1,0,0,-1.),
    'mid':(.75,1,0,0,-1.),
    'high':(.93,1,0,0,-1.),
    'high_equal':(.93,0,0,0,-1.),
    'high_half':(.93,1,0,0,.5),
    'half_high':(.5,1,0,0,.93),
    'half_live':(.5,1,1,0,-1.),
    'usual_live':(.63,1,1,0,-1.),
    'high_live':(.93,1,1,0,-1.),
    'high_adult':(.93,1,1,1,-1.),
    'extreme':(.99,1,0,0,-1.)}


def panel(key):
    rows=[]
    states={}
    for name,(r,sel,buy,adult,pay) in SCENARIOS.items():
        a=trial(key,r,Q,sel,buy,adult,pay)
        if name=='usual':
            y,_=run(key,w=64,m=0,fee=F)
            assert np.max(abs(a[:,16:19]-y[:,[0,2,13]]))<1e-10
        if name in ('high','half'):states[name]=a[:,16:21]
        if name in ('high_half','half_high'):
            assert np.array_equal(a[:,16:21],states[name.split('_')[0]])
        assert np.max(abs(a[:,5]+a[:,6]-a[:,7]))<1e-10
        values=dict(zip(COLUMNS,a[-LAST:].mean(0)))
        if max(r if pay<0 else pay,0)<.91:
            for col in COLUMNS[21:]:values[col]=np.nan
        assert values['take']>0
        values['dissent']=values['regret']/values['take']
        values['gain']=values['private']/values['take']
        values['trade']=values['buyers']/values['take']
        rows.append(dict(key=key,tag=name,**values))
    return rows


def grade(d):
    x={k:f.set_index('key') for k,f in d.groupby('tag')}
    a=x['half']
    m=x['mid']
    s=x['high']
    p=x['high_live']
    t=x['high_adult']
    r=x['high_half']
    tests=[
        ('half',a.surplus,'>',.002),
        ('half_live',x['half_live'].net-a.net,'>',.002),
        ('crowding',m.surplus,'<',-.009),
        ('winners',m.dissent,'<',.02),
        ('high',s.dissent,'>',.55),
        ('buy',s.gain,'>',.01),
        ('ban',s.trade,'<',-.02),
        ('majority',s.harmed,'>',.84),
        ('required',s.robust,'>',.01),
        ('bound',s.ceiling,'<',-.04),
        ('equal',s.dissent-x['high_equal'].dissent,'>',.15),
        ('swap',r.surplus-s.surplus,'>',.12),
        ('cross',x['half_high'].surplus-s.surplus,'<',-.06),
        ('always',p['take'],'>',.76),
        ('evolved',p.robust,'>',.22),
        ('drift',s.start-p.start,'>',.4),
        ('transmit',t.net-p.net,'>',.01),
        ('stress',x['extreme'].robust,'>',.12)]
    intervals(tests,'informed_tests')


if __name__=='__main__':
    data=[]
    for key in range(12700,12796):
        data+=panel(key)
        if (key-12700)%16==0:print(key,flush=True)
    frame=pd.DataFrame(data)
    frame.to_csv(HERE/'informed_units.csv',index=False,float_format='%.10g',lineterminator='\n')
    frame.drop(columns=['key']).groupby('tag').mean().to_csv(HERE/'informed_means.csv',float_format='%.10g',lineterminator='\n')
    grade(frame)
