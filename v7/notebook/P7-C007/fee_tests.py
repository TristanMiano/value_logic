"""Forecasts for emerging plasticity and changing the direction of control."""
from pathlib import Path
import sys
import numpy as np
from support import grade


def assess(src,name='brood'):
    data = np.load(src/'scratch'/(name+'.npz'))
    tests = []
    index = np.arange(400,496)
    for n in (14,18):
        def g(task,k,gen=480):
            pick = (data['size']==n)&(data['task']==task)&(data['at']==gen)
            assert np.array_equal(data['seed'][pick],index)
            return data[k][pick].astype(float)
        def t(key,a,s,h,exact=False):
            tests.append((str(n)+'_'+key,a,s,h,exact))
        t('skill',g('steep','held'),'>',.47)
        t('change',g('steep','held')-g('steep','held',0),'>',.25)
        t('split',g('steep','split'),'>',.65,True)
        t('free',g('free','two'),'>',.8,True)
        t('fixed',g('fixed','inactive'),'>',.8,True)
        t('cost',g('steep','split')-g('high','split'),'>',.4)
        t('help',g('steep','split')-g('free','split'),'>',.5)
        t('salary',g('steep','split')-g('license','split'),'>',.10)
        t('related',g('license','split')-g('inverse','split'),'>',.2)
        t('information',g('license','split')-g('uniform','split'),'>',.2)
        t('chance',g('license','split')-g('rarely','split'),'>',.2)
        t('evidence',g('plenty','held')-g('handful','held'),'>',.065)
        t('thin',g('free','thin'),'<',.05)
        t('many',g('varied','thin')-g('free','thin'),'>',.05)
        t('read',g('free','start'),'>',.52)
        t('orient',g('steep','tilt'),'>',.42)
        t('authority',g('steep','persist'),'>',.48)
        t('shock',g('steep','opposed'),'<',-.24)
        t('hot',g('free','opposed'),'<',-.24)
        t('open',g('steep','relearn'),'>',.52)
        t('severe',g('steep','cost'),'>',.8)
        t('miss',g('steep','wasted'),'>',.20)
        t('access',g('free','wasted'),'<',.04)
        t('separate',g('free','upper')-g('steep','upper'),'>',.20)
        t('equivalent',g('steep','held')-g('free','held'),'>',-.015)
        t('equivalent2',g('steep','held')-g('free','held'),'<',.015)
        t('specialist',g('steep','expert')-g('steep','held'),'>',0.)
        t('scarce',g('handful','held')-g('handful','expert'),'>',0.)
        t('regress',g('handful','held')-g('handful','simple'),'>',.07)
        t('occupation',g('free','held')-g('free','simple'),'>',0.)
    grade(src,'charter_fee',tests,index)


if __name__=='__main__':
    assess(Path(sys.argv[1]))
