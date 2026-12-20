"""Fresh quotes, independent rival histories and regimes, actual costs."""
import sys
from pathlib import Path
import numpy as np
from support import grade


def audit(src):
    z=np.load(src/'scratch'/'quotes.npz')
    x={k:z[k] for k in z.files}
    tests=[]
    seeds=np.unique(x['seed'])
    assert len(seeds)==384
    def get(k='loss',t='uniform',r='equal',p=.02,d=16,v=0.):
        a=(x['task']==t)&(x['rival']==r)&(x['price']==p)&(x['rate']==v)&(x['day']==d)
        assert np.array_equal(np.sort(x['seed'][a]),seeds)
        return x[k][a][np.argsort(x['seed'][a])]
    def more(k,y,s):
        tests.append((k,y,'>',s))
    def less(k,y,s):
        tests.append((k,y,'<',s))
    more('current',get(d=1),.45)
    more('later',get(),.29)
    more('cash',get('gain'),.019)
    more('informed',get('known'),.19)
    more('previous',get('strict'),.08)
    more('negative',get(v=-.25),.17)
    more('persistent',get(p=.05),.12)
    more('joint',get('strict',d=1),.12)
    more('recover',get()-get(t='equal'),.28)
    more('coordinates',get()-get(t='trial'),.26)
    more('portability',get()-get(t='reverse'),.23)
    more('real',get('better',t='credits'),.88)
    more('real2',get('better',t='tax'),.88)
    less('no_flip',get('both',t='credits'),.04)
    more('other',get(r='uniform'),.08)
    more('specialist',get()-get(r='uniform'),.065)
    less('proximity',np.abs(get('gain')-get('gain',r='copy')),.015)
    more('knowledge',get('known')-get('known',t='renewed'),.06)
    more('erosion',get(d=1)-get(),.04)
    less('adjudicate',get('bad'),.02)
    grade(src,'deed',tests,seeds)


if __name__=='__main__':
    audit(Path(sys.argv[1]))
