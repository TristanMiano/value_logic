"""Do new degrees of freedom remove pressure to pay useless costs?"""
from branch import *


def check(out,z,keys):
    c=z.set_index(['index','arm','width','age']).unstack(['arm','width','age'])
    def a(name,col='waste',w=4,t=2048):
        return c[col][name,w,t].loc[keys].values
    def gap(i,j,col='waste',w=4):return a(i,col,w)-a(j,col,w)
    s=[
        ('survive',a('muted'),'>',.28),
        ('wide',a('muted',w=16),'>',.26),
        ('without',a('locked'),'<',.07),
        ('erased',gap('tied','locked'),'>',.29),
        ('useful',a('locked','service'),'>',.69),
        ('mask',a('locked','comeback')-a('locked'),'>',.25),
        ('benefit',a('locked','remove'),'>',.00013),
        ('extra',gap('muted','neither'),'>',.13),
        ('joint',gap('cannot','neither'),'>',.12),
        ('constant',gap('constant','neither'),'>',.12),
        ('other',gap('muted','parity'),'>',.17),
        ('surprise',gap('neither','parity'),'>',.025),
        ('less',gap('muted','neither','waste',16),'>',.08),
        ('compete',gap('neither','locked'),'>',.055),
        ('grow',gap('neither','locked','high'),'>',.002),
        ('select',a('neither','consistent'),'>',.75),
        ('remove',a('neither','comeback')-a('neither'),'>',.22),
        ('cap',a('neither','service'),'>',.74),
        ('rare',a('rare','service'),'<',.10),
        ('selection',gap('neither','rare','high'),'>',.035),
        ('forced',a('neither','all'),'<',-.004),
        ('concentrate',gap('expose','muted','high'),'>',.005),
        ('sharpen',gap('expose','muted','when'),'>',.08),
        ('cost',gap('muted','expose'),'>',.065),
    ]
    grade(out,'fork_tests',s,keys)


if __name__=='__main__':
    dest=sys.argv[1]
    check(dest,*run(dest,*map(int,sys.argv[2:])))
