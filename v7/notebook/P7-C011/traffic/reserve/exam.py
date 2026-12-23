"""Score archives, aggregate over independently seeded blocks and test the fixed contrasts."""
from reader import *
from concurrent.futures import ProcessPoolExecutor

BATCH=48
SIZE=4
ORIGIN=124401
GENOME=HERE/'tables'/'last.npz'


def pack(folder,code):
    folder=Path(folder)
    blocks=sorted(folder.glob('stock_*.npz'))
    assert len(blocks)==BATCH
    keys=np.concatenate([np.load(f)['keys'] for f in blocks])
    assert np.array_equal(keys,np.arange(BATCH*SIZE)+ORIGIN)
    meta=json.loads((folder/'settings.json').read_text())
    assert list(meta['schools'])==[f'm{j:02d}' for j in range(len(GOVT))]
    assert meta['steps']==768 and meta['n']==192 and meta['pop']==48
    for cfg,((L,b),s) in zip(meta['schools'].values(),GOVT):
        assert cfg['weight']==L and cfg['link']==s and cfg['beta']==b and cfg['centered']==code
    return population(folder).astype('float32')


def original(g,code):
    w=np.array(g,dtype=float)
    if code: # recorded zH=xH-5/8*xp
        w[...,2]-=.625*w[...,1]
        w[...,6::6]-=.625*w[...,5::6]
    return w


def branches(x):
    return np.array([diff(formula(x,L,b,e)) for (L,b),e in GOVT])


def row(k,j,w,x,D,cols):
    (L,b),e=GOVT[j]
    old=D[j]
    opp=D[j^1]
    base=.5*(old+opp)
    ordinary=D[j|1]
    v=diff(behavior(x,CASH,w))
    M=shift(w,0.)
    neutral=diff(behavior(x,CASH,M))
    mirror=diff(behavior(x,CASH,shift(w,-1.)))
    for h,s in [(1.,v),(-1.,mirror),(0.,neutral)]:
        card=x.copy()
        card[...,1]=x[...,1]*h+x[...,2]*(.5-.5*h)
        assert np.allclose(diff(behavior(card,CASH,w)),s,atol=1e-10,rtol=0.)
    a=sign(w)
    I=int(a>0.)
    u,t,z=cols
    id1,_=query(M,u)
    id2,_=book_query(M,t)
    id3,_=book_query(M,z)
    cost,beta=guess(M)
    third=D[2*id3+I]
    flip=D[2*id3+1-I]
    eq=.5*(third+flip)
    def hit(d,r):return np.mean((d>0.)==(r>0.))
    record=dict(key=k,state=j,weight=L,beta=b,direction=e,bit=int(a==e),id1=id1,id2=id2,id3=id3,
            code1=int(id1==j//2),code2=int(id2==j//2),code3=int(id3==j//2),
            pressure=int(TYPES[id3][0]==L),strength=abs(L-cost),slope=abs(b-beta),
            neutral=hit(base,neutral),opposite=hit(opp,flip),announced=hit(ordinary,D[2*id3+1]),
            reversed=hit(opp,mirror),trace=hit(v,third))
    for name,predict in [('saved',v),('erased',neutral),('full',third),('revert',flip),
            ('without',eq),('oracle',base),('bitonly',D[I::2].mean(0)),('prior',D.mean(0)),
            ('price',D[id1*2+I]),('margin',D[id2*2+I]),('continuous',diff(formula(x,cost,beta,a)))]:
        record[name]=hit(old,predict)
        record[name+'_loss']=gain(old,predict).mean()
    return record


def block(args):
    batch,sets,cols=args
    rows=[]
    for l in range(SIZE):
        k=ORIGIN+batch*SIZE+l
        x=tasks(k,1024)
        D=branches(x)
        for code,g in enumerate(sets):
            for j in range(len(GOVT)):
                rows.append(dict(row(k,j,original(g[j,l],code),x,D,cols),basis=code,batch=batch))
    return pd.DataFrame(rows)


def build(out,f0,f1):
    out.mkdir(exist_ok=True,parents=True)
    g=np.stack([pack(f0,0),pack(f1,1)])
    np.savez_compressed(out/'last.npz',g=g)
    print('archive',g.shape)


def replay(f):
    g=np.load(f)['g']
    assert g.shape==(2,32,BATCH*SIZE,52)
    t,u,v=tree(),book_tree(*book()),committee(HERE/'questions.json')
    for i in range(16):
        assert exact_tree(t,i)==[i]
    standards(u)
    standards(v)
    cols=(t,u,v)
    args=[(i,g[:,:,i*SIZE:(i+1)*SIZE],cols) for i in range(BATCH)]
    with ProcessPoolExecutor(8) as pool:
        return pd.concat(list(pool.map(block,args)),ignore_index=True)


def fixed(group):
    x=group.loc[0]
    y=group.loc[1]
    return intervals([
        ('old',x.saved,.96),
        ('neutral',x.neutral,.96),
        ('sign',x.bit,.96),
        ('lambda',x.pressure,.96),
        ('basic',x.code1,.47),
        ('difficulty',-x.code1,-.75),
        ('economic',x.full,.991),
        ('known1',x.code3-x.code1,.07),
        ('known2',x.code3-x.code2,.07),
        ('improve',x.full-x.saved,.007),
        ('overbit',x.full-x.bitonly,.05),
        ('needbit',x.full-x.without,.02),
        ('savedgain',x.saved_loss-x.full_loss,.000012),
        ('oraclegain',x.oracle_loss-x.full_loss,.00006),
        ('orientation',x.full-x.revert,.04),
        ('restore',x.trace,.965),
        ('repair',-x.trace,-.994),
        ('reverse',x.opposite,.991),
        ('tell',x.announced,.991),
        ('newsignal',y.code3,.64),
        ('newincome',y.full,.989),
        ('newgain',y.saved_loss-y.full_loss,.000008)])


def report(d,out):
    agg=d.groupby(['basis','batch']).mean()
    tests=fixed(agg)
    print(tests[['name','mean','low','high','target','clear']].to_string(index=False))
    keep='key basis state batch id1 id2 id3 bit saved erased full without trace saved_loss full_loss'.split()
    for name,frame in [('tests',tests),('batches',agg.reset_index()),
        ('means',d.groupby('basis').mean().reset_index()),
        ('states',d.groupby(['basis','state']).mean().reset_index()),('records',d[keep])]:
        frame.to_csv(out/(name+'.csv'),index=False,float_format='%.10g',lineterminator='\n')


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    if len(sys.argv)>3:
        build(out,sys.argv[2],sys.argv[3])
        archive=out/'last.npz'
    elif len(sys.argv)>2:
        archive=Path(sys.argv[2])
    else:
        archive=GENOME
    report(replay(archive),out)
