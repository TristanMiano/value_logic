"""Read paired development histories and the stranger's test."""
from pathlib import Path
import sys
import numpy as np
from cohorts import ARMS
from private_prices import probes,transfer,equal
from measure import contrasts,table
from recover_tests import pair


def err(y):
    return .5*abs(y-1/3).sum(axis=-1)


def price(s):
    q,e = probes(s)
    a,b = equal(s)
    x=transfer(s,0)
    y=transfer(s,1)
    sign=(x<-.015)&(y>.015)
    return dict(tv=err(e),middle=e[:,1],last=e[:,2],
        concentrate=-a.mean(axis=1),equalize=b.mean(axis=1),
        magnitude=(abs(a.mean(axis=1))+abs(b.mean(axis=1)))/2,
        buy=sign,bid=np.var(s,axis=1)*.5)


def pooled(s):
    off,on=s[:,0],s[:,1]
    u=probes(off)[0]
    v=probes(on)[0]
    z=np.maximum(u/.8+v-u,0.)
    return np.where(z.sum(axis=-1,keepdims=True)>0,
                    z/np.maximum(1e-15,z.sum(axis=-1,keepdims=True)),1./3)


def run(work):
    rows,clients,critical,distributions = [],[],{},[]
    for arm in ARMS:
        bank=np.load(work/f'cohort_{arm}.npz')
        data=bank['scores']
        signals=[]
        for j,style in enumerate(('blocks','mixed')):
            s=data[:,j,-1]
            u=price(s[:,0])
            actual=price(s[:,1])
            combo=pooled(s)
            rate=bank['records'][:,j,-1]
            rows.append(dict(arm=arm,history=style,**{k:v.mean() for k,v in u.items()},
                commissioned_error=actual['tv'].mean(),
                commissioned_c=actual['concentrate'].mean(),
                commissioned_e=actual['equalize'].mean(),
                combined_error=err(combo).mean(),terms=rate[:,0].mean(),
                gated=rate[:,1].mean(),tables=rate[:,2].mean(),
                pair_offer=u['buy'].reshape(-1,2).all(axis=1).mean()))
            for k in range(7):
                y=bank['records'][:,j,k]
                t=price(data[:,j,k,0])
                distributions.append(dict(arm=arm,history=style,age=k+1,
                    gated=y[:,1].mean(),table=y[:,2].mean(),bid=t['bid'].mean(),
                    buy=t['buy'].mean(),c=t['concentrate'].mean(),e=t['equalize'].mean()))
            critical[arm,j]=u
            signals.append(u['buy'].astype(float))
        # Each program is separately offered to a third party at the
        # same rate. Paired founders define the independent group.
        saving=(signals[0]-signals[1])/6
        clients.append(dict(arm=arm,sensitivity=signals[0].mean(),false=signals[1].mean(),
            hit=.5*(1+signals[0]-signals[1]).mean(),gross=saving.mean(),
            net=saving.mean()-.02,v_pair=saving.mean()-1/9,regret=1/6-saving.mean()))
    u,v = [critical['priced',j] for j in range(2)]
    B = (u['buy']*1.-v['buy'])/6
    # Also report the first partner alone to remove any ambiguity in
    # the prospectively named individual presenter.
    cases = [
        ('concentrate',pair(u['concentrate']),'>',.028),
        ('equalize',pair(u['equalize']),'>',.028),
        ('mixed',pair(v['magnitude']),'<',.008),
        ('both',u['buy'].reshape(-1,2).all(axis=1),'>',.75),
        ('private',pair(u['tv']-v['tv']),'>',.20),
        ('dear',pair(critical['dear',0]['magnitude']),'<',.012),
        ('stranger',pair(B-1/9),'>',.020),
        ('free',pair(np.maximum(critical['free',0]['bid'],
                                 critical['free',1]['bid'])),'<',.0001)]
    tally=contrasts(work,'cohort_tests',cases)
    print(sum(x['cleared'] for x in tally),'of',len(tally),'first only',B[::2].mean()-1/9)
    table(work,'cohort_results',rows)
    table(work,'cohort_client',clients)
    table(work,'cohort_change',distributions)


if __name__=='__main__':
    run(Path(sys.argv[1]))
