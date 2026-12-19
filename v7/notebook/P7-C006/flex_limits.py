"""Directional tests on pairs of independently trained networks."""
from support import grade


def assess(paired,out):
    def f(arm,s=.0,t=4500):
        a=paired[(paired.arm==arm)&(paired.sigma==s)&(paired.steps==t)]
        return a.sort_values(['cohort','pair']).reset_index(drop=True)
    l,n,v,r,u,b,g,k=map(f,['linear','smooth','shift','reverse','tie','broad','labels','practice'])
    assert len(v)*4*8==len(paired)
    l2,v2,k2,g2,n2=[f(a,.2) for a in ('linear','shift','practice','labels','smooth')]
    tests=[
        ('linear',abs(l.risk-.2222),'<',.012),
        ('smooth',l.risk-n.risk,'>',.018),
        ('shift',.2222-v.risk,'>',.018),
        ('decode',v.endu-v.ageu,'>',.15),
        ('closed',l.new-v.new,'>',.14),
        ('old',v.ageq,'>',.91),
        ('switch',r.ageu-v.ageu,'>',.85),
        ('stable',v.cka,'>',.72),
        ('hidden',v.hidden,'<',.55),
        ('sacrifice',v.harm-l.harm,'>',.012),
        ('distributed',v.swapped-v.new,'>',.02),
        ('adapt',v2.risk-l2.risk,'>',.02),
        ('adapt_plain',n2.risk-l2.risk,'>',.005),
        ('exposure',v2.old_effect-v.old_effect,'>',.12),
        ('repair',v2.risk-k2.risk,'>',.02),
        ('repair_limit',k.risk-v.risk,'>',.014),
        ('loose',v.risk-b.risk,'>',.135),
        ('rich_old',b.old,'<',.004),
        ('rich_new',b.new,'<',.004),
        ('equal_use',.3125-u.risk,'>',.025),
        ('common',g.cka,'>',.88),
        ('copy',g.dependence,'>',.46),
        ('common_cost',g.harm,'>',.052),
        ('scale_risk',abs(g2.risk-g.risk),'<',.02),
        ('new_power',u.repeat-g.repeat,'>',.15),
    ]
    keys=[f'{c}-{j}' for c,j in zip(l.cohort,l.pair)]
    grade(out,'flex_tests',tests,keys)
