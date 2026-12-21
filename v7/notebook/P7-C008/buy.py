"""Prospective college comparisons (P7-C008)."""
import sys
from pathlib import Path
import pandas as pd
import numpy as np
from evidence import grade


def assess(dest, lo, count):
    z = pd.read_csv(dest / 'tables' / 'all_lessons.csv')
    assert len(z) == count * 15 * 13 and z.seed.nunique() == count
    idx = z.set_index(['m','n','teacher','t','seed']).sort_index()
    def x(teacher='init_random', t=0., field='gain', a=64, b=64):
        return idx.loc[(a,b,teacher,t)][field].loc[lo:lo+count-1].to_numpy()
    def reward(t):
        return x('average', t) - x('fact', t)
    tests = [
        ('mixture',x(field='mix'),'>',.91),
        ('repeats',x(field='agreement'),'>',.89),
        ('beats_one',x()-x('fact'),'>',.23),
        ('costly',x(field='expensive'),'>',.9),
        ('cheap_truth',x(field='fact',a=8),'>',.86),
        ('cheap_interest',x(field='interest',b=8),'>',.86),
        ('pulls_apart',x(field='agreement')-x(field='agreement',b=8),'>',.25),
        ('same_kind',x('init_job',0.,'interest',b=8),'>',.985),
        ('vulnerable',x('selected',0.,'knows',b=8),'<',.1),
        ('recharge',x('selected',1.,'knows',b=8)-x('selected',0.,'knows',b=8),'>',1.7),
        ('before',reward(.36),'>',.015),
        ('after',reward(.44),'<',-.035),
        ('mixed_persists',x(t=.44,field='mix'),'>',.84),
        ('loses',x('fact',.6)-x(t=.6),'>',.23),
        ('via_one_task',x('init_job',.6)-x('free',.6),'>',.21),
        ('exceeds_start',x('init_job',.6)-x('job',.6),'>',.55),
        ('recovered',x('init_job',.6,'fact'),'>',.98),
        ('seeded_bid',x('selected',.6,'buy')-x('free',.6,'buy'),'>',.44),
        ('repair_gain',x('selected',.6,'net')-x('free',.6,'net'),'>',.09),
        ('ignorance',x('selected',0.,'knows')-x('selected',1.,'knows'),'<',-1.2),
        ('opposite',x('selected',0.,'blind')-x('selected',1.,'blind'),'>',.22),
        ('winner',x('selected',1.)-x('free',1.),'>',.34)]
    assert len(tests)==22
    grade(dest, 'college_tests',tests, np.arange(lo, lo+count))


if __name__ == '__main__':
    assess(Path(sys.argv[1]), *map(int,sys.argv[2:]))
