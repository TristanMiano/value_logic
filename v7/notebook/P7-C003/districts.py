"""Results and cross-solver check. Codex (GPT-6), P7-C003."""
import sys
from pathlib import Path
import numpy as np
from habitat import GROUPS,LABELS,PRICE,Panel
from measure import table,contrasts
from garden_vote import pairs


def data(work,j):
    q=[]
    for i in range(4):
        with np.load(work/f'district_{j}_{i}.npz') as z:
            q.append(dict(z))
    return {k:np.concatenate([a[k] for a in q]) for k in q[0]}


def ratio(a,w):
    w=w.astype(float)
    b=w*a
    estimate=b.sum()/w.sum()
    d=estimate+(pairs(b)-pairs(w)*estimate)/w.mean()
    assert abs(d.mean()-a[w>0].mean())<1.e-10
    return d


def other_solver(work):
    from cones import projection,FOUNDER,WRONG
    from gardens import simplex
    s=simplex(2)
    edges=.5*(np.roll(s,1,axis=0)-np.roll(s,-1,axis=0))
    z=np.concatenate([s,edges])
    rng=np.random.default_rng(651451)
    t=rng.uniform(.15,1.25,(100,8))
    t[:40]=WRONG+(FOUNDER-WRONG)*np.linspace(0,1,40)[:,None]
    rows=[]
    for f in [.90,.928,.929,.95]:
        p=Panel(z,s,np.ones(6)/6.,f)
        result=p.nearest(t)
        old,error,gap,_=projection(t,f)
        discrepancy=abs(p.dist(result,t)-error)
        assert discrepancy.max()<1.e-9
        rows.append(dict(binary=f,worst=discrepancy.max(),prices=abs(old-result).max(),
                   oldgap=gap,newgap=p.gap,n=len(t)))
    table(work,'district_equal',rows)


def run(work):
    a=[data(work,j) for j in range(3)]
    summaries=[]
    history=[]
    for group,row in enumerate(a):
        for prefix,f in [('',.95),('low_',.90)]:
            r={k[len(prefix):]:v for k,v in row.items() if k.startswith(prefix)}
            w=r['wrong']
            arm=lambda k:r[k][w].mean()
            summaries.append(dict(group=group,binary=f,n=len(w),wrong=w.sum(),
                clear=(r['intensity'][w]>.2).mean(),adopt=row['appointed'].mean(),
                gap=r['gap'].max(),margin=r['cap'].min(),small=r['angles'].min(),
                early_only=(r['early'][w]&~r['d6'][w]).mean(),
                late_only=(r['d6'][w]&~r['early'][w]).mean(),
                **{k:arm(k) for k in ['present','future','personal','personal2','founder',
                    'founder2','purchase','foresight','step','partial','net']},
                refused=(r['purchase'][w]&~r['foresight'][w]).mean(),
                owner=(r['personal'][w]>PRICE).mean(),
                payer=(r['founder2'][w]>PRICE).mean()))
            for tag in LABELS:
                clear=(r['intensity']>.2)&w
                history.append(dict(group=group,binary=f,tag=tag,improved=arm(tag),
                    conditional=r[tag][clear].mean() if clear.any() else np.nan,
                    harm=1.-r[tag][~w].mean(),gap=arm(tag+'_gap'),
                    material=(r[tag+'_gap'][w]>.1).mean(),cost=arm(tag+'_cost')))
    table(work,'district',summaries)
    table(work,'district_path',history)
    def key(j,n,other=None):
        q=a[j]
        z=q[n].astype(float)
        if other:
            z=z-q[other].astype(float)
        return ratio(z,q['wrong'])
    def late(j):
        q=a[j]
        return ratio(q['d6']&~q['early'],q['wrong'])
    d,e=late(0),late(2)
    se=np.hypot(d.std(ddof=1),e.std(ddof=1))/np.sqrt(len(d))
    # Use independent standard errors and conservative minimum df.
    tests=[('late',d,'>',.8),('three',key(0,'three','plain'),'>',.8),
      ('low',key(0,'low_plain'),'>',.8),('now',key(0,'purchase'),'>',.85),
      ('later',key(0,'purchase','foresight'),'>',.45),
      ('compromise',key(0,'partial'),'>',.40),
      ('distorted',key(1,'three','plain'),'>',.20)]
    from measure import interval
    from scipy.stats import t
    rows=[]
    for label,x,way,value in tests:
        item=interval(x,8)
        rows.append(dict(test=label,**item,direction=way,target=value,cleared=int(item['lower']>value)))
    half=se*t.ppf(1-.025/8,len(d)-1)
    mu=d.mean()-e.mean()
    rows.append(dict(test='different',n=len(d),mean=mu,se=se,lower=mu-half,upper=mu+half,
                    direction='>',target=.2,cleared=int(mu-half>.2)))
    table(work,'district_tests',rows)
    other_solver(work)


if __name__=='__main__':
    run(Path(sys.argv[1]))
