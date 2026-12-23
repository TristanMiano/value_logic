"""Estimate old competitive history after every service coefficient has been removed."""
from build import *
LOCAL=Path(__file__).resolve().parent


def archive(folder,out):
    W=[]
    for a in A:
        f=folder/str(a)
        meta=json.loads((f/'settings.json').read_text())
        assert meta['origin']==ORIGIN2 and meta['steps']==768
        assert all(item['centered']==1-a for item in meta['schools'].values())
        g=population(f)
        assert g.shape==(32,B2*4,52)
        W.append(g)
    np.savez_compressed(out/'weights.npz',raw=np.array(W))


def to_old(g,a):
    # Standard weights for the pre-projection office
    w=np.array(g,dtype=float)
    w[...,2]-=.625*(1.-a)*w[...,1]
    w[...,6::6]-=.625*(1.-a)*w[...,5::6]
    return w


def panels(w):
    n=w.shape[1]
    values=regions(w.reshape(-1,52))
    labels=np.repeat(np.arange(32)%2,n)
    identity=np.repeat(np.arange(32)//2,n)
    return values,labels,identity


def models_for():
    g=np.load(GENOME)['g'][0]
    x,y,i=panels(g)
    fitted={}
    for tag in ('score','rank','aggregate'):
        data=x[tag]
        if tag=='score':
            mean=np.stack([data[i==m].mean(axis=0) for m in range(16)])
            sd=np.stack([data[i==m].std(axis=0) for m in range(16)])
            data=(data-mean[i])/sd[i]
        fit=models()['linear']
        fit.fit(data,y)
        fitted[tag]=fit
    return fitted,mean,sd


def receipt():
    cases=[]
    for L,b in TYPES:
        p=.72
        j=field(.048,.5)
        s=((1.-L)*.048-.0005-formula(field(0.,p),L,b,0.))/(1.-L*(1.-p)/p)
        assert .03<s<.22
        cases.append(np.stack([field(s,p),j]))
        assert abs(diff(formula(cases[-1],L,b,0.))-.0005)<1e-12
    return np.array(cases)


def price():
    # Select only with known (L,b), never the true orientation.
    x=tasks(800275,65536)
    result=[]
    for L,b in TYPES:
        base=diff(formula(x,L,b,0.))
        vote=diff(formula(x,L,b,1.))-base
        # Couple the reflected contract: same base, opposite vote.
        gains=[]
        for good in (-1.,1.):
            take=0.
            for c in (vote,-vote):
                take+=.5*np.mean((base+c)*((base+.1*good*c>0.).astype(float)-(base>0.).astype(float)))
            closed=np.mean(np.where(.1*abs(vote)>abs(base),.5*(good*abs(vote)-abs(base)),0.))
            assert abs(take-closed)<1e-12
            gains.append(100.*take)
        result.append(gains)
    return np.array(result)


def score_one(fit,prices,g,a):
    n=g.shape[1]
    w=to_old(g,a)
    x,truth,idx=panels(w)
    clf,mean,sd=fit
    x['score']=(x['score']-mean[idx])/sd[idx]
    results={tag:(mdl.predict(x[tag])==truth) for tag,mdl in clf.items()}
    results['one']=recognize(w,receipt()).ravel()==truth
    results['gain']=prices[idx,results['score'].astype(int)]
    j=tasks(814113,512)
    q=[]
    for i,v in enumerate(shift(w,0.)):
        L,b=TYPES[i//2]
        best=diff(formula(j,L,b,0.))>0.
        y=diff(functions(v,j))
        q.append(((y>0.)==best).mean(1))
    results['neutral']=np.array(q).ravel()
    return pd.DataFrame(dict(a=a,batch=np.tile(np.arange(n)//4,32),
        history=2*truth-1,market=idx,**results))


def declared(x):
    s,t,u=x.loc[1],x.loc[-1],x.loc[0]
    return intervals([
        ('prior',s.score,.53),
        ('backwards',-t.score,-.47),
        ('rank',s['rank'],.515),
        ('rank_backwards',-t['rank'],-.485),
        ('one',s.one,.505),
        ('one_backwards',-t.one,-.495),
        ('none_low',u.score,.475),
        ('none_high',-u.score,-.525),
        ('sum_low',s.score+t.score,.965),
        ('sum_high',-s.score-t.score,-1.035),
        ('correct',s.gain,.00005),
        ('wrong',-t.gain,.0002),
        ('neutral',s.neutral,.96)])


def replay(f,out):
    w=np.load(f)['raw']
    fit=models_for()
    prices=price()
    d=pd.concat([score_one(fit,prices,g,a) for g,a in zip(w,A)],ignore_index=True)
    agg=d.groupby(['a','batch']).mean()
    table=declared(agg)
    avg=d.groupby('a').mean()
    print(avg.round(6).to_string())
    print(table.round(6).to_string(index=False))
    def save(tag,v):
        v.to_csv(out/(tag+'.csv'),index=False,float_format='%.10g',lineterminator='\n')
    save('batches',agg.reset_index())
    save('means',avg.reset_index())
    save('markets',d.groupby(['a','market','history']).mean().reset_index())
    save('tests',table)
    save('value',pd.DataFrame(prices,columns=['wrong','right']).rename_axis('market').reset_index())


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    if len(sys.argv)>2:
        archive(Path(sys.argv[2]),out)
        f=out/'weights.npz'
    else:
        f=LOCAL/'tables/weights.npz'
    replay(f,out)
