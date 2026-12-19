"""Blind forecasts of scope changes and incurred loss."""
from recheck import *


def tests(out,z,keys):
    def pick(reader,field='wrong',share=None,kind='shift',w=16,t='mature'):
        rows=z[(z['read']==reader)&(z.kind==kind)&(z.model==t)&(z.width==w)]
        if share is not None:rows=rows[rows.share==share]
        return rows.groupby('index')[field].mean().loc[keys].values
    fixed='frozen'
    curve='own'
    scaled='fit_scaled'
    both='shape'
    stats=[
        ('private',pick(fixed,share=0.),'>',.78),
        ('secret',pick(fixed,share=1.),'<',.18),
        ('unequal',pick(fixed,share=0.)-pick(fixed,share=1.),'>',.68),
        ('matched',pick(fixed,'agrees',share=.75),'>',.80),
        ('rate',pick(fixed,'gain',share=1.),'>',.05),
        ('misread',pick(fixed,'gain',share=.1),'<',-.03),
        ('reject_theory',pick(fixed,'proper',share=.5),'>',.42),
        ('withdraw',pick(fixed,'proper',share=.1),'<',.025),
        ('reliability',pick(fixed)-pick(curve),'>',.28),
        ('vote',pick(curve,'gain'),'>',.013),
        ('share',pick(curve,'gain')-.72*pick(curve,'ceiling'),'>',0.),
        ('simple',pick('copy','loss')-pick(curve,'loss'),'<',.0004),
        ('taught',pick(curve)-pick(scaled),'>',.045),
        ('carry',pick('fit')-pick(scaled),'>',.36),
        ('recognize',pick(scaled),'<',.095),
        ('earned',pick(scaled,'gain')-.90*pick(scaled,'ceiling'),'>',0.),
        ('data',pick(both,'loss'),'<',.0018),
        ('complement',pick(scaled,kind='inside'),'<',.04),
        ('general',pick(scaled,kind='broad'),'<',.017),
        ('early',pick(scaled,t='early')-pick(scaled),'>',.025),
        ('clearer',pick(fixed)-pick(fixed,t='early'),'>',.18),
        ('pilot',pick(scaled,w=4),'<',.12),
        ('cost',pick(scaled,'fixed_loss'),'>',.014),
    ]
    grade(out,'role_vote',stats,keys)


if __name__=='__main__':
    out=sys.argv[1]
    tests(out,*run(out,*map(int,sys.argv[2:])))
