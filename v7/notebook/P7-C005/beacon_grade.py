"""Trace summaries. Population units are artificial histories conditional on the station panel."""
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from book import table,grade
from harbor import CITIES

N=192
FRESH=[z+'26' for z in CITIES]


def contrasts(b,s,t):
    by=b.groupby(['world','lesson','index']).mean(numeric_only=True)
    def teacher(world='branch',name='sparse'):
        return by.loc[(world,name)]
    one=teacher('one')
    branch=teacher()
    partner=teacher('partner')
    moved=teacher('moved')
    pc=teacher('branch','principal')
    assert np.array_equal(branch.matched,partner.matched)
    assert np.array_equal(branch.truth,partner.truth)
    assert np.array_equal(moved.base,partner.base)
    assert np.allclose(teacher('one').matched,teacher('broken').matched)
    natural=teacher('natural')
    bya=s.groupby(['shift','days','index']).mean(numeric_only=True)
    shift=bya.loc[('move',5)]
    rev=bya.loc[('reverse',1)]
    sever=bya.loc[('sever',10)]
    live=bya.loc[(['stay','reverse','move'],10,slice(None)),:].groupby(level=2).mean()
    byb=t[t.days==10].groupby(['shift','index']).mean(numeric_only=True)
    both=byb.loc['both']
    place=byb.loc['place']
    only=byb.loc['direction']
    lost=byb.loc['neither']
    return [
       ('recovery',one.matched,'>',.80),
       ('separate',one.late-one.base,'>',3.),
       ('observed',natural.late-natural.base,'<',-.15),
       ('decoy',branch.late-pc.late,'>',1.25),
       ('readout',branch.late-branch.raw,'>',.50),
       ('prediction',branch.late-teacher('branch','transfer').late,'>',-.80),
       ('dissent',pc.matched-branch.matched,'>',.02),
       ('lost_client',teacher('partner','principal').late-partner.late,'>',2.),
       ('new_lesson',moved.late-partner.late,'>',3.),
       ('move',shift.portable-shift.stored,'>',2.),
       ('reuse',shift.portable-shift.reset,'>',.50),
       ('reverse',rev.portable-rev.stay,'>',5.),
       ('private',shift.private-shift.portable,'>',.10),
       ('persistence',sever.paid,'>',.30),
       ('devalue',sever.harmed-sever.verified_harm,'>',.20),
       ('advantage',live.gated-live.proxy,'>',.25),
       ('counterexample',place.proven_gain-place.sign_only,'>',4.),
       ('two_reasons',both.proven_gain-both.gated,'>',.75),
       ('one_reason',only.adapt-only.veto,'>',.5),
       ('retire',lost.retain_proven,'<',.10),
    ]


def aggregate(f,keys):
    return f.groupby(keys,as_index=False,sort=True).mean(numeric_only=True).drop(columns=['index'],errors='ignore').to_dict('records')


def run(work,cities,n):
    def read(c,name):
        f=pd.read_csv(work/'tables'/f'{c}_{name}.csv')
        assert (f.city==c).all()
        assert np.array_equal(np.sort(f['index'].unique()),np.arange(n))
        return f
    rows,units,bills,uses,two=[],[],[],[],[]
    for c in cities:
        b,s,t=(read(c,kind) for kind in ('beacon','switch','twins'))
        assert (len(b),len(s),len(t))==(n*7*13*4,n*32,n*24)
        tests=contrasts(b,s,t)
        for index in range(n):
            units.append(dict(city=c,index=index,**{name:x.loc[index] for name,x,_,_ in tests}))
        for name,x,op,z in tests:
            rows.append(dict(city=c,test=name,n=n,mean=x.mean(),sd=x.std(),direction=op,target=z))
        bills.extend(aggregate(b,['city','world','lesson']))
        uses.extend(aggregate(s,['city','shift','days']))
        two.extend(aggregate(t,['city','shift','days']))
    m=pd.DataFrame(units).groupby('index').mean(numeric_only=True)
    family=[(name,m[name].values,op,z) for name,_,op,z in tests]
    prefix='beacon' if list(cities)==FRESH else 'pilot'
    grade(work,prefix+'_tests',family)
    table(work,prefix+'_units',units)
    table(work,prefix+'_city',rows)
    table(work,prefix+'_teaching',bills)
    table(work,prefix+'_changes',uses)
    table(work,prefix+'_twins',two)
    for kind,keys in [('beacon',['world','source','target','lesson']),
                      ('switch',['shift','days','user']),('twins',['shift','days','user'])]:
        inputs=[read(c,kind) for c in cities]
        frame=pd.concat(inputs,ignore_index=True)
        if kind=='switch':
            for k in ['static','remain','invert','replace','replace_invert']:
                frame['vote_'+k]=(frame.choice==k).astype(int)
        table(work,prefix+'_'+kind+'_buyers',aggregate(frame,keys))


def history(work):
    records=[]
    for c in [*CITIES,*FRESH]:
        f=pd.read_csv(work/'tables'/f'{c}_silence.csv')
        thin=f[(f.weekday==0)&(f.duration==4)&(f.hour==14)&(f.reserve==0)]
        for group,x in [('all',f),('thin',thin),('active',f[f.gain_act>=1])]:
            for k,g in x.groupby('model'):
                w=g.iloc[:,7:].mean().to_dict()
                records.append(dict(history=c,group=group,design=k,cells=len(g),**w))
    table(work,'silence',records)


if __name__=='__main__':
    path=Path(sys.argv[1])
    if len(sys.argv)>2:
        run(path,CITIES,24)
    else:
        run(path,FRESH,N)
        history(path)
