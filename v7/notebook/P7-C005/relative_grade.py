"""Transfer of the chosen move, its advantage and the level of the offer."""
from collections import defaultdict
from relative import *
from banks import inspect
from book import table,grade

KEYS=tuple(range(401,465))
GAMES=12


def read(work,n,i,runs=GAMES):
    with np.load(work/'relative'/str(n)/f'{i}_{runs}.npz') as f:
        assert tuple(f['labels'])==ALL
        z={k:f[k] for k in ('games','paired','source','late')}
    z['whole']=z['games'].mean(-1)/scale(n)
    return z


def batch(work,n,ids=KEYS):
    rows=[read(work,n,i) for i in ids]
    return {k:np.stack([x[k] for x in rows]) for k in rows[0]}


def compare_size(work,n,a,output,tests):
    for i in KEYS:
        output['sample'].append(inspect(work,n,i))
    src=a['source']
    w=a['whole'].mean(1)
    v=a['late'].mean(2)
    u=a['paired']
    assert v.shape==(len(KEYS),2,D,T)
    assert w.shape==(len(KEYS),D,len(GUESTS),T)
    assert np.array_equal(u[:,:,-2:,-1],np.ones((len(KEYS),2,2)))
    for k,key in enumerate(ALL):
        for h,name in enumerate(('late','shift')):
            focus=u[:,h,k]
            ok=np.all(focus>=np.array([.75,.75,.8]),axis=1)
            output['fits'].append(dict(n=n,lesson=key,exam=name,both=len(ok),stable=ok.sum(),
                  board=focus[:,0].mean(),move=focus[:,1].mean(),agree=focus[:,2].mean(),
                  least=focus[:,2].min(),source=src[:,h,k].mean() if k<len(ARMS) else '',
                  grade=v[:,h,k].mean()))
            if h==0 and k<len(ARMS):
                tests.append((f'{n}_{key}_stable',ok,'>',.8,True))
        y=w[:,k].mean((1,2))
        output['pupils'].append(dict(n=n,lesson=key,late=v[:,0,k].mean(),shift=v[:,1,k].mean(),
                whole=y.mean(),sd=y.std(ddof=1),**{s:w[:,k,r].mean() for r,s in enumerate(GUESTS)}))
        for t,goal in enumerate(TASKS):
            output['jobs'].append(dict(n=n,lesson=key,goal=goal,late=v[:,0,k,t].mean(),
                           shift=v[:,1,k,t].mean(),whole=w[:,k,:,t].mean()))
    def more(tag,x,cut=0.):
        tests.append((str(n)+'_'+tag,x,'>',cut))
    def below(tag,x,cut=0.):
        tests.append((str(n)+'_'+tag,x,'<',cut))
    early={}
    final={}
    for j,label in enumerate(QUESTIONS):
        q=label+'_'
        f={k:v[:,0,ALL.index(q+k)].mean(1) for k in MODES}
        e={k:w[:,ALL.index(q+k)].mean((1,2)) for k in MODES}
        early[label]=e
        final[label]=f
        more(q+'true',f['level']-f['subtract'],.01)
        more(q+'reverse',f['level']-f['backward'],.10)
        more(q+'observe',f['gap']-f['subtract'],.01)
        more(q+'low',f['policy']-f['gap'],-.02)
        below(q+'high',f['policy']-f['gap'],.02)
        more(q+'mean',f['mid'],.40)
        below(q+'mistrained',src[:,0,ALL.index(q+'backward')].mean(1))
        more(q+'policy_grade',src[:,0,ALL.index(q+'policy')].mean(1),.40)
        more(q+'game_gap',e['gap']-e['subtract'])
        more(q+'game_reverse',e['level']-e['backward'])
        more(q+'close_low',e['policy']-e['gap'],-.03)
        below(q+'close_high',e['policy']-e['gap'],.03)
        (below if j==1 else more)(q+'genuine',f['level']-f['gap'])
    for key in ('lead','many'):
        more('early_'+key,early['corner']['policy']-early[key]['policy'],.03)
        more('late_'+key,final[key]['policy']-final['corner']['policy'],.01)
    more('logistic',early['corner']['policy_fit']-early['many']['policy_fit'])


def report(work):
    out=defaultdict(list)
    tests=[]
    for n in (8,12):
        compare_size(work,n,batch(work,n),out,tests)
    for label,x in out.items():
        table(work,'relative_'+label,x)
    assert len(tests)==142
    grade(work,'relative_tests',tests,KEYS)


if __name__=='__main__':
    report(Path(sys.argv[1]))
