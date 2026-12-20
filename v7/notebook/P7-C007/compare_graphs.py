"""Empirical pressure for a hierarchy among the four numerical judgments."""
from pathlib import Path
import sys
import numpy as np
from support import grade


def check(out):
    x=dict(np.load(out/'scratch'/'ranks.npz'))
    ids=np.arange(192)
    def get(tag,k,u='ordinary',v='ordinary'):
        b=(x['task']==tag)&(x['learn']==u)&(x['test']==v)
        assert np.array_equal(x['seed'][b],ids)
        return x[k][b]
    tests=[]
    for tag in ('uniform','renewed','equal','credits','trial'):
        def r(k,v='ordinary',u='ordinary'):
            return get(tag,k,u,v)
        def more(k,v,a):
            tests.append((tag+'_'+k,v,'>',a))
        def less(k,v,a):
            tests.append((tag+'_'+k,v,'<',a))
        less('small',np.maximum(r('chain'),r('loop')),.032)
        more('exchange',r('independent')-np.maximum(r('chain'),r('loop')),.015)
        less('near',abs(r('speed')),.009)
        less('sameorder',r('same_order'),.64)
        less('top',r('same_top'),.82)
        more('improves',get('first','chain')-r('chain'),.006)
        more('leader',r('protected')-get('first','protected'),.09)
        more('edit',r('chain','crossed')-r('chain'),.002)
        more('direct',r('chain','crossed')-r('chain','crossed','crossed'),0.)
        more('switch',r('bid')-get('first','bid'),.045)
        if tag in ('uniform','renewed'):
            more('benefit',r('when'),.50)
            less('ceiling',r('when'),.69)
    for tag in ('ordered','circuit'):
        wins='chain' if tag=='ordered' else 'loop'
        loss='loop' if tag=='ordered' else 'chain'
        tests.append((tag+'_control',get(tag,loss)-get(tag,wins),'>',.003))
        assert get(tag,wins).max()<1.e-6
    assert max(x['loose'])<1.e-6
    grade(out,'ordering',tests,ids)


if __name__=='__main__':
    check(Path(sys.argv[1]))
