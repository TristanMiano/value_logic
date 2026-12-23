"""Fresh paired populations deciding after anticipating other revisions."""
from pressure import *
from scipy.stats import t as student

TRIALS=tuple(range(746000,746128))
TESTS=[
    ('demand_two',1,.50),
    ('demand_ten',-1,-.65),
    ('fixed_two',-1,-.10),
    ('move_birth',1,.20),
    ('nearly_same',-1,.055),
    ('higher_cost_gain',1,.00010),
    ('mutate_reverse',1,.15),
    ('all_ban',1,.50),
    ('all_pledge',1,.002),
    ('trapped',1,.24),
    ('restored',-1,.06),
    ('judge_two',1,.20),
    ('judge_switch',-1,-.0005),
]

FIELDS=['birth','minor','major','low_edit','high_edit','fitness','personal','ban',
        'pledge','replace','hold','wide','locked_both']


def row(seed,r,d,step,reset,start):
    a,b=[choices(r,c,d) for c in [2,10]]
    h=settle(seed,(a[:,0]+b[:,0])/2,step,reset,start)
    p=h[-20:].ravel()
    low,high=a[p],b[p]
    # Price to bind the whole class to the old rule, conditional on district.
    veto=(low[:,4]+high[:,4]-low[:,0]-high[:,0])/2
    # Price for a unanimous class decision to choose the socially best
    # adjustment or retain the old rule and avoid the fee.
    pledge=(low[:,6]+high[:,6]-low[:,0]-high[:,0])/2
    # Give no one access to the privately optimal replacement.
    lock=(a[:,4]+b[:,4])/2
    robust=settle(seed,lock,step,reset,start)
    return dict(zip(FIELDS,[
       GRID[p].mean(),low[:,2].mean(),high[:,2].mean(),
       low[:,1].mean(),high[:,1].mean(),
       (low[:,0]+high[:,0]).mean()/2,
       (low[:,3]+high[:,3]).mean()/2,
       veto.mean(),pledge.mean(),
       ((low[:,2]+high[:,2])/2-GRID[p]).mean(),
       lock[robust[-20:]].mean(),
       (GRID[p]>.45).mean(),
       ((b[robust[-20:],4]-b[robust[-20:],0]>.00002)&(b[robust[-20:],3]>.00002)).mean()
    ])),p


def test_one(seed):
    items={}
    history=[]
    for prefix,r in [('bridge',.16),('judge',.32)]:
        for cost,d in [('small',.05),('big',.14)]:
            for name,sd,restore,init in [('base',.008,.03,0),('steep',.063,.03,0),
                                       ('a',.008,0.,1),('b',.008,0.,2),
                                       ('a3',.008,.03,1),('b3',.008,.03,2)]:
                if prefix=='judge' and name!='base':
                    continue
                z,i=row(seed,r,d,sd,restore,init)
                items[prefix,cost,name]=z
                history.append(dict(seed=seed,field=prefix,cost=cost,mode=name,**z))
                if (prefix,cost,name)==('bridge','small','base'):
                    f=choices(.16,2,.14)[:,1]-choices(.16,2,.05)[:,1]
                    assert np.max(f)<=1.e-12
                    fixed=f[i].mean()
    l,h=[items['bridge',cost,'base'] for cost in ['small','big']]
    a,b=[items['judge',cost,'base'] for cost in ['small','big']]
    def cohort_gap(lo,hi):
        return abs(items['bridge','small',hi]['birth']-items['bridge','small',lo]['birth'])
    return history,dict(
       demand_two=h['low_edit']-l['low_edit'],
       demand_ten=h['high_edit']-l['high_edit'],
       fixed_two=fixed, move_birth=h['birth']-l['birth'],
       nearly_same=abs(h['minor']-l['minor']),
       higher_cost_gain=h['fitness']-l['fitness'],
       mutate_reverse=h['low_edit']-items['bridge','big','steep']['low_edit'],
       all_ban=h['locked_both'],
       all_pledge=h['pledge'],
       trapped=cohort_gap('a','b'),
       restored=cohort_gap('a3','b3'),
       judge_two=b['low_edit']-a['low_edit'],
       judge_switch=b['fitness']-b['hold'])


def run():
    units=[]
    by={}
    for seed in TRIALS:
        z,q=test_one(seed)
        units.append(dict(seed=seed,**q))
        for state in z:
            idx=tuple(state[i] for i in ['field','cost','mode'])
            by.setdefault(idx,[]).append([state[k] for k in FIELDS])
    n=len(units)
    lim=student.ppf(1-.025/len(TESTS),n-1)
    a=[]
    for name,s,t in TESTS:
        z=np.array([x[name] for x in units])
        half=z.std(ddof=1)*lim/np.sqrt(n)
        a.append(dict(test=name,n=n,mean=z.mean(),low=z.mean()-half,high=z.mean()+half,
                      direction='>' if s>0 else '<',target=t,hit=int(s*(z.mean()-t)>half)))
    out=ROOT/'tables'
    out.mkdir(exist_ok=True)
    table(out,'strategic_tests',a)
    table(out,'strategic_units',units)
    table(out,'strategic_worlds',[dict(zip(['field','cost','mode',*FIELDS],
        [*idx,*np.mean(states,0)])) for idx,states in by.items()])
    print(sum(z['hit'] for z in a),len(a))


if __name__=='__main__':
    run()
