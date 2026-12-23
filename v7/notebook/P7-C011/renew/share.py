"""Apply the conditional sale forecast to new transactions."""
from exchange import *


def score(x):
    b=x.loc[(4096,'opposite')]
    d=x.loc[(65536,'opposite')]
    f=x.loc[(256,'opposite')]
    return intervals([
          ('dual',b.worth_joint,.12),('transfer',b.worth_trade,.46),
          ('extra',b.worth_trade-b.worth_joint,.29),
          ('sign',b.worth_joint-x.loc[(4096,'same')].worth_joint,.11),
          ('second',b.worth_joint-x.loc[(4096,'other')].worth_joint,.045),
          ('large',d.worth_joint,.36),
          ('secondlarge',d.worth_joint-x.loc[(65536,'other')].worth_joint,.21),
          ('more',d.worth_joint-f.worth_joint,.32),
          ('value',d.worth,30.e-6),('use',f.better_trade-f.worth_trade,.10)])


def records(src):
    for i in range(2,SIZE2,2):
        yield from cycle(src,i,i+1,6110191+i)


if __name__=='__main__':
    src,out=map(Path,sys.argv[1:])
    data=pd.concat(records(src),ignore_index=True)
    assert len(data)==LENGTH*15*3*4
    g,h=summarize(data)
    d=score(g)
    data['missing']=data.coverage<32
    counts=data.groupby(['kind','n']).missing.sum()
    print(d.to_string(index=False))
    print(h[['coverage','alone','keep','worth_joint','worth_trade','better_trade']].to_string())
    print(counts)
    for name,y in [('sale',g.reset_index()),('purchases',h.reset_index()),('terms',d),('miss',counts.reset_index())]:
        y.to_csv(out/(name+'.csv'),index=False,lineterminator='\n',float_format='%.12g')
