"""Probe stability and recovery. No score on fresh agents before freezing these."""
from pathlib import Path
import numpy as np
import sys
from support import grade


def audit(src):
    x=dict(np.load(src/'scratch'/'tremble.npz'))
    ids=np.unique(x['seed'])
    tests=[]
    for tag in ('uniform','renewed','trial','credits'):
        def get(plan='care',p=.01,k='good'):
            ys=[]
            for h in (-.75,.75):
                use=(x['task']==tag)&(x['p']==p)&(x['plan']==plan)&(x['port']==h)
                assert np.array_equal(np.sort(x['seed'][use]),ids)
                ys.append(x[k][use][np.argsort(x['seed'][use])])
            return np.mean(ys,axis=0)
        def over(t,v,m):
            tests.append((tag+'_'+t,v,'>',m))
        if tag in ('uniform','renewed'):
            over('loss',get('many',0)-get('many'),.5)
            over('perfect',get('many',0)-get('care',0),.025)
            over('gain',get()-get('many'),.42)
            over('rerun',get()-get('few'),.37)
            over('choice',get(k='trade')-get('many',k='trade'),.09)
            over('erode',get()-get(p=.04),.17)
            over('rescue',get('all',.04)-get('many',.04),.23)
        if tag=='trial':
            over('unknown',get('many',0)-get('physical',0),.55)
            over('misjudge',get('physical',0,'c')-get('many',0,'c'),.058)
        over('probes',get(),.70)
        over('language',get(k='identify'),.94)
    grade(src,'noisy',tests,ids)


if __name__=='__main__':
    audit(Path(sys.argv[1]))
