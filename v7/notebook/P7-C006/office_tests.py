"""Ordinary service or a persistent preference for connected clients?"""
from office_read import *


def score(home,first,count,batch):
    a,q=read(home,first,count,batch)
    dump(home,a,q)
    def act(tag,m,world=0,load=1,t=-1):return a[tag][:,world,load,m,t]
    def price(tag,m,world=0,load=1,t=-1):
        return q[tag][:,world,load,[2,4,8].index(m),t]
    def backlog(m,c=0,b=1):return act('queue',m,c,b)
    def harm(m,j=2,c=0,b=1):return backlog(m,c,b)/backlog(j,c,b)-1.
    def voice(tag,c=0,b=1,t=-1):return price(tag,4,c,b,t)
    jobs=[
        ('useful',harm(1),'>',.12),
        ('tighter',harm(1,b=2),'>',.22),
        ('overload',backlog(4,b=2),'<',125),
        ('forecast',harm(2,8),'<',.04),
        ('informed',harm(2,3),'<',.02),
        ('dual',harm(4),'<',.06),
        ('dual_real',harm(4),'>',.005),
        ('excess',harm(4,8,b=2),'<',.10),
        ('self',harm(6,4,b=2),'>',.15),
        ('ignorance',harm(7,2,3),'>',.035),
        ('patience',harm(10,b=2),'>',.04),
        ('reverse',harm(5,4),'>',.001),
        ('trigger',act('against_routed',4,load=0)-act('against_routed',4,load=2),'>',.05),
        ('raw_known',price('cycle',8),'>',.90),
        ('raw_learned',price('cycle',2),'>',.90),
        ('raw_active',voice('cycle'),'>',.90),
        ('known_direct',price('voice',8),'<',.005),
        ('starts_equal',voice('voice',t=0),'<',.005),
        ('misattribution',price('paid',2,t=0),'>',.80),
        ('mechanical',price('paid',2),'<',.05),
        ('residual',voice('paid'),'>',.90),
        ('direct',voice('voice'),'>',.90),
        ('separate',voice('voice',c=1),'<',.02),
        ('no_hold',voice('voice',c=2),'>',.80),
        ('heterogeneous',voice('voice',c=3),'>',.10),
        ('social',voice('fixed'),'>',.08),
        ('invariant',voice('fixed',b=2),'>',.08),
        ('challenge',voice('override'),'>',.16),
        ('identified',voice('deprice'),'<',.01),
        ('travel',voice('forecast'),'<',.01),
        ('better',voice('simple')-voice('forecast'),'>',.09),
        ('cost_error',price('naive',2)-price('deprice',2),'>',.07),
        ('symmetric',voice('project'),'>',.08)]
    grade(home,'regulate_tests',jobs,list(range(first,first+count)))


if __name__=='__main__':
    score(Path(sys.argv[1]),*map(int,sys.argv[2:]))
