"""Prospective paid switching, mistaken defense, and direct repair."""
from pathlib import Path
import sys
import numpy as np
from support import grade


def vote(src):
    with np.load(src/'scratch'/'vote.npz') as f:
        q = {k:f[k] for k in f.files}
    jobs = []
    ids = np.arange(600,680)
    for size in [10,22]:
        for label,new in [('pupil','orphan'),('leader','local')]:
            def get(key,m=16,who=label):
                s = (q['size']==size)&(q['count']==m)&(q['task']==who)
                assert np.array_equal(q['seed'][s],ids)
                return q[key][s]
            def add(tag,x,d='>',a=0.):
                jobs.append((f'{size}_{label}_{tag}',x,d,a))
            def credit(tag,x,a):
                add(tag,x,'>',a)
            credit('swap',get('known')-get('last'),.035)
            credit('choice',get('fit')-get('only'),.065)
            credit('priced',get('fit_both'),.45)
            credit('change',get('fit_both',64)-get('fit_both',4),.20)
            credit('scarce',get('fit_mistake',4),.015)
            credit('repair',get('fit_mistake',4)-get('fit_mistake',64),.01)
            credit('actual',get('fit')-get('raw'),.045)
            credit('prior',get('prior')-get('raw'),0.)
            credit('test',get('fit')-get('prior'),0.)
            credit('extra',get('fit')-get('two'),0.)
            credit('relearn',get('full')-get('fit'),.045)
            credit('common',get('own')-get('fit'),-.02)
            credit('transfer',get('fit',16,new)-get('only',16,new),.06)
            credit('rich',get('fit',16,'rich')-get('fit'),0.)
            add('together',get('fit_both',16,'rich'),'<',.05)
    grade(src,'choice',jobs,ids)


if __name__=='__main__':
    vote(Path(sys.argv[1]))
