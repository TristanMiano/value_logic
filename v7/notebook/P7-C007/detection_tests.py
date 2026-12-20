"""Fresh predictions before observing any thin-market response."""
from pathlib import Path
import sys
import numpy as np
from support import grade
from detect import TASKS


def audit(src):
    x=dict(np.load(src/'scratch'/'resolution.npz'))
    ids=np.unique(x['seed'])
    jobs=[]
    assert len(ids)==256
    for tag in TASKS:
        def get(k,m='fit16'):
            v=[]
            for port in (-.75,.75):
                keep=(x['task']==tag)&(x['port']==port)&(x['method']==m)
                assert np.array_equal(np.sort(x['seed'][keep]),ids)
                v.append(x[k][keep][np.argsort(x['seed'][keep])].astype(float))
            return np.mean(v,axis=0)
        def over(name,y,a,exact=False):
            jobs.append((tag+'_'+name,y,'>',a,exact))
        def below(name,y,a):
            jobs.append((tag+'_'+name,y,'<',a))
        over('price',get('both')==1,.86,True)
        over('transactions',get('trade')==1,.88,True)
        below('choice',get('c'),.014)
        if tag in ('uniform','renewed','rareReview'):
            over('richer',get('good')-get('good','alone'),.4)
            over('sign',get('trade')-get('trade','linear'),.07)
            over('refined',get('good')-get('good','fit7'),.20)
            over('middle',get('good','fit11'),.65)
            over('strict',get('identify')==1,.87,True)
        if tag in ('uniform','renewed'):
            over('lost',get('good','internal')-get('good','fit11'),.03)
    grade(src,'detection',jobs,ids)


if __name__=='__main__':
    audit(Path(sys.argv[1]))
