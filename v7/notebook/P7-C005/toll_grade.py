"""Event frequency and returns to purchasing a signal. P7-C005."""
import sys
import numpy as np
from toll import load, Pool, LEVELS, DATA, ESTIMATES
from book import table,grade


def orders(x,price=.5,speed=1.,menu='site'):
    """Payoffs per 1000 dispatches. The price is per contract in those units."""
    L=10
    if menu=='site':
        mask=slice(0,L+1)
    elif menu=='index':
        # Private rival or cheap summary. Same price for each.
        mask=slice(None)
    elif menu=='code':
        # Payment per alphabet bit. Give an executable log its exact valuation.
        mask=slice(None)
    else:
        raise ValueError(menu)
    arms=x[...,mask].copy()*speed**2
    charges=np.full(arms.shape[-1],price,dtype=float)
    if menu=='code':
        arms[...,-1]=0.
        # conditional fixed length, ceil(log2(max possible subrows within original bill))
        pool=Pool()
        bits=np.array([int(max(np.bincount(pool.old[np.unique(a,return_index=True)[1]]))-1).bit_length()
                      for a in pool.options])
        charges=price*bits
        charges[-1]=price*L
    charges[0]=0.
    effects=arms[...,:1]-arms-charges
    # Repeated names cannot create selection weight for one report.
    buy=effects[...,0,:].argmax(-1)
    pred=np.take_along_axis(effects[...,0,:],buy[...,None],axis=-1)[...,0]
    net=np.take_along_axis(effects[...,1,:],buy[...,None],axis=-1)[...,0]
    best=effects[...,1,:].max(-1)
    return buy,pred,net,best


def score(work):
    keys=range(101,613)
    x=load(work,keys)
    buy,pred,net,best=orders(x)
    assert np.allclose(x[...,3,-1],0,atol=1.e-10)
    def joint(level,size,s):
        return (buy[:,:,size,level]==s).all(axis=1)
    def avg(level,size):
        return net[:,:,size,level].mean(1)
    def gap(level,size,preferred,alternate):
        return (x[:,:,size,level,1,alternate]-x[:,:,size,level,1,preferred]).mean(1)
    tests=[
        ('one_low',joint(0,0,1),'>',.64,True),
        ('one_high',joint(0,1,1),'>',.78,True),
        ('two',joint(1,1,2),'>',.33,True),
        ('decline',joint(2,1,0),'>',.65,True),
        ('gain_low',avg(0,0),'>',1.9),
        ('gain_high',avg(0,1),'>',4),
        ('gain_next',avg(1,1),'>',.65),
        ('experience',avg(1,1)-avg(1,0),'>',.4),
        ('little',avg(2,1),'<',.04),
        ('front',gap(0,1,1,2),'>',1),
        ('turn',gap(1,1,2,1),'>',.5),
        ('raw',gap(0,0,1,-1),'>',.85)]
    grade(work,'timely',tests,keys)

    pool=Pool()
    rows=[]
    for i,n in enumerate(DATA):
        for h in LEVELS:
            z=x[:,:,i,h]
            assert z.shape==(512,2,4,len(pool.options))
            for j,name in enumerate(pool.names):
                gain=z[...,0]-z[...,j]
                rows.append(dict(n=n,reserve=h,arm=name,
                         **{k:gain[:,:,m].mean() for m,k in enumerate(ESTIMATES)},
                         rent=gain[:,0,1].mean(),dock=gain[:,1,1].mean(),
                         loss=z[:,:,1,j].mean(),lowest=np.quantile(gain[:,:,1],.1)))
    table(work,'timely_rules',rows)
    summary=[]
    choices=[]
    for menu in ('site','index','code'):
        for fee in (.1,.5,1.,2.,4.):
            if menu!='site' and fee not in (.1,.5,1.):
                continue
            for speed in (1.,.5,.25,0.):
                if speed<1 and (menu!='site' or fee!=.5):
                    continue
                f,p,g,b=orders(x,fee,speed,menu)
                for i,n in enumerate(DATA):
                    for h in LEVELS:
                        pick=f[:,:,i,h]
                        match=pick[:,0]==pick[:,1]
                        on=pick!=0
                        val=g[:,:,i,h]
                        expensive=val<0
                        bought=on.sum()
                        tag=dict(menu=menu,fee=fee,speed=speed,n=n,reserve=h)
                        summary.append(dict(**tag,pay=on.mean(),both=on.all(1).mean(),
                            same=(on[:,0]&match).mean(),decline=(~on).all(1).mean(),
                            net=val.mean(),expect=p[:,:,i,h].mean(),possible=b[:,:,i,h].mean(),
                            gainers=(val>0).mean(),losers=expensive.mean(),
                            bad_per_sale=expensive.sum()/bought if bought else '',
                            lower_decile=np.quantile(val,.1)))
                        if fee==.5 and speed==1.:
                            for j in range(11 if menu=='site' else len(pool.options)):
                                choices.append(dict(**tag,arm=pool.names[j],
                                    rent=(pick[:,0]==j).mean(),dock=(pick[:,1]==j).mean(),
                                    joint=(pick==j).all(1).mean()))
    table(work,'timely_market',summary)
    table(work,'timely_choice',choices)


if __name__=='__main__':
    score(sys.argv[1])
