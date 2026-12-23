"""Blinded contract and sacrifice tests on newly evolved populations."""
from turn import *
from scipy.stats import t as student
from concurrent.futures import ProcessPoolExecutor

START=53001
B=64
K=6
EPOCH=768
MEASURE=[0,16,64,256,EPOCH]


def tables(dirpath):
    return [(f,extract_batch(f,schools(dirpath))) for f in sorted(dirpath.glob('stock_*.npz'))]


def schools(folder):
    return json.loads((Path(folder)/'settings.json').read_text())['schools']


def extract_batch(f,items):
    u=np.load(f)
    return u['names'],u['keys'],u['stages'],u['genome'],items


def score_one(block):
    names,keys,times,g,items=block
    out=[]
    for i,t in enumerate(times):
        if t not in MEASURE:continue
        for j,name in enumerate(names):
            s=School(**items[name])
            for l,key in enumerate(keys):
                args=int(key),str(name),s,t,g[i,j,l]
                n=768 if t==EPOCH else 128
                a=measure(*args,n=n)
                q=single(*args,n=n//2)
                out.append(dict(**a,**{k:v for k,v in q.items() if k not in a}))
    return pd.DataFrame(out)


def intervals(attempts):
    rows=[]
    m=len(attempts)
    for name,x,target in attempts:
        v=np.asarray(x,dtype=float)
        assert np.isfinite(v).all()
        N=v.size
        mean=v.mean()
        sd=v.std(ddof=1)
        radius=student.isf(.025/m,N-1)*sd/np.sqrt(N)
        lo,hi=mean-radius,mean+radius
        rows.append((name,N,mean,sd,lo,hi,target,int(lo>target)))
    return pd.DataFrame(rows,columns='name batches mean sd low high target clear'.split())


def tests(d):
    z=d[d.time==EPOCH].copy()
    z['batch']=(z.key-START)//K
    z['stumbles']=z.across<.65
    z['retains']=z.fixed_pass_low>.7
    assert z.groupby(['arm','batch']).size().eq(K).all()
    h={arm:v.drop(columns=['arm','key']).groupby('batch').mean() for arm,v in z.groupby('arm')}
    assert all(np.array_equal(k.index.to_numpy(),np.arange(B)) for k in h.values())
    t=d[(d.arm=='raw')&(d.time==16)].copy()
    learn=t.groupby((t.key-START)//K).hit.mean()
    a,b,c,f,g,j,l,p,q,r,t,u,v,w,x,y,i,k=[h[arm] for arm in
        ['raw','short','open','district','sales','unknown','both','pure','partial',
         'mirror','blind','bridge','linked','secured','plain','old','bills','revealed']]
    return intervals([
        ('ready',a.hit,.94),
        ('learning',a.hit-learn,.035),
        ('interaction',a.hit-b.hit,.24),
        ('hidden',a.hit-j.hit,.15),
        ('access',a.hit-g.hit,.025),
        ('bridge',p.hit-a.hit,.012),
        ('ledger',a.aid_low-a.aid_high,.85),
        ('income',a.money_high-a.money_low,.85),
        ('transfer',a.terms,.885),
        ('district',f.within,.93),
        ('loss',a.across-f.across,.15),
        ('groups',f.stumbles,.25),
        ('bills',i.hit,.93),
        ('no_aid',g.regular_buy_low,.91),
        ('spend',a.regular_buy_low-a.regular_pass_low,.90),
        ('decline',a.regular_lower_low,.91),
        ('real',q.regular_pass_low,.87),
        ('weaker',q.regular_pass_low-y.regular_pass_low,.80),
        ('other',q.regular_pass_low-t.regular_pass_low,.69),
        ('switch',q.regular_pass_low-r.regular_pass_low,.83),
        ('opposite',r.regular_pass_high-q.regular_pass_high,.70),
        ('stay',q.fixed_pass_low-v.fixed_pass_low,.82),
        ('waive',v.regular_pass_low-v.fixed_pass_low,.78),
        ('replacement',v.mirrored_pass_high-q.mirrored_pass_high,.78),
        ('other_fact',w.mirrored_pass_high-q.mirrored_pass_high,.85),
        ('retain',q.retains-v.retains,.77),
        ('two',v.hit-q.hit,.005),
        ('explicit',x.hit-q.hit,.008),
        ('history',a.within-c.within,.004)
    ])


def store(folder,d):
    folder=Path(folder)
    folder.mkdir(exist_ok=True,parents=True)
    x=d.drop(columns='key').groupby(['arm','time']).mean().reset_index()
    z=d[d.time==EPOCH]
    summary=z.copy()
    summary['batch']=(z.key-START)//K
    summary['stumbles']=z.across<.65
    summary['retains']=z.fixed_pass_low>.7
    agg=summary.drop(columns='key').groupby(['arm','batch']).mean().reset_index()
    checks=tests(d)
    print(checks[checks.clear==0].to_string(index=False))
    keep=['key','arm','time','hit','within','across','terms','gap','aid_low','aid_high','money_low','money_high',
          'regular_buy_low','regular_pass_low','regular_pass_high','regular_lower_low','fixed_pass_low',
          'fixed_pass_high','mirrored_pass_high','mirrored_pass_low','trade_score','regular_waste_low']
    for tag,frame in [('means',x),('batches',agg),('tests',checks),('last',z[keep])]:
        frame.to_csv(folder/(tag+'.csv'),index=False,lineterminator='\n',float_format='%.10g')


def archive(src,dest):
    # Store all actual judged parameter vectors at reported times, not the unobserved population.
    s=tables(src)
    names,_,stages,_,_=s[0][1]
    blocks=[b[1] for b in s]
    keys=np.concatenate([b[1] for b in blocks])
    assert np.array_equal(keys,START+np.arange(K*B))
    gen=np.concatenate([b[3] for b in blocks],axis=2)
    keep=np.isin(stages,MEASURE)
    dest=Path(dest)
    dest.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(dest/'selected.npz',genome=gen[keep],stages=stages[keep],keys=keys,names=names)
    (dest/'settings.json').write_text((src/'settings.json').read_text(),newline='\n')


def replay(base):
    fields=extract_batch(base/'selected.npz',schools(base))
    names,keys,times,stock,items=fields
    units=[(names,keys[s:s+K],times,stock[:,:,s:s+K],items) for s in range(0,len(keys),K)]
    with ProcessPoolExecutor(8) as pool:
        return pd.concat(list(pool.map(score_one,units)),ignore_index=True)


if __name__=='__main__':
    a,b=Path(sys.argv[1]),Path(sys.argv[2])
    if len(sys.argv)>3:
        archive(a,b)
        a=b
    d=replay(a)
    store(b,d)
