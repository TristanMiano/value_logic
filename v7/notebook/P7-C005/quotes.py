"""What a dispatcher can infer from joint purchases or learn in a single trial."""
from pathlib import Path
import sys

import numpy as np
from scipy.special import betainc
from scipy.stats import binom

from book import table
from harbor import data, WEEKS, WEEKDAY, TEACH, DURATIONS, RESERVES

PRICES=('common','independent','opposite','free')
BUDGETS=(1,64,512,4096)


def majority(pos,neg,n):
    # P(select +), when abstentions are possible and a tie uses a fresh fair coin.
    q=float(np.clip(pos+neg,0,1))
    if q==0:
        return .5
    jj=np.arange(1,n+1)
    p=np.clip(pos/q,0.,1.)
    # with equally broken ties 2j trials have the same success chance as 2j-1
    k=(jj+1)//2
    return float(.5*(1-q)**n + binom.pmf(jj,n,q)@betainc(k,k,p))


def cdf(m,a,b):
    if m=='common':
        return np.minimum(a,b)
    if m=='independent':
        return a*b
    if m=='opposite':
        return np.maximum(0,a+b-1)
    if m=='free':
        return (a*b>0).astype(float)
    raise KeyError(m)


def message(m,x,y):
    a,b=abs(x),abs(y)
    c=cdf(m,a,b)
    if m=='free':
        return np.sign(np.sign(x)+np.sign(y))
    # tie by fair coin. One vote in the absence of the other counts fully.
    return np.sign(x)*(a-c)+np.sign(y)*(b-c)+np.sign(np.sign(x)+np.sign(y))*c


def scores(y,day):
    t=np.stack([(y<0).astype(float),-(y>0).astype(float)],axis=-1)
    train=(WEEKS<TEACH)&(WEEKDAY==day)
    test=(WEEKS>=TEACH)&(WEEKDAY==day)
    n=t.shape[1]
    xx=t[train].sum(0)
    ii,jj=np.triu_indices(n,1)
    # Average later realized service, first within week and then across weeks.
    delta=(xx[ii]-xx[jj]).T
    x,r=delta/train.sum()
    future=t[test].reshape(8,-1,n,2).mean(1)
    # pair x 2 (averaging both orderings analytically)
    v=(future[:,ii]-future[:,jj]).mean(0)
    z=np.column_stack([x,r])
    fit=(delta[0]+delta[1],delta[0]-delta[1])
    flags=np.array([1,-1])
    exact=np.sign(fit)
    def outcomes(bits,st):
        u=bits@st*(50/len(v))
        u[:,1]*=flags
        return u
    old,fresh=outcomes(exact,z),outcomes(exact,v)
    magnitudes=np.mean(abs(z),axis=0)
    g=old.mean(1)
    decisive=abs(g[0]-g[1])>1e-9
    optimal=int(g[1]>g[0]+1e-9)
    current=np.all(old>=-1e-9,axis=1)
    strict=np.all(old>1e-9,axis=1)
    assert current[optimal]
    # independent Gaussian scores at stations. Give an indifferent user a fair coin.
    rho=0.
    if np.all(np.ptp(xx,axis=0)>0):
        rho=float(np.clip(np.corrcoef(xx.T)[0,1],-1.,1.))
    pilot=1.-np.arccos(rho)/np.pi
    # Sender optimizes given a decoding relation. Each user may invert its own.
    # A strict improvement from an inversion implies the other relation is optimal.
    settle=np.where(current,[1.,0.], [0.,1.])
    ad=pilot*settle[0]+(1.-pilot)*settle[1]
    assert not (abs(ad-pilot)>1e-9 and (strict.all() or not decisive))
    tr=fresh.mean(1)
    own=50*np.sign(z)*v
    cost=25*(z**2).mean()
    row=dict(dominant=optimal,distinct=int(decisive),stable=int(current.all()),
             strict=int(strict.all()),cost=cost,frequency=magnitudes.mean(),
             pilot=pilot,after=ad,rejoin=ad*ad+(1-ad)**2,fit_same=g[0],fit_opposite=g[1],
             test_same=tr[0],test_opposite=tr[1],private=own.mean(),
             trained=tr[optimal],adapted=ad*tr[0]+(1-ad)*tr[1],
             worse_person_fit=old[1-optimal].min(),better_person_fit=old[optimal].min(),
             both_prefer=int(np.min(old[optimal]-old[1-optimal])>1e-9),
             both_later=int(np.min(fresh[optimal]-fresh[1-optimal])>1e-9))
    for i,rel in enumerate(['same','opposite']):
        row['fit_'+rel+'_d'],row['fit_'+rel+'_r']=old[i]
        row['test_'+rel+'_d'],row['test_'+rel+'_r']=fresh[i]
    details=[]
    sign=x*r
    for m in PRICES:
        q=cdf(m,abs(x),abs(r))
        pos=q[sign>0].sum()/len(v)
        neg=q[sign<0].sum()/len(v)
        if m=='common':
            assert abs((pos-neg)*50-g[0]+g[1])<1e-8
        if m=='independent' and abs(pos-neg)>1e-9:
            assert (pilot>.5)==(pos>neg)
        if m=='free':
            paid=0.
        else:
            paid=cost
        first=np.stack([message(m,x,sg*r) for sg in flags])
        fitg=outcomes(first,z)
        testg=outcomes(first,v)
        details.append(dict(price=m,spend=paid,joint=pos+neg,vote=pos-neg,
                            vote_opposite=int(neg>pos+1e-12),
                            fit_same=fitg[0].mean(),fit_opposite=fitg[1].mean(),
                            same_d=testg[0,0],same_r=testg[0,1],
                            opposite_d=testg[1,0],opposite_r=testg[1,1],
                            one=testg[optimal].mean(),
                            **{f'p{b}':majority(pos,neg,b) for b in BUDGETS}))
    return row,details


def process(work,name):
    city=data(work,name)
    rows=[]
    detail=[]
    for day in [True,False]:
        for slot in range(2):
            for h in range(len(DURATIONS)):
                for k in range(len(RESERVES)):
                    keys=dict(city=name,weekday=int(day),hour=6+slot*8,duration=DURATIONS[h],reserve=RESERVES[k])
                    a,b=scores(city.y[:,slot,:,h,k],day)
                    rows.append(dict(**keys,**a))
                    for u in b:
                        detail.append(dict(**keys,**u))
    table(work,name+'_schools',rows)
    table(work,name+'_trials',detail)
    print(name,len(rows),len(detail))


if __name__=='__main__':
    for name in sys.argv[2:]:
        process(Path(sys.argv[1]),name)
