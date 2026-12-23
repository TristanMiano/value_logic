"""Frozen 16 contrasts. Use new short output directories."""
from passes import *
import sys
from scipy.stats import t


def contrast(d):
    def at(a,col):
        return d[d.arm==a].set_index('seed')[col].sort_index()
    def gap(a,b,col):
        return at(a,col)-at(b,col)
    return [
    ('youth',gap('both','selected','p'),.11),
    ('late',gap('selected','both','adult'),.11),
    ('change',gap('both','private','pay'),.20),
    ('conserve',gap('copy_sel','copy','adult'),.06),
    ('less',gap('private','both','w'),.17),
    ('more',gap('copy_sel','copy','w'),.17),
    ('paid',gap('both','copy_sel','pay'),.80),
    ('cash',gap('original_cash','both','surplus'),.03),
    ('believer',gap('copy_sel','copy_cash','surplus'),.45),
    ('stake',gap('selected','no_stake','p'),.12),
    ('selection',at('copy_sel','b'),0.),
    ('transmission',-at('copy_sel','c'),.0006),
    ('fee_young',gap('original_cash','dear_original','surplus'),.17),
    ('fee_late',gap('dear_copy','copy_cash','surplus'),.35),
    ('resistance',gap('copy_sel','dear','w'),.10),
    ('drift',gap('copy_sel','drift','w'),.15)
    ]


def report(tests):
    out=[]
    for label,x,limit in tests:
        assert x.index.is_unique and np.all(np.isfinite(x))
        n=len(x)
        e=t.ppf(1-.025/len(tests),n-1)*x.std()/np.sqrt(n)
        out.append(dict(test=label,n=n,mean=x.mean(),low=x.mean()-e,high=x.mean()+e,
                        target=limit,pass_test=int(x.mean()-e>limit)))
    return pd.DataFrame(out)


def routine(out):
    out=Path(out)
    out.mkdir(exist_ok=True,parents=True)
    arms=dict(**MAIN,dear_original=dict(sel=True,edit=True,fix=0.,f=.45),
        dear_copy=dict(sel=True,edit=True,carry=True,fix=0.,f=.45),
        dear=dict(sel=True,edit=True,carry=True,f=.45),
        drift=dict(sel=2,edit=True,carry=True))
    rows=run(range(110001,110129),arms,bins=[(0,1),(0,100),(100,200),(200,300),(300,400),(400,500),(500,600)])
    assert len(rows)==128*len(arms)*7
    assert rows[rows.end==1].groupby("seed").p.std().max()<1.e-10
    rows.to_csv(out/'history.csv',index=False,lineterminator='\n',float_format='%.10g')
    rows.groupby(['arm','start','end']).mean().drop(columns='seed').to_csv(out/'mean.csv',lineterminator='\n',float_format='%.10g')
    last=rows[rows.start==500]
    last.to_csv(out/'end.csv',index=False,lineterminator='\n',float_format='%.10g')
    tests=contrast(last)
    assert all(len(x)==128 for _,x,_ in tests)
    results=report(tests)
    results.to_csv(out/'tests.csv',index=False,lineterminator='\n',float_format='%.10g')
    print(results.round(6).to_string(index=False))


if __name__=='__main__':
    routine(sys.argv[1])
