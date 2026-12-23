"""Estimate and check the preregistered game. Units of opportunity cost per million jobs."""
from pipeline import *
PARENT=HERE2/'tables'


def audit(root,out,snap=-1):
    data=[]
    for a in CODES:
        f=Path(root)/str(a)
        records=sorted(f.glob('stock_*.npz'))
        config=json.loads((f/'settings.json').read_text())
        assert len(records)==NB and config['origin']==SEED and config['count']==SIZE0
        assert all(item['centered']==1.-a for item in config['schools'].values())
        per=[]
        for i,file in enumerate(records):
            raw=np.load(file)
            assert (raw['keys']==SEED+i*SIZE0+np.arange(SIZE0)).all()
            g=raw['genome'][snap]
            per.append(g)
        data.append(np.concatenate(per,axis=1))
    np.savez_compressed(out/'teachers.npz',w=np.stack(data))


def arrays(g,price):
    # g: [a,m,k,d]. Align a raw signal with +.35 if a=+3, reverse if a=-3.
    # The two possible readings in the center are kept separate.
    now=panel(np.array([to_old(w,a) for w,a in zip(g,CODES)]),n=1536,key=147101)
    return now


def matrices(now,price):
    corr,bit,previous=now
    h,c=price
    fields={}
    for s in (0,2):
        q=13 if s==0 else 27
        r=40-q
        gain=corr[s]*h[:,q,None]-c[:,q,None]
        other=corr[s]*h[:,r,None]-c[:,r,None]
        central=corr[1]*h[:,q,None]-c[:,q,None]
        recorded=bit[s]*h[:,-1,None]-c[:,-1,None]
        record_mid=bit[1]*h[:,-1,None]-c[:,-1,None]
        extra=previous[s]-previous[1]
        d=extra.sum(axis=-1)
        values={'past':extra[:,:,0],'silent':extra[:,:,1],'cost':d,'aligned':gain,
            'other':other,'central':central,'mobility':recorded,'record_mid':record_mid,
            'truth':np.broadcast_to((h[:,-1]-c[:,-1])[:,None],d.shape),
            'reader':gain-other,'private':.44*(gain-central)-d,
            'social':d-.44*gain,'high':gain-d,'low':d-.10*(gain-central),
            'cheap':recorded-90.-gain,'expensive':gain-recorded+110.}
        fields[CODES[s]]=values
    return fields


def frame(fields):
    frames=[]
    for a,bundle in fields.items():
        keys=np.arange(NB*SIZE0)
        d=pd.DataFrame({k:v.mean(axis=0) for k,v in bundle.items()})
        d['a']=a
        d['batch']=keys//SIZE0
        frames.append(d)
    return pd.concat(frames).groupby(['a','batch']).mean()


def claims(x):
    h=x.loc[-3]
    t=x.loc[3]
    both=(h+t)/2.
    v=[]
    for label,w in [('minus',h),('plus',t)]:
        v.extend([
            ('expense_'+label,w.cost,8.),
            ('gain_'+label,w.aligned,16.),
            ('misread_'+label,-w.central,8.),
            ('reading_'+label,w.reader,55.),
            ('prolong_'+label,w.high,3.),
            ('brief_'+label,w.low,5.),
            ('buy_'+label,w.cheap,2.),
            ('pass_'+label,w.expensive,2.)])
    return intervals(v+[('stick',both.private,0.),('abolish',both.social,0.)])


def work(src,out,run=True):
    if run:
        now=arrays(np.load(src/'teachers.npz')['w'],None)
        np.savez_compressed(out/'policies.npz',corr=now[0],bit=now[1],previous=now[2])
    else:
        z=np.load(src/'policies.npz')
        now=(z['corr'],z['bit'],z['previous'])
    prices=response(key=745911)
    fields=matrices(now,prices)
    agg=frame(fields)
    t=claims(agg)
    print(t.round(5).to_string(index=False))
    def save(label,frame):
        frame.to_csv(out/(label+'.csv'),index=False,lineterminator='\n',float_format='%.10g')
    save('tests',t)
    save('blocks',agg.reset_index())
    save('effects',agg.groupby(level=0).mean().reset_index())
    rows=[]
    for j,a in enumerate(CODES):
        curve=(now[0][j].mean(axis=1)[:,None]*prices[0]-prices[1]).mean(0)
        for r,v in zip(LEVEL,curve):
            rows.append(dict(a=a,strength=r,gain=v))
    save('curve',pd.DataFrame(rows))


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    src=PARENT
    if len(sys.argv)>2 and sys.argv[2]!='fast':
        audit(Path(sys.argv[2]),out)
        src=out
    work(src,out,len(sys.argv)==2 or sys.argv[2]!='fast')
