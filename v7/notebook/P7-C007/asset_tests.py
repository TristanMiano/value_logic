"""Forecasts for claims, goods, and posterior interventions."""
from pathlib import Path
import sys
import numpy as np
from support import grade


def check(root):
    with np.load(root/'scratch'/'metal.npz') as z:
        x={k:z[k] for k in z.files}
    jobs=[]
    seeds=np.unique(x['seed'])
    def get(k,c='uniform',d=1,g=1200):
        sel=(x['case']==c)&(x['time']==g)&(x['day']==d)
        assert np.array_equal(np.sort(x['seed'][sel]),seeds)
        return x[k][sel][np.argsort(x['seed'][sel])].astype(float)
    def more(tag,z,a):
        jobs.append((tag,z,'>',a))
    def less(tag,z,a):
        jobs.append((tag,z,'<',a))
    assert len(seeds)==256
    more('usable',get('rich'),.985)
    more('well_placed',get('informed'),.5)
    more('gap',get('both'),.19)
    more('gap_tested',get('tested'),.10)
    more('through_time',get('tested',d=160),.08)
    more('survive',get('same',d=160),.06)
    more('reversal',get('extreme','renewed'),.032)
    more('difficulty',get('extreme','renewed')-get('extreme'),0.)
    more('busy',get('both')-get('both','equal'),.18)
    more('busy2',get('both')-get('both','allReview'),.15)
    more('access',get('both','rareReview')-get('both','equal'),.05)
    more('early',get('tested')-get('tested',g=0),.08)
    more('rotation',get('both')-get('both','trial'),.12)
    more('accurate',get('good')-get('good','closed'),.60)
    more('hidden',get('buy','closed')-get('buy'),.32)
    more('less',get('both')-get('both','closed'),.13)
    more('swap',get('swapped','reverse')-get('swapped'),.17)
    more('redeem',get('effect'),.04)
    less('protect',get('effect','credits'),-.09)
    more('protect2',get('paired','credits',160)-get('paired','equal',160),.60)
    more('lost',get('effect','renewed'),.03)
    more('prior',get('sensitive','renewed')-get('sensitive'),.04)
    more('terms',get('both','told')-get('both','posted'),.15)
    more('reversed',get('swapped','paper')-get('swapped','posted'),.15)
    grade(root,'asset',jobs,seeds)


if __name__=='__main__':
    check(Path(sys.argv[1]))
