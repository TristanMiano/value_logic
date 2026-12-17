"""Performance when first choosing which game to play or whether to play."""
from book import table,grade
from banks import inspect
from outside import *

KEYS=tuple(range(501,597))


def batch(work,n,ids=KEYS):
    a,b=[],[]
    for i in ids:
        with np.load(work/'outside'/str(n)/f'{i}.npz') as f:
            assert tuple(f['policies'])==POLICIES
            a.append(f['points'])
            b.append(f['fits'])
    return np.array(a),np.array(b)


def compare(n,score,checks,out,tests):
    def more(k,x,cut=0.):
        tests.append((str(n)+'_'+k,x,'>',cut))
    def below(k,x,cut=0.):
        tests.append((str(n)+'_'+k,x,'<',cut))
    u=score.mean(4)
    assert u.shape==(len(KEYS),len(POLICIES),2,2,len(READS),T)
    for p,key in enumerate(POLICIES):
        for a,t in enumerate(TRAIN):
            for b,h in enumerate(('seven','shift')):
                q=checks[:,p,a,b]
                f=(q>=np.array([.75,.75,.80,.80])).all(1)
                if a==b==0 and key not in ('tactical','raw'):
                    tests.append((str(n)+'_'+key+'_stable',f,'>',.80,True))
                x=u[:,p,a,b]
                out['points'].append(dict(n=n,policy=key,read=t,exam=h,passes=f.sum(),pairs=len(f),
                    board=q[:,0].mean(),change=q[:,1].mean(),act=q[:,2].mean(),entry=q[:,3].mean(),
                    **dict(zip(READS,x.mean((0,2)))),additional=x[:,1,NEW].mean()))
                if a==0 and b==0:
                    for j,goal in enumerate(TASKS):
                        out['tasks'].append(dict(n=n,policy=key,goal=goal,
                                    **dict(zip(READS,x[:,:,j].mean(0)))))
    def pay(k,m=1,t=0,subset=None):
        q=u[:,POLICIES.index(k),t,0,m]
        return (q if subset is None else q[:,subset]).mean(-1)
    for label,margin in zip(NAMES,(.012,.05,.03)):
        a=label+'_'
        lift=pay(a+'zero')-pay(a+'choice')
        more(a+'market',lift,margin)
        more(a+'context',lift-(pay(a+'zero',0)-pay(a+'choice',0)),margin)
        d=pay(a+'zero')-pay(a+'level')
        more(a+'lo',d,-.01)
        below(a+'hi',d,.01)
        more(a+'price',pay(a+'vary')-pay(a+'choice'))
    f='four_zero'
    x=pay(f)
    more('noise',x-pay('four_vary'),.005)
    more('cardinal',pay('four_both')-pay('four_gap'),.02)
    more('constraint',x-pay('four_forced'),.08)
    more('tactical',x-pay('tactical'),.01)
    more('raw',x-pay('raw'),.02)
    more('pair_lo',x-pay('four_both'),-.007)
    below('pair_hi',x-pay('four_both'),.007)
    for k,cut in (('four_choice',.02),('tactical',0.)):
        more('new_'+k,pay(f,subset=NEW)-pay(k,subset=NEW),cut)
    more('admission',pay(f,3)-pay('four_choice',3),.02)
    def grouped(group):
        return pay(f,subset=group)-pay('tactical',subset=group)
    more('center',grouped((8,9))-grouped(tuple(j for j in range(T) if j//2!=4)),.03)
    rich=pay(f,t=1)-pay('raw',t=1)
    more('decline',x-pay('raw')-rich,.01)
    more('rich_low',rich,-.01)
    below('rich_high',rich,.01)


def main(work):
    out=defaultdict(list)
    tests=[]
    for n in (8,12):
        for i in KEYS:
            out['sample'].append(inspect(work,n,i))
        compare(n,*batch(work,n),out,tests)
    for label,rows in out.items():
        table(work,'outside_'+label,rows)
    assert len(tests)==112
    grade(work,'outside_tests',tests,KEYS)


if __name__=='__main__':
    main(Path(sys.argv[1]))
