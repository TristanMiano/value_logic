"""Summaries and prospective intervals. The independent statistical unit is the block."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.stats import beta,t
from play import W,SMALL,LARGE,PRICE,FEE,SCHOOLS,AUDIT,TEST,HERE

PILOT=tuple(range(4,16))
FRESH=tuple(range(7100,7164))
KEY=['w','n','layer','school','lag','job']
MU=['zero','marginal','raw','random','focus','full','prior','scaled','blend']


def store(t,path):
    t.to_csv(path,float_format='%.9g',index=False,lineterminator='\n')


def merge(d,name,ids):
    pool=[]
    for k in ids:
        for w in W:
            tab=pd.read_csv(d/f'{name}_{w}_{k}.csv')
            assert (tab.block==k).all() and (tab.w==w).all()
            pool.append(tab)
    joined=pd.concat(pool,ignore_index=True)
    expected=dict(curves=32,checks=48,prices=1536)[name]
    assert len(joined)==expected*len(ids)*len(W)
    return joined


def intervals(mat,names):
    k=len(mat)
    radius=mat.std(ddof=1)*t.isf(.025/len(names),k-1)/np.sqrt(k)
    m=mat.mean()
    rows=[dict(test=i,forecast=col,minimum=bound,mean=m[col],
               lower=m[col]-radius[col],upper=m[col]+radius[col],
               pass_lower=bool(m[col]-radius[col]>bound))
          for i,(col,bound) in enumerate(names.items(),1)]
    return pd.DataFrame(rows)


def per_block(x,col,school,n=LARGE,lag=None):
    mask=(x.layer==2)&(x.school==school)&(x.n==n)
    if 'lag' in x.columns:
        mask=mask&(x.lag==lag if lag else x.lag.isin((1,8)))
    return x.loc[mask].groupby('block')[col].mean()


def checks(perf,market):
    q=pd.DataFrame()
    b={}
    def add(label,group,bound):
        q[label]=group
        b[label]=bound
    def gain(s,n=LARGE):
        return per_block(perf,'gain',s,n)
    def price(col='truth',s='win',n=LARGE,lag=None):
        return per_block(market,col,s,n,lag)
    def edge(n):
        return gain('four',n)-per_block(perf,'raw_gain','four',n)
    own=(perf.query("n==512 and layer==2 and school!='blank'")
         .groupby(['block','school']).own.mean().groupby('block').min())
    add('minimum teacher competence',own,.92)
    add('four minus win',gain('four')-gain('win'),.075)
    add('four minus repeat',gain('four')-gain('repeat'),.085)
    add('turn minus copy',gain('turn')-gain('copy'),.070)
    add('early four minus raw',edge(SMALL),.008)
    add('advantage over raw shrinks',edge(SMALL)-edge(LARGE),.012)
    add('near price',price(lag=1),.008)
    add('opposite price',price(lag=8),.005)
    add('same minus separate board opposite',price(lag=8)-price('separate',lag=8),.005)
    add('common hurdles opposite',price('same',lag=8),.0002)
    add('common minus independent hurdles opposite',price('same',lag=8)-price('independent',lag=8),.0001)
    add('win minus four price',price()-price(s='four'),.006)
    add('pupil experience increases price',price()-price(n=SMALL),.001)
    add('narrow minus wide price',per_block(market[market.w==32],'truth','win')-
        per_block(market[market.w==64],'truth','win'),.002)
    add('opposite paid share',price('focus_buy',lag=8),.50)
    add('negative action association opposite',-price('raw',lag=8),.02)
    add('focused inquiry gain',price('random_cost')-price('focus_cost'),.00045)
    add('scale old records by new exclusions',price('prior_cost')-price('scaled_cost'),.00004)
    assert q.shape==(64,18) and np.isfinite(q).all().all()
    return intervals(q,b),q.reset_index()


def decisions(pilot,fresh):
    p=pilot.groupby(KEY).agg(prior=('truth','mean'),share=('freq','mean')).reset_index()
    d=fresh.merge(p,on=KEY,how='left',validate='many_to_one')
    d['zero']=0.
    d['scaled']=d.prior*d.freq/d.share
    d['blend']=(d.scaled+d.focus)/2
    assert np.isfinite(d['scaled']).all()
    for name in MU:
        # Net fee f is uniform over [-FEE,FEE]. Mean extra earnings of an
        # observer who already knows this deployment list.
        d[name+'_cost']=((d.truth-d[name].clip(-FEE,FEE))**2 -
                         (d.truth-d.truth.clip(-FEE,FEE))**2)/(4*FEE)
        assert d[name+'_cost'].min()>=-1e-14
        d[name+'_buy']=(d[name]>PRICE)
        d[name+'_net']=(d.truth-PRICE)*d[name+'_buy']
    assert (d.loc[d.lag==8,'won']==0).all()
    return d


def stable(raw):
    raw['joint']=(raw.board>=.75)&(raw.moves>=.75)&(raw.agree>=.8)
    raw['paid']=(raw.risk<=.10)&(raw.gain_shift<=.05)
    both=raw.groupby(['w','school','varied','block'])[['joint','paid']].min()
    table=both.reset_index().groupby(['w','school','varied'])[['joint','paid']].sum()
    k=len(FRESH)
    correction=.025/(len(table)*2)
    assert len(table)*2==96
    for s in ['joint','paid']:
        r=table[s]
        table[s+'_low']=np.where(r==0,0,beta.ppf(correction,r,k-r+1))
        table[s+'_high']=np.where(r==k,1,beta.isf(correction,r+1,k-r))
        table[s+'_pass']=table[s+'_low']>.80
    prof=raw.groupby(['w','school','varied','layer'])[['board','moves','agree','risk','gain_shift']].mean()
    return table.reset_index(),prof.reset_index()


def main(root,out):
    out.mkdir(exist_ok=True,parents=True)
    development=merge(root/'pilot','prices',PILOT)
    fresh=merge(root/'fresh','prices',FRESH)
    prices=decisions(development,fresh)
    perf=merge(root/'fresh','curves',FRESH)
    raw=merge(root/'fresh','checks',FRESH)
    contrasts,units=checks(perf,prices)
    print(contrasts.to_string(index=False))
    reliability,cka=stable(raw)
    store(contrasts,out/'tests.csv')
    store(units,out/'blocks.csv')
    store(reliability,out/'reliability.csv')
    store(cka,out/'layers.csv')
    cols=['own','gain','accuracy','win','low','broader','raw_gain','raw_accuracy','raw_win']
    learn=perf.groupby(['w','n','layer','school'])[cols].mean().reset_index()
    store(learn,out/'school.csv')
    cols=['truth','won','separate','same','independent','raw','queries','freq']
    fees=prices.groupby(['w','n','layer','school','lag'])[cols].mean().reset_index()
    store(fees,out/'fees.csv')
    cols=[k+'_'+m for k in MU for m in ['cost','buy','net']]
    auctions=prices.query('n==512 and layer==2').groupby(['w','school','lag'])[cols].mean().reset_index()
    store(auctions,out/'market.csv')
    print('Profiles clearing both standards:',int((reliability.joint_pass&reliability.paid_pass).sum()))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=HERE/'local')
    p.add_argument('--out',type=Path,default=HERE/'tables')
    a=p.parse_args()
    main(a.root,a.out)
