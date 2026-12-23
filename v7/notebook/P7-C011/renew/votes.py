"""Committed menu comparisons with a paired challenge on grid sizes and review duration."""
from fathers import *
from constitution import game,compare_grids


def compare(key,g):
    for start in range(0,len(key),256):
        idx=slice(start,start+256)
        small={k:t[idx] for k,t in g.items()}
        for H in (1,2,12):
            for N in ([8] if H==1 else [7,8,9,16]):
                for d in compare_grids(small,'duty',N,H):
                    assert np.all(d.best>=d.smallbest-1e-12)
                    if H==1:assert not d.offer.any()
                    d['batch']=(key[idx]-SEED)//SIZE2
                    d['key']=key[idx]
                    d['n']=N
                    d['jobs']=H
                    d['tie']=d.near<1e-11
                    d['expansion']=d.net< -1e-5
                    d['costly']=d.net>1e-4
                    d['early']=d.long< -1e-6
                    # Optional private purchase against a default fine ballot or
                    # a uniform ban, in the same outcome units as the price.
                    d['chosen']=np.where(d.offer,d.net-1e-5,0.)
                    d['chosen_cash']=np.where(d.offer,d.cash-1e-5,0.)
                    d['regret']=np.maximum(d.cash-1e-5,0.)-d.chosen_cash
                    d['net_oppose']=d.offer&(d.cash<1e-5)
                    d['foregone']=(~d.offer)&(d.cash>1e-5)
                    yield d


def forecasts(x):
    a=x.loc[2,'over',8]
    b=x.loc[12,'over',8]
    c=x.loc[12,'seen',8]
    d=x.loc[12,'facts',8]
    return intervals([
        ('two',a.offer,.85),('dozen',-b.offer,-.12),('change',a.offer-b.offer,.70),
        ('benefit',a.net,.00005),('loss',-b.net,.00025),('commercial',a.denied,.07),
        ('otherway',b.choose,.07),('raw',c.offer,.62),('plugin',-d.offer,-.10),
        ('protect',c.incentive,.95)])


def execute(src,out):
    stock=np.load(src/'families.npz')
    keys=stock['keys']
    g=dict(zip(LABELS,stock['g'].astype(float)))
    data=pd.concat(compare(keys,g),ignore_index=True)
    index=['jobs','rule','n']
    b=data.groupby(index+['batch']).mean(numeric_only=True)
    m=b.groupby(level=[0,1,2]).mean()
    f=forecasts(b)
    print(f.round(8).to_string(index=False))
    print(m[['offer','expansion','net','rate','early']].round(7).to_string())
    print('ties',data.tie.sum(),'min gap',data.near.min())
    print('strong reversal',np.mean((data.query('jobs==2 and n==8 and rule=="over"').net.to_numpy()>1e-5)&
             (data.query('jobs==12 and n==8 and rule=="over"').net.to_numpy()< -1e-5)))
    out.mkdir(exist_ok=True,parents=True)
    for tag,d in [('law',m.reset_index()),('families',b.reset_index()),('predictions',f)]:
        d.to_csv(out/(tag+'.csv'),index=False,lineterminator='\n',float_format='%.12g')


if __name__=='__main__':
    execute(Path(sys.argv[1]),Path(sys.argv[2]))
