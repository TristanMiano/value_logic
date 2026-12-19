"""Test empirical identification, recovery and real decisions on a causal change."""
import pandas as pd
from pending_trials import np, grade, table, Path, sys


def read(home,first,count,chunk):
    a=pd.concat([pd.read_csv(home/f'codings_{i}.csv') for i in range(first,first+count,chunk)])
    assert len(a)==count*40
    return a


def evaluate(home,first,count,chunk):
    d=read(home,first,count,chunk)
    t=d.groupby(['arm','age','book']).mean(numeric_only=True).drop(columns='block').reset_index()
    med=d.groupby(['arm','age','book']).median(numeric_only=True).reset_index()
    for k in ['rank','log_noise','arbitrary','hard','utility_error']:
        t['mid_'+k]=med[k]
    table(home,'pending_runs',t.to_dict(orient='records'))
    def f(k,book='local',age=32768,arm='balanced'):
        a=d[(d.book==book)&(d.age==age)&(d.arm==arm)]
        assert np.array_equal(a.block.to_numpy(),np.arange(first,first+count))
        return a[k].to_numpy(dtype=float)
    def u(k,book='local',age=32768):return f(k,book,age,'unequal')
    def early(k):return f(k,age=8)
    def growth(k):return f(k)-early(k)
    def gain(k,book='broad'):return f(k)-f(k,book)
    tests=[
        ('expert',f('ordinary'),'<',.002),
        ('improved',-growth('ordinary'),'>',.01),
        ('circles',f('closed'),'>',.80),
        ('detect',f('scalar_error'),'>',.024),
        ('explanation',f('after_clean'),'<',1.e-8),
        ('visibility',f('identified'),'>',.98),
        ('contrast',f('log_noise')-u('log_noise'),'>',.35),
        ('worse',growth('log_noise'),'>',.5),
        ('effective',growth('arbitrary'),'>',.025),
        ('long',gain('log_noise','origin'),'>',.3),
        ('greedy',gain('log_noise','greedy'),'>',.4),
        ('adaptive',f('arbitrary','random')-f('arbitrary','greedy'),'>',.01),
        ('beyond_rank',f('arbitrary','origin'),'>',.2),
        ('coverage',f('arbitrary','broad'),'<',.055),
        ('spread',f('arbitrary','repeat')-f('arbitrary','broad'),'>',.30),
        ('also_rough',f('hard','broad'),'<',.055),
        ('dual',f('hard','mixed'),'<',.04),
        ('structural',f('smooth'),'<',.012),
        ('simple_fails',f('hard_smooth')-f('hard_fused'),'>',.085),
        ('ordinary',f('hard_fused'),'<',.05),
        ('tough',f('hard_fused')-f('hard_fused','broad'),'>',.003),
        ('separating',f('repeat_error'),'>',.15),
        ('probe',f('simple_error')-f('best_error'),'>',.001),
        ('rare',u('arbitrary','broad'),'<',.075)]
    grade(home,'pending_tests',tests,list(range(first,first+count)))


if __name__=='__main__':
    evaluate(Path(sys.argv[1]),*map(int,sys.argv[2:]))
