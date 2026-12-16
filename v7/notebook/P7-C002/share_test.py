"""Compare renewals after personal, shared and combined trials."""
from pathlib import Path
import sys

import numpy as np

from school import save
from share import estimates, PAIRS, RATES
from retainer import TRAIN, COMPARE

SOURCE=64


def evaluate(work,h):
    with np.load(work/f"retainer_shared_{h}.npz") as d:
        assert np.array_equal(RATES,d["rates"])
        cash=d["observed"]
        first=d["half"]
        outcomes=d["log"][:,:,0].mean(0,dtype=float)
        fit=d["learn"][0]
        trial=d["judge"][0]
        subscriptions=d["best"]
    advisors=np.tile(np.arange(2*PAIRS)<2*SOURCE,len(RATES))
    mu,a,n,s=estimates(cash[:,advisors],first[:,advisors])
    cash=cash[:,~advisors]
    benefit=outcomes[:,~advisors]
    # Select on centered scores. Price enters after combining.
    cash=cash-cash.mean(0)
    methods=dict(private=1.,shared=0.,half=.5,blend=a)
    groups=dict(strong=[0,1],middle=[2,3])
    groups.update({str(r):[i] for i,r in enumerate(RATES)})
    rows=[]
    panel={}
    for price in [400,1600]:
        fee=price*1.e-6*np.array([0,0,1,1])[:,None]
        after=benefit-fee
        ideal=after.argmax(0)
        for name,f in methods.items():
            choice=((1-f)*mu+f*cash-fee).argmax(0)
            if name=='private' and price==400:
                assert np.array_equal(choice,subscriptions[~advisors])
            net=after[choice,np.arange(len(choice))]
            full=(TRAIN*fit[~advisors]+COMPARE*(trial[~advisors]-fee[-1,0]/2)
                  +1024*net)/(TRAIN+COMPARE+1024)
            paid=choice>=2
            data=dict(net=net*1.e6,full=full*1.e6,pay=paid,optimal=ideal>=2,
                      wrong=paid!=(ideal>=2),same=paid==paid[np.arange(len(paid))^1],
                      regret=(after.max(0)-net)*1.e6)
            for key,idx in groups.items():
                vals={k:v.reshape(len(RATES),-1,2)[idx].mean(2) for k,v in data.items()}
                rows.append(dict(width=h,price=price,rule=name,pool=key,weight=f,
                        noise=n,spread=s,**{k:v.mean() for k,v in vals.items()}))
                panel[h,price,name,key]=vals
    return rows,panel


def compare(p):
    def test(i,name,h,price,stat,b,t,direction='gt',pool='strong'):
        x=p[h,price,'blend',pool][stat]-p[h,price,b,pool][stat]
        if stat=='pay':
            x=-x
        z=x.mean()
        se=np.sqrt(x.var(1,ddof=1).sum()/x.shape[1])/len(x)
        ok={'gt':z>t,'ge':z>=t,'abslt':abs(z)<t}
        return dict(test=i,name=name,observed=z,se=se,target=t,rel=direction,met=int(ok[direction]))
    yield test(1,'demand',8,1600,'pay','private',.10,'ge')
    yield test(1,'price',8,1600,'net','private',75)
    yield test(2,'common',8,400,'net','shared',50)
    yield test(2,'private',8,400,'net','private',-100)
    yield test(3,'other_demand',8,1600,'pay','private',.05,pool='middle')
    yield test(3,'other_price',8,1600,'net','private',40,pool='middle')
    yield test(4,'single_demand',1,400,'pay','private',.05,'ge')
    yield test(4,'single_gain',1,1600,'net','shared',80,'abslt')


if __name__=='__main__':
    work,out=map(Path,sys.argv[1:])
    findings=[]
    p={}
    for h in [1,8]:
        rows,chunk=evaluate(work,h)
        findings.extend(rows)
        p.update(chunk)
    save(out/'share.csv',findings)
    save(out/'share_test.csv',compare(p))
