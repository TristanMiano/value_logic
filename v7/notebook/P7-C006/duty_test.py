"""Independent population tests."""
from duties import *


def tests(out,z,units):
    panel=z.set_index(['index','width','spread','age']).unstack(['width','spread','age'])
    def a(field,w=16,r=1.,t=3072):
        return panel[field][w,r,t].loc[units].values
    def change(field,u=256):
        return a(field)-a(field,t=u)
    stats=[
        ('career',change('high'),'>',.020),
        ('appears',change('when'),'>',.12),
        ('useless',change('bare'),'>',.01),
        ('mistakes',change('useless'),'>',.05),
        ('cost',a('waste'),'>',.00008),
        ('bids',a('claim'),'>',.72),
        ('standalone',a('claim',r=0.),'<',.05),
        ('mid',a('claim',4,.5),'<',.22),
        ('uptake',a('claim',4)-a('claim',4,.5),'>',.52),
        ('matched',a('when')-a('flat'),'>',.15),
        ('persists',a('escape'),'>',.15),
        ('people',a('claim')-a('nouse'),'>',.6),
        ('specific',a('when')-a('bare'),'>',.13),
        ('switch',a('shared'),'<',-.004),
        ('private_gain',a('lone'),'>',.003),
        ('payoff',a('high')-a('outside'),'>',.036),
        ('leave',a('account')-a('high'),'>',.005),
        ('width',a('high')-a('high',0),'>',.02),
        ('shallow',a('high')-a('high',4),'>',.001),
        ('value',a('peak_material')-a('peak_feedback'),'>',.05),
        ('direct',a('peak_same')-a('peak_feedback'),'>',.035),
        ('reversal',a('peak_feedback',0)-a('peak_material',0),'>',.125),
        ('half',a('peak_feedback',4,.5)-a('peak_material',4,.5),'>',.05),
        ('predict',a('peak_feedback')-a('peak_quadratic'),'>',.02),
        ('private',a('peak_opposite',r=0.)-a('peak_feedback',r=0.),'>',.2),
        ('limited',a('ordinary_feedback')-a('ordinary_quadratic'),'>',.005),
    ]
    grade(out,'duty_tests',stats,units)


if __name__=='__main__':
    out=sys.argv[1]
    tests(out,*run(out,*map(int,sys.argv[2:])))
