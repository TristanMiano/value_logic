"""Fixed-history transport forecasts, including held-out misses and time blocks."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd

from book import table
from harbor import MESSAGES,CITIES
from quotes import PRICES,BUDGETS

KEYS=['city','weekday','hour','duration','reserve']


def average(f):
    for m in MESSAGES:
        f[m]=(f[m+'_d']+f[m+'_r'])/2
    return f


def periods(f):
    return {'all':f,
      'long':f[(f.weekday==1)&(f.duration==8)&(f.reserve==1)],
      'short':f[(f.weekday==0)&(f.hour==14)&(f.duration<=2)&(f.reserve<=2)],
      'single':f[(f.weekday==0)&(f.hour==14)&(f.duration==.5)&(f.reserve==0)],
      'thin':f[(f.weekday==0)&(f.hour==14)&(f.duration==4)&(f.reserve==0)],
      'deep':f[(f.weekday==0)&(f.hour==14)&(f.duration==4)&(f.reserve>=2)],
      'all_eight':f[f.duration==8]}


def test_fields(city,f,monthly,supply,quotes,licenses):
    ps=periods(f)
    a=ps['long'].mean(numeric_only=True)
    b=ps['short'].mean(numeric_only=True)
    thin,deep=(ps[t].mean(numeric_only=True) for t in ['thin','deep'])
    x=f.mean(numeric_only=True)
    results=[]
    def put(key,value,kind,limit):
        ok=value>limit if kind=='>' else value<limit
        results.append(dict(city=city,test=key,value=value,direction=kind,target=limit,cleared=int(ok)))
    put('long_private',min(a.own_d,a.own_r),'>',4)
    put('long_half',min(a.imposed_d-.5*max(a.own_d,a.selected_d),
                        a.imposed_r-.5*max(a.own_r,a.selected_r)),'>',0)
    put('short_harm',b.imposed,'<',-1)
    put('short_repair',min(b.team_d,b.team_r),'>',1)
    put('switch_time',min(a.direction-a.activity,b.activity-b.direction),'>',.5)
    put('switch_stock',min(thin.direction-thin.activity,deep.activity-deep.direction),'>',.25)
    put('order',ps['all_eight'].eval('team-unordered_team').mean(),'>',.25)
    put('context',x.team-max(x.direction,x.activity),'>',.1)
    put('strict',supply.strict.mean(),'>',.65)
    put('loss',supply.eval('trained-adapted').mean(),'>',.25)
    put('replication',monthly.eval('match-local_match').mean(),'>',.10)
    s=quotes.groupby('price').mean(numeric_only=True)
    put('select',s.loc['common','g64']-s.loc['independent','g64'],'>',.025)
    put('coverage',s.loc['opposite','one']-s.loc['common','one'],'>',.25)
    put('free',s.loc['free','one']-s.loc['opposite','one'],'>',.25)
    u=licenses[licenses.fee==2].groupby('outside').mean(numeric_only=True)
    put('join',u.loc['coin','both_votes']-u.loc['counts','both_votes'],'>',.20)
    put('net',u.loc['coin','net'],'>',.2)
    put('free_competitor',u.loc['counts','both_votes'],'<',.10)
    return results


def report(work,cities):
    def read(city,n):
        return pd.read_csv(work/'tables'/f'{city}_{n}.csv')
    grades,period,episodes,profiles,contracts,blocks=[],[],[],[],[],[]
    for city in cities:
        f=average(read(city,'harbor'))
        w=average(read(city,'weeks'))
        offices=read(city,'offices')
        a=read(city,'schools')
        b=read(city,'trials')
        l=read(city,'licenses')
        assert len(f)==len(a)==len(offices)==100 and len(w)==800 and len(l)==2800
        assert np.allclose(a.trained,f.team) and np.array_equal(f.opposite,a.dominant)
        assert np.allclose(a.private,f.own)
        assert np.allclose(w.groupby(KEYS)[list(MESSAGES)].mean().sort_index(),
            f.set_index(KEYS)[list(MESSAGES)].sort_index())
        c=a.merge(b,on=KEYS,suffixes=('','_trial'),validate='one_to_many')
        c['flip']=(c.dominant!=c.vote_opposite)*c.distinct
        c['pos']=(c.same_d+c.same_r)/2
        c['neg']=(c.opposite_d+c.opposite_r)/2
        anti=c[c.price=='opposite'].set_index(KEYS)
        for budget in BUDGETS:
            p=c['p'+str(budget)]
            c['g'+str(budget)]=p*c.test_same+(1-p)*c.test_opposite
            c['f'+str(budget)]=p*c.pos+(1-p)*c.neg
            c['mix'+str(budget)]=p*anti.pos.reindex(c.set_index(KEYS).index).values+(
                1-p)*anti.neg.reindex(c.set_index(KEYS).index).values
        score=test_fields(city,f,offices,a,c,l)
        grades.extend(score)
        print(city,sum(t['cleared'] for t in score),'/',len(score))
        for key,g in periods(f).items():
            vals=g.mean(numeric_only=True)
            period.append(dict(city=city,period=key,cells=len(g),
                          stations=g.stations.iloc[0],attempts=vals.mean_attempts,resolved=vals.moved,
                          opp=vals.opposite,**{m:vals[m] for m in MESSAGES},
                          **{m+'_'+q:vals[m+'_'+q] for m in ('team','imposed','own') for q in 'dr'}))
            for week,u in periods(w)[key].groupby('week'):
                vals=u.mean(numeric_only=True)
                blocks.append(dict(city=city,period=key,week=week,**{m:vals[m] for m in MESSAGES}))
        cols=['pilot','after','rejoin','strict','distinct','both_prefer','both_later','trained','adapted']
        profiles.append(dict(city=city,**a[cols].mean().to_dict(),
                    **offices[['training_opp','match','local_match']].mean().to_dict()))
        for price,s in c.groupby('price'):
            cols=['spend','joint','flip','one']+[m+str(z) for z in BUDGETS for m in ('g','f','mix')]
            episodes.append(dict(city=city,price=price,**s[cols].mean().to_dict()))
        for (out,fee),s in l.groupby(['outside','fee']):
            contracts.append(dict(city=city,outside=out,fee=fee,
                                  **s.iloc[:,7:].mean(numeric_only=True).to_dict()))
    for name,rows in [('transit_tests',grades),('transit',period),('transit_blocks',blocks),
                      ('transit_pilots',profiles),('transit_prices',episodes),('transit_clubs',contracts)]:
        table(work,name,rows)


if __name__=='__main__':
    report(Path(sys.argv[1]),sys.argv[2:] or CITIES)
