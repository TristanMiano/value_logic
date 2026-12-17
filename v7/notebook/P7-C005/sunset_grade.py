"""Can an otherwise useful incentive be profitably withdrawn?"""
import sys
from pathlib import Path
from collections import defaultdict
import numpy as np
from book import grade,table
from sunset import PLANS,RATES
from exchange_late import FIELDS,MODES,GAPS
from gate import TITLES,ROLES

KEYS=tuple(range(501,597))
GAMES=768
SAMPLES=512


def read_pair(work,i):
    j=i+len(KEYS)
    with np.load(work/'sun'/f'{i}_{j}_{GAMES}.npz') as f:
        assert tuple(f['plans'])==PLANS
        y=f['returns'].mean(-2)
    with np.load(work/'branches'/f'{i}_{j}_{SAMPLES}.npz') as f:
        assert tuple(f['fields'])==FIELDS
        m=f['impact']
        assert m.shape==(2,2,2,len(MODES),SAMPLES,len(FIELDS))
        assert np.array_equal(m[:,0,:,2],m[:,0,:,3])
        assert (m[...,3]==abs(m[...,1]-m[...,2])).all()
        z=m.mean(-2)
    return y,z


def run(work):
    a,b=[np.stack(u) for u in zip(*(read_pair(work,i) for i in KEYS))]
    out=defaultdict(list)
    tests=[]
    def more(k,x,cut=0.):
        tests.append((k,x,'>',cut))
    def below(k,x,cut=0.):
        tests.append((k,x,'<',cut))
    for j,r in enumerate(RATES):
        for k,label in enumerate(ROLES[:2]):
            sub=a[:,j,k]
            for u,op in enumerate(PLANS):
                d=sub[:,u]-sub[:,0]
                out['policies'].append(dict(law=TITLES[r],role=label,policy=op,
                   points=sub[:,u,0].mean(),gain=d[:,0].mean(),sd=d[:,0].std(ddof=1),
                   positive=(d[:,0]>0).mean(),claims=sub[:,u,1].mean(),change=d[:,1].mean()))
            for g,n in enumerate(GAPS):
                for v,menu in enumerate(MODES):
                    z=b[:,g,j,k,v].mean(0)
                    out['forks'].append(dict(law=TITLES[r],role=label,left=n,sample=menu,
                       **dict(zip(FIELDS,z)),on_change=z[6]/z[3],on_change_opt=z[9]/z[3]))
    for k,label in enumerate(ROLES[:2]):
        def policy(x,arm=1):
            return a[:,arm,k,PLANS.index(x),0]
        more('retain_'+label,policy('retain')-policy('erase'),4.)
        more('double_'+label,policy('double')-policy('retain'))
        if k==0:
            more('drop_more',policy('at8')-policy('retain'))
            more('flip_more',policy('flip8')-policy('retain'))
            more('pair_more',policy('boost8')-policy('double'))
        else:
            below('drop_less',policy('at8')-policy('retain'),-.5)
            below('flip_less',policy('flip8')-policy('retain'),-1.)
        v=policy('retain',0)-policy('erase',0)
        more('coin_help_'+label,v)
        below('coin_small_'+label,v,.5)
    for g,left in enumerate(GAPS):
        def v(key,sample='offer',role=0,law=1):
            return b[:,g,law,role,MODES.index(sample),FIELDS.index(key)]
        t=str(left)+'_'
        main=v('both_solved')
        below(t+'overspend',main,-.20)
        more(t+'unfiltered',v('both_solved','random')-main,.20)
        more(t+'condition',v('both_solved','fair')-main,.20)
        more(t+'opponent',v('both_local')-v('rival_solved'),.12)
        more(t+'right',v('owner_opt'),.10)
        more(t+'rarely',v('change')-v('change','visited'),.25)
        if left==7:
            more('unfiltered_positive',v('both_solved','random'))
            gain=v('both_local','visited',1)
            more('less_local',gain,.2)
            more('less_adapt',gain-v('client_solved','visited',1),.1)
        for k,label in enumerate(ROLES[:2]):
            c=v('both_local','visited',k,0)
            more(t+'low_'+label,c,-.12)
            below(t+'high_'+label,c,.12)
    assert len(tests)==36
    grade(work,'sun_tests',tests,KEYS)
    for tag,rows in out.items():
        table(work,'sun_'+tag,rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
