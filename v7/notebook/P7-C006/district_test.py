"""Do neighboring constituencies reveal the missing stakes?"""
from district import *


def tests(out,z,units):
    x=z.set_index(['index','model','bits','method']).unstack(['model','bits','method'])
    def a(label='double',tag='choose',field='wrong',bits=14):
        return x[field][label,bits,tag].loc[units].values
    e=[
        ('one',a('single'),'<',.008),
        ('rank',a('double','two'),'<',.010),
        ('adaptive',a(),'<',.015),
        ('independent',a('double','same')-a(),'>',.065),
        ('miss',a('double','one')-a(),'>',.03),
        ('pivot',a('double','first')-a('double','two'),'>',.013),
        ('resolution',a(bits=10)-a(),'>',.038),
        ('visible',a(field='detected'),'>',.75),
        ('learn',a(field='detected')-a(field='detected',bits=10),'>',.65),
        ('rare',a('band',field='detected',bits=10),'<',.01),
        ('easy',a('band','one',bits=10),'<',.065),
        ('limit',a('band','two',bits=10)-a('band','one',bits=10),'>',.002),
        ('choice',a('double','two',bits=10)-a('double','one',bits=10),'<',-.01),
        ('guard',a('local','two'),'<',.025),
        ('alias',a('local','two','tricked'),'>',.76),
        ('forfeit',a('local','two','miss'),'>',.025),
    ]
    grade(out,'district_tests',e,units)


if __name__=='__main__':
    out=sys.argv[1]
    tests(out,*run(out,*map(int,sys.argv[2:])))
