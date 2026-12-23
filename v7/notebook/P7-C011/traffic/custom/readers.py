"""Price the difference between commissioning, disclosing and requesting a historical judgment."""
from strong import *
OBS=64
FEE=110.
ALB=HERE2/'late'


def archive(root,out):
    data=[]
    for a in CODES:
        f=Path(root)/str(a)
        raw=sorted(f.glob('stock_*.npz'))
        meta=json.loads((f/'settings.json').read_text())
        assert len(raw)==OBS and meta['origin']==160601 and meta['count']==4
        assert all(item['centered']==1.-a for item in meta['schools'].values())
        w=population(f)
        assert w.shape==(32,256,52)
        data.append(w)
    np.savez_compressed(out/'last.npz',w=np.stack(data))


def scheduled(n=65536,key=175711):
    u=tasks(key,n)
    conflicts=[]
    for L,b in TYPES:
        h=diff(formula(u,L,b,1.))
        j=diff(formula(u,L,b,-1.))
        conflicts.append(np.mean(h*j<0.))
    return Risk(u),np.repeat(conflicts,2)[:,None]


def market_decision(src=PARENT):
    # Fee decisions from previous experiment only. Train rules on older agents,
    # then compare the expected gross gain with that of the record by market.
    prior=fixed(np.load(src/'teachers.npz')['w'])
    f=pilot()
    pred=pooled([probes(g) for g in f],[probes(g) for g in prior])
    risk,_=scheduled(key=745911)
    truth=(np.arange(32)%2*2-1)[:,None]
    trial=np.load(src/'policies.npz')['bit']*truth
    result={}
    for i in (0,2):
        direct=risk.gain(pred[i]*(i-1),truth)
        bit=risk.gain(trial[i],truth)-FEE
        result[i]=np.repeat(((bit-direct).reshape(16,-1).mean(axis=1)>0.),2)[:,None]
    return result


def compare(w,current,original,record,active,prior):
    truth=(np.arange(32)%2*2-1)[:,None]
    risk,prob=scheduled()
    center_record=risk.gain(record[1],truth)
    as_needed=center_record-FEE*prob
    oracle=risk.gain(np.broadcast_to(truth,center_record.shape),truth)
    rows=[]
    markets=[]
    for i in (0,2):
        orientation=i-1
        old=risk.gain(orientation*.35*original[i],truth)
        matched=risk.gain(orientation*.35*np.sign(active[i]),truth)
        scored=risk.gain(orientation*active[i],truth)
        old_success=(orientation*original[i]*truth>0.).astype(float)
        score_success=(orientation*active[i]*truth>0.).astype(float)
        misread=risk.gain(orientation*active[1],truth)
        record_a=risk.gain(record[i],truth)-FEE
        extra=(current[i]-current[1]).sum(-1)
        difference=(record_a-scored).reshape(16,-1).mean(axis=1)
        given_type=np.repeat(difference>0.,2)[:,None]
        identified=np.where(prior[i],record_a,scored)
        named=np.where(given_type,record_a,scored)
        values=dict(binary=old,recode=matched,strong=scored,old=old_success,success=score_success,K=extra,
            shared=.44*scored-extra,prior=.44*old-extra,private=.44*(scored-misread)-extra,
            center=misread,late=as_needed,fixed=center_record-FEE,choice=identified,expost=named,
            ceiling=extra+as_needed-oracle,full=oracle,err=oracle-center_record)
        for j in range(16):
            sl=slice(2*j,2*j+2)
            markets.append(dict(a=CODES[i],market=j,pi=prob[j*2,0],
               earlier=int(prior[i][j*2,0]),better=int(difference[j]>0),
               **{k:v[sl].mean() for k,v in values.items()}))
        for b in range(OBS):
            rows.append(dict(batch=b,a=CODES[i],**{k:v[:,b*4:(b+1)*4].mean() for k,v in values.items()}))
    return pd.DataFrame(rows),pd.DataFrame(markets)


def contrasts(df):
    h=df.groupby('batch').mean()
    return intervals([
        ('confidence',h.strong-h.binary,6.),
        ('magnitudes',h.strong-h.recode,2.),
        ('accuracy',h.old-h.success,-.05),
        ('useful',h.shared,0.),
        ('was_costly',-h.prior,0.),
        ('desire',h.private,5.),
        ('error',-h.center,10.),
        ('check',h.late,100.),
        ('cheap',h.late-h.strong,65.),
        ('timing',h.late-h.fixed,90.),
        ('limit',h.ceiling,3.),
        ('terms',h.choice-h.strong,10.)])


def compute(f,out):
    g=fixed(np.load(f)['w'])
    original,bit,current=panel(g,n=1536,key=170601)
    truth=(np.arange(32)%2*2-1)[None,:,None]
    v=pilot()
    active=pooled([probes(q) for q in v],[probes(q) for q in g])
    prior=market_decision()
    d,m=compare(g,current,original*truth,bit*truth,active,prior)
    t=contrasts(d)
    a=d.groupby('a').mean().reset_index()
    print(t.round(6).to_string(index=False))
    print(a.T.round(5).to_string())
    for name,frame in [('batches',d),('markets',m),('tests',t),('means',a)]:
        frame.to_csv(out/(name+'.csv'),lineterminator='\n',float_format='%.10g',index=False)


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    src=ALB
    if len(sys.argv)>2:
        archive(Path(sys.argv[2]),out)
        src=out
    compute(src/'last.npz',out)
