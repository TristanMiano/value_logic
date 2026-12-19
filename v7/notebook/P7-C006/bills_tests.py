"""Match the physical action when different constituencies price it."""
from bills import *


def check(out,z,units):
    x=z.set_index(['index','task','design','bits','method']).unstack(
        ['task','design','bits','method'])
    def a(t='mixed',method='same',field='wrong',env='equal',r=10):
        return x[field][t,env,r,method].loc[units].values
    stats=[
        ('clamp',a(field='feasible'),'>',.82),
        ('paired',.5*(a('flat','ordinary')+a('cliff','ordinary')),'>',.36),
        ('remedy',.5*(a('flat')+a('cliff')),'<',.035),
        ('stable',a('ordinary','ordinary'),'<',.045),
        ('mixed',a('mixed','ordinary'),'>',.26),
        ('decision',a(),'<',.035),
        ('bill',a('mixed','ordinary','loss')-a(field='loss'),'>',.004),
        ('cheap',a(r=7),'<',.16),
        ('accuracy',a(r=7)-a(),'>',.045),
        ('better',a(r=14),'<',.003),
        ('importance',a(env='high'),'>',.46),
        ('small',a(env='low'),'>',.25),
        ('fix_h',a(method='known',env='high'),'<',.09),
        ('fix_l',a(method='known',env='low'),'<',.025),
        ('transmit',a(field='err',env='high'),'<',.02),
        ('difference',a(env='high')-a(field='err',env='high'),'>',.46),
        ('receipts',a(env='high',field='loss')-a(env='high',field='price_loss'),'>',.012),
        ('neglect',a('ordinary','censor','err')-a('ordinary','same','err'),'>',.023),
        ('stress',a('ordinary','censor','absolute'),'>',.003),
        ('improve',a('mixed','known','wrong','high',14),'<',.012),
    ]
    grade(out,'ballot_tests',stats,units)


if __name__=='__main__':
    out=sys.argv[1]
    check(out,*run(out,*map(int,sys.argv[2:])))
