"""Separate a good score estimate from a feature useful to a new buyer."""
from collections import defaultdict
from quotient import *
from book import table,grade
from outside import READS,NEW

KEYS=tuple(range(501,597))
BINARY=(0,2,3,4,5,6,7)
NAMES=('lead','rim','corner','center')


def batch(work,n,ids=KEYS):
    data=defaultdict(list)
    for i in ids:
        with np.load(work/'costs_public'/str(n)/f'{i}.npz') as f:
            assert tuple(f['modes'])==KIND
            for k in ('loss','level','accuracy','points','hidden','standard'):
                data[k].append(f[k])
    return {k:np.stack(r) for k,r in data.items()}


def panel(a,n,out,tests):
    q=a['points'].mean(2)
    b=a['standard'].mean(1)
    np.testing.assert_allclose(b[:,1],b[:,12],atol=1.e-9)
    d=a['loss'].mean((1,2))
    exact=d[:,1]
    studied=d[:,2]
    raw=d[:,3]
    source=a['level'].mean((2,3))
    assert q.shape==(len(KEYS),C,5,T)
    for k,h in enumerate(KIND):
        fit=a['accuracy'][:,k]
        agree=(fit>=np.array([.75,.75,.8,.8])).all(1)
        tests.append((str(n)+'_'+h+'_repeat',agree,'>',.8,True))
        out['value'].append(dict(n=n,code=h,passes=agree.sum(),all_pairs=len(agree),
             board=fit[:,0].mean(),change=fit[:,1].mean(),act=fit[:,2].mean(),admit=fit[:,3].mean(),
             exact=exact[:,k].mean() if k in BINARY else '',seen=studied[:,k].mean(),
             label=raw[:,k].mean(),teacher=source[:,k].mean(),standard=b[:,k,1].mean(),
             shifted=a['hidden'][:,k,:,1].mean(),additional=q[:,k,1][:,NEW].mean(),
             **dict(zip(('within','both','seat','exit','entry'),q[:,k].mean((0,2))))))
        for j,t in enumerate(TASKS):
            out['tasks'].append(dict(n=n,code=h,task=t,standard=b[:,k,1,j].mean(),
                              **dict(zip(READS,q[:,k,:,j].mean(0)))))
        for j,t in enumerate(NAMES):
            for side in (0,1):
                idx=2*j+side
                l=a['loss'][:,:,idx,:,k]
                out['heads'].append(dict(n=n,code=h,topic=t,side=1-2*side,
                     expected=l[:,:,1].mean() if k in BINARY else '',actual=l[:,:,2].mean(),
                     label=l[:,:,3].mean(),teacher=a['level'][:,k,:,idx].mean()))
    def more(k,x,cut=0.):
        tests.append((str(n)+'_'+k,x,'>',cut))
    def below(k,x,cut=0.):
        tests.append((str(n)+'_'+k,x,'<',cut))
    for u,v,frac in [(2,0,.55),(3,2,.80),(4,3,.65),(5,6,1.),(3,7,1.)]:
        more('beats_'+KIND[v],frac*exact[:,v]-exact[:,u])
    for k in (2,4):
        r=studied[:,k]-exact[:,k]
        more(KIND[k]+'_lo',r,-.001)
        below(KIND[k]+'_hi',r,.001)
    more('estimate',source[:,0]-source[:,4],.01)
    below('complete',source[:,4]-source[:,11],.008)
    for k in (12,13):
        more('calibrate_'+KIND[k],source[:,1]-source[:,k],.04)
    play=q[:,:,1].mean(2)
    for j,cut in [(0,.006),(3,0.),(9,.008),(10,.008),(8,.008)]:
        more('above_'+KIND[j],play[:,4]-play[:,j],cut)
    more('recover',play[:,4]-play[:,11],-.006)
    more('free_low',play[:,4]-play[:,1],-.006)
    below('free_high',play[:,4]-play[:,1],.006)
    for j in (12,13):
        more('can_hurt_'+KIND[j],play[:,1]-play[:,j])
    more('shrink_normalized',(b[:,1,1]-b[:,13,1]).mean(1))


def report(work):
    out=defaultdict(list)
    tests=[]
    for n in (8,12):
        panel(batch(work,n),n,out,tests)
    assert len(tests)==76
    for tag,rows in out.items():
        table(work,'quoted_'+tag,rows)
    grade(work,'quoted_tests',tests,KEYS)


if __name__=='__main__':
    report(Path(sys.argv[1]))
