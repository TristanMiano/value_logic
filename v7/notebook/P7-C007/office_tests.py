"""Fresh combined deployment. Unit is a replicated set of populations."""
from pathlib import Path
import sys
import numpy as np
from support import grade


def audit(src):
    x=dict(np.load(src/'scratch'/'public.npz'))
    ids=np.unique(x['seed'])
    assert len(ids)==192
    def get(k,t='taught',age=1200):
        use=(x['task']==t)&(x['age']==age)
        assert np.array_equal(np.sort(x['seed'][use]),ids)
        return x[k][use][np.argsort(x['seed'][use])]
    tests=[]
    def more(label,a,margin):
        tests.append((label,a,'>',margin))
    def less(label,a,margin):
        tests.append((label,a,'<',margin))
    more('unseen',get('thin')-get('thin','none'),.05)
    more('scale',get('price0')-get('price0','none'),.38)
    more('consistent',get('accurate')-get('accurate','none'),.54)
    more('hold',get('open'),.99)
    more('choice',get('reverse','none')-get('reverse'),.28)
    more('rare',get('thin','rare')-get('thin','none'),.02)
    more('missing',get('price0','quarter')-get('price0','none'),.35)
    more('missing_quarter',get('small','zero')-get('small','none'),.035)
    more('good',get('thin')-get('thin','deep'),.025)
    more('learned',get('physical')-get('physical',age=0),.4)
    more('symmetric',get('receipt','dual')-get('receipt','instead'),.22)
    for label in ('receipt','fixed','free'):
        more(label,get('thin')-get('thin',label),.03)
    more('missing_anchor',get('thin')-get('thin','only'),.09)
    more('balanced',get('thin')-get('thin','flood'),.09)
    more('coherent',get('accurate','flood'),.9)
    less('wrong',get('receipt','flood'),.26)
    less('weaker',get('thin')-get('thin','whole'),0.)
    more('knowledge',get('receipt','none')-get('receipt'),.01)
    for t,b in [('bonus','paid'),('cost','debit')]:
        more(t+'_better',get('physical',t)-get('physical',b),.18)
        more(t+'_defend',get('right',t),.88)
    more('polarity',get('value','bonus')-get('value','cost'),1.35)
    more('versus_cash',get('physical','bonus')-get('physical','award'),.13)
    grade(src,'office',tests,ids)


if __name__=='__main__':
    audit(Path(sys.argv[1]))
