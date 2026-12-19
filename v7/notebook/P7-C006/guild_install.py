"""Agents choosing a change in judgment before learning their personal cost."""
from support import np,Path,grade,table
from guild_price import B,N,OWN,offer,seed_once,outcome,optimum,minimize_scalar,njit
import sys

FEE=.0005


def terms():
    policies=optimum()
    fair=policies['fair']
    collective=minimize_scalar(lambda p:.5*p**2-p*offer(p),bounds=(0,1),
                              method='bounded',options=dict(xatol=1.e-12)).x
    return dict(**policies,group=collective)


@njit(cache=True)
def ballots(seed,normal,common,solo,ages):
    # Sample one representative in each of many independent pilot markets,
    # or access records of everyone in those same markets. All decisions
    # use actual service counts. Average analytically over one's own cost.
    np.random.seed(seed)
    idx=0
    t=np.zeros((2,4))
    z=np.zeros((len(ages),2,6))
    for k in range(ages[-1]):
        for j in range(2):
            p=normal if j==0 else common
            # k0 enrollees in founding occupation, k1,k2 the new available others
            k0=np.random.binomial(N,p)
            k1=np.random.binomial(N,OWN)
            k2=np.random.binomial(N,OWN)
            v1=np.random.binomial(160,(k0/N)*(k2/N))/160.
            v2=np.random.binomial(160,(k0/N)*(k1/N))/160.
            a=np.random.binomial(N,OWN+.5*B*v1)/N
            b=np.random.binomial(N,OWN+.5*B*v2)/N
            part=np.random.binomial(1,k0/N)
            paid=part*np.random.binomial(1,a*b)
            total=paid+np.random.binomial(k0-part,a*b)
            t[j,0]+=part
            t[j,1]+=paid
            t[j,2]+=k0
            t[j,3]+=total
        if k+1==ages[idx]:
            for l in range(2):
                raw=B*t[0,2*l+1]/max(1.,t[0,2*l])
                change=B*t[1,2*l+1]/max(1.,t[1,2*l])
                gain=common*change-normal*raw-.5*(common**2-normal**2)
                alone=(solo-normal)*raw-.5*(solo**2-normal**2)
                z[idx,l,0]=raw
                z[idx,l,1]=change
                z[idx,l,2]=gain
                z[idx,l,3]=alone
                z[idx,l,4]=1.*(gain>FEE)
                z[idx,l,5]=1.*(alone>FEE)
            idx+=1
    return z


def batch(seed):
    plans=terms()
    results=[]
    for key,p in plans.items():
        for ledger in [64,0]:
            z=seed_once(seed,p,22,ledger=ledger)
            results.append(dict(index=seed,plan=key,ledger=ledger,cut=p,
                                premium=p-offer(p),price=offer(p),**outcome(z)))
    # Ballots have an independent archive. The judge receives only empirical
    # rates and operating thresholds, not the formula used for validation.
    base,x=plans['fair'],plans['group']
    y=offer(base)+x-offer(x)
    solo_gain=(y-base)*offer(base)-.5*(y*y-base**2)
    common_gain=x*offer(x)-base*offer(base)-.5*(x**2-base**2)
    checks=[8,128,1024]
    z=ballots(5000000+seed,base,x,y,np.array(checks))
    trials=[]
    for i,t in enumerate(checks):
        for j,source in enumerate(['sample','public']):
            p,q,g,c,both,alone=z[i,j]
            paid=both*(common_gain-FEE)
            loss=alone*(solo_gain-FEE)
            cross=both*(solo_gain-FEE)
            trials.append(dict(index=seed,source=source,tests=t,low=p,high=q,
                          low_error=abs(p-offer(base)),high_error=abs(q-offer(x)),
                          est=g,solo_est=c,common=both,single=alone,right=both*(1-alone),
                          gain=paid,personal=loss,misread=cross,
                          adoption=both*(x-offer(x))))
    return results,trials


def menus(plans):
    rows=[]
    base=plans['fair']
    for tag,p in plans.items():
        h=offer(p)
        keep=2*B*OWN**2*(p-base)
        rows.append(dict(plan=tag,p=p,service=h,premium=p-h,
                    material=p*h-.5*p*p,spend=p*(p-h),
                    distinct=.5*(p-h)**2,gross=keep,
                    posted_gain=keep-p*(p-h),personal_gain=keep-.5*(p-h)**2))
    return rows


def run(out,first,n,workers):
    import pandas as pd
    from concurrent.futures import ProcessPoolExecutor
    units=np.arange(first,first+n)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        report=list(pool.map(batch,units.tolist(),chunksize=8))
    a=Path(out)
    a.mkdir(parents=True,exist_ok=True)
    x=[]
    for i,(tag,keys) in enumerate([('cohorts',['plan','ledger']),('choice',['source','tests'])]):
        frame=pd.DataFrame([v for lines in report for v in lines[i]])
        frame.to_csv(a/(tag+'.csv'),index=False)
        avg=frame.drop(columns='index').groupby(keys,sort=False).mean().reset_index()
        table(out,'launch_'+tag,avg.to_dict('records'))
        x.append(frame)
    table(out,'launch_bills',menus(terms()))
    return x,units


if __name__=='__main__':run(sys.argv[1],*map(int,sys.argv[2:]))
