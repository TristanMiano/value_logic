"""Predictions for independent deployments of the active question school."""
from pathlib import Path
import sys
import numpy as np
from support import grade


def check(dest):
    with np.load(dest/'scratch'/'hearings.npz') as z:
        x={k:z[k] for k in z.files}
    ids=np.arange(700,764)
    jobs=[]
    for n in (8,24):
        def get(k='gain',a='two',h='both',t='both',kind='old',s='lead',w=64,o=1):
            rows=((x['size']==n)&(x['kind']==kind)&(x['skill']==s)&(x['action']==a)&
                  (x['history']==h)&(x['target']==t)&(x['pool']==o)&(x['width']==w))
            assert np.array_equal(x['seed'][rows],ids)
            return x[k][rows].astype(float)
        def more(tag,v,b,exact=False):
            jobs.append((f'{n}_{tag}',v,'>',b,exact))
        def less(tag,v,b):
            jobs.append((f'{n}_{tag}',v,'<',b))
        p=get()
        one=get(a='one')
        more('second',p-one,.03)
        more('growth',p-get(w=1),.095)
        more('carrier',get('first'),.34)
        more('direction',get('second'),.37)
        more('distinct',get('dual'),.35,True)
        more('effect_control',get('need_c'),.01)
        more('effect_aim',get('need_d'),.01)
        more('indispensable',get('essential'),.035)
        more('new_examples',get(o=2)-get(a='one',o=2),.025)
        less('transfer',abs(p-get(a='separate')),.035)
        more('engineered',get(a='designed')-p,0.)
        more('superior_training',get('training')-get('training',a='school'),.015)
        less('out_of_sample',p-get(a='school'),.02)
        more('bigger',get('training',w=1024)-get('training'),.12)
        more('unstable',get('training',w=1024)-get('ceiling',w=1024),.1)
        more('stable1',get('d',h='goal')-get('c',h='goal'),.13)
        more('stable2',get('c',h='power')-get('d',h='power'),.12)
        more('rotation',get('area')-get('area',h='goal'),.16)
        more('rotation_other',get('area')-get('area',h='power'),.16)
        more('thin',get('minor')-get('minor',h='together',t='together'),.05)
        more('blind_spot',get(h='together',t='together')-get(h='together',t='clash'),.32)
        more('repeated',get('minor',a='twice'),.085)
        for label,o in [('now',dict(kind='now')),('border',dict(s='border'))]:
            more(label+'_second',get(**o)-get(a='one',**o),.02)
            more(label+'_area',get('area',**o),.14)
        np.testing.assert_allclose(get(a='twice'),one,atol=1.e-10)
        np.testing.assert_allclose(2*get('minor',a='twice'),one,atol=1.e-10)
        np.testing.assert_allclose(get('essential',a='twice'),0.,atol=1.e-10)
    grade(dest,'active',jobs,ids)


if __name__=='__main__':
    check(Path(sys.argv[1]))
