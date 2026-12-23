"""Prospective and descriptive purchase screens for the five powers."""
from closet import *
ORIGIN=182101
B=128
TAB=HERE/'tables'


def compact(root,out):
    z=sorted(root.glob('run*.npz'))
    assert len(z)==B
    files=[np.load(w) for w in z]
    keys=np.concatenate([u['keys'] for u in files])
    assert np.array_equal(keys,np.arange(B*SIZE)+ORIGIN)
    config=json.loads((root/'config.json').read_text())
    assert config['arms']=={name:asdict(s) for name,s in arms().items()}
    # Published branches end at rounds 16, 64, 368 and 384.
    t=files[0]['stage']
    sel=np.isin(t,[16,64,368,384])
    data={k:np.concatenate([u[k][sel] for u in files],axis=2) for k in ['weights','variance','open','shift']}
    # Keep every late vector for transfer experiments. Earlier developmental outcomes summarized.
    np.savez_compressed(out/'judges.npz',keys=keys,stage=t[sel],**data)
    (out/'config.json').write_text(json.dumps(config,indent=1)+'\n',newline='\n')


def stats(v,slot):
    dx=np.stack([price(v,i) for i in range(5)],axis=1)
    p=dx[:,slot]
    n=dx[:,[i for i in range(1,5) if i!=slot]]
    firm=p.min(1)>.2
    opposite=p.max(1)<-.2
    hall=firm&(n.max((1,2))<.2)
    return dict(want=firm,undo=opposite,picky=hall,bid=p.mean(1),
        any_effect=(abs(p).max(1)>.2),spread=p.max(1)-p.min(1),
        one=(p>.2).mean(1),basic=(p[:,0]>.2),costly=(p.min(1)>.5),
        spending=((dx[:,0].min(1)>.2)&firm))


def measure(judges):
    rows=[]
    keys=judges['keys']
    for it,t in enumerate(judges['stage']):
        for j,(name,s) in enumerate(arms().items()):
            g=judges['weights'][it,j].astype(float)
            v=values(g,s)
            assert np.max(abs(v[0]-evaluate(g[0],s)))<1e-11
            p=moments(v)
            bundle=v[:,31]-v[:,0]
            dat=dict(key=keys,arm=name,stage=t,batch=(keys-ORIGIN)//SIZE)
            dat.update(loss=test_loss(v,s.goal),cash=test_loss(v,0),
                bundle=bundle,package=(np.clip(bundle,-FEE,FEE)-1.)**2/(4*FEE),
                successful=stats(v,s.goal)['want'],
                varying=judges['open'][it,j,:,0],separating=judges['shift'][it,j,:,0],
                variance=judges['variance'][it,j,:,0])
            for k,code in enumerate(INDEX):dat[code]=p[:,k]
            rows.append(pd.DataFrame({**dat,**stats(v,2)}))
    return pd.concat(rows,ignore_index=True)


def forecast(d):
    v={tag:u.set_index('batch') for tag,u in d.groupby('arm')}
    a,b,h,c,m,t,r,g=[v[z] for z in ['net_tied','net_linked','net_linked_name',
        'net_full','net_few','net_late','line_tied','line_unpack']]
    statements=[
        ('tied_want',a.want,.14),
        ('tied_against',a.undo,.025),
        ('tied_loss',a.loss,.1),
        ('tied_good',-a.package,-.001),
        ('linked_want',b.want,.43),
        ('more_selective',b.picky-a.picky,.21),
        ('contrast',b.picky-h.picky,.25),
        ('separate',b.picky-c.picky,.30),
        ('improve',a.loss-b.loss,.045),
        ('price',b.bid,.38),
        ('price_gain',b.bid-a.bid,.15),
        ('fully_separate',-c.want,-.025),
        ('full_loss',-c.loss,-.004),
        ('one_purchase',c.any_effect,.045)]
    statements.extend([('positive_'+x,v['paid_'+x].successful,.88) for x in INDEX[1:]])
    statements.extend([
        ('experience',a.want-m.want,.1),('learn',a.loss-m.loss,.1),
        ('late',t.loss-m.loss,.08),
        ('linked_linear',v['line_linked'].picky-r.picky,.32),
        ('multiplicity',v['line_extra'].bid-r.bid,.15),
        ('linear',-g.loss,-.005),
        ('nonlinear',v['net_unpack'].loss-g.loss,.008)])
    assert len(statements)==25
    return intervals(statements)


def summarize(d,out):
    last=d[d.stage==ROUND].copy()
    group=last.groupby(['arm','batch']).mean(numeric_only=True).reset_index()
    means=d.groupby(['arm','stage']).mean(numeric_only=True).reset_index()
    tests=forecast(group)
    print(tests.round(5).to_string(index=False))
    record=['key','arm','M','H','G','I','A','want','undo','picky','spending','cash','bundle','variance']
    w=workers()
    assert len(w)==384
    for name,df in [('workers',w),('tests',tests),('batches',group),('means',means),('record',last[record])]:
        df.to_csv(out/(name+'.csv'),index=False,lineterminator='\n',float_format='%.10g')


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    src=TAB
    if len(sys.argv)>2:
        compact(Path(sys.argv[2]),out)
        src=out
    summarize(measure(np.load(src/'judges.npz')),out)
