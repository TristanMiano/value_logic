"""Paired checks on the number of checks, the choice of issue, and price."""
import sys
from pathlib import Path
import numpy as np
from support import grade


def check(dest):
    with np.load(dest/'scratch'/'timing.npz') as z:
        x={k:z[k] for k in z.files}
    tests=[]
    ids=np.arange(700,764)
    for n in (8,24):
        def get(k,l='actor',t='both',p=.08,w=64):
            use=((x['price']==p)&(x['size']==n)&(x['model']==l)&(x['width']==w)&(x['task']==t))
            assert np.array_equal(x['seed'][use],ids)
            return x[k][use].astype(float)
        def over(tag,v,m):
            tests.append((f'{n}_{tag}',v,'>',m))
        def less(tag,v,m):
            tests.append((f'{n}_{tag}',v,'<',m))
        over('later',get('late')-get('earliest'),.022)
        over('timing',get('late')-get('force'),.055)
        over('who',get('accuracy'),.53)
        over('know',get('accuracy','exact')-get('accuracy'),.19)
        over('acting',get('late','clairvoyant')-get('late','manager'),.135)
        less('offer',abs(get('late','manager')-get('late')),.03)
        for t in ('goal','power'):
            def y(k,l='actor',p=.08):
                return get(k,l,t,p)
            over(t+'_free',y('extra'),.01)
            over(t+'_costly',y('late',p=.02)-y('without',p=.02),.0025)
            over(t+'_two',y('two',p=.02),.14)
            over(t+'_attend',y('two','poor')-y('two'),.035)
            over(t+'_accurate',y('two','exact')-y('two'),.01)
            over(t+'_scale',y('two','large')-y('two'),.08)
            over(t+'_correction',y('two','poor')-y('two','scaled'),.06)
            over(t+'_pay',y('late','scaled')-y('late','poor'),0.)
            over(t+'_loss',y('late')-y('late','large'),0.)
            for left,right in [('actor','large'),('poor','scaled')]:
                np.testing.assert_allclose(y('pair',left),y('pair',right),atol=1.e-8)
                np.testing.assert_allclose(y('route',left),y('route',right),atol=1.e-8)
    grade(dest,'occasion',tests,ids)


if __name__=='__main__':
    check(Path(sys.argv[1]))
