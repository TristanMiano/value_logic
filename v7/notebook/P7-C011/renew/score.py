"""Run the 22 planned comparisons from the fixed final networks."""
from houses import *
from veto import run as license_trial


def store(folder,out):
    inputs=sorted(folder.glob('run*.npz'))
    assert len(inputs)==BLOCK
    obj=[np.load(f) for f in inputs]
    config=json.loads((folder/'config.json').read_text())
    assert config['arms']=={k:asdict(v) for k,v in roles().items()}
    keys=np.concatenate([i['keys'] for i in obj])
    assert np.array_equal(keys,np.arange(QSIZE*BLOCK)+KEY)
    np.savez_compressed(out/'offices.npz',keys=keys,g=np.concatenate([i['weights'][-1] for i in obj],axis=1))


def collection(f):
    z=np.load(f)
    return z['keys'],dict(zip(NAMES,z['g'].astype(float)))


def scenarios(keys,g):
    specs=roles()
    for one,two in [('clear','duty'),('clear','past'),('thin','slim'),('thin','narrow')]:
        for tag,e in [('main',PROBS),('back',PROBS[[2,1,0,3,4]])]:
            trial=compare(g[one],g[two],specs[one],specs[two],e)
            for rule,df in trial.items():
                if rule=='judge':
                    assert df['move'].max()<1e-10 and np.max(abs(df['gap']-1))<1e-10
                assert df['stay'].all()
                df['key']=keys
                df['batch']=(keys-KEY)//QSIZE
                df['start']=one
                df['other']=two
                df['noise']=tag
                df['rule']=rule
                df['expand']=df['r']>1.+1e-10
                yield df


def fixed(x,v):
    cut=lambda pair,role,noise='main':x.loc[(pair,noise,role)]
    s=cut('duty','seen')
    t=cut('duty','over')
    r=cut('duty','under')
    p=cut('duty','facts')
    q=cut('duty','judge')
    h=cut('past','over')
    j=cut('past','facts')
    tests=intervals([
        ('raw_low',s.low,.22),('raw_high',-s.low,-.30),
        ('scale_low',t.low,.75),('scale_high',-t.low,-.84),
        ('reverse1',t.low-s.low,.48),('reverse2',cut('duty','seen','back').low-cut('duty','over','back').low,.48),
        ('distance',-t.gap,-.005),('gain',t.gain,.001),('adopt',t['switch'],.78),
        ('polar',r.band,.94),
        ('understand',p['switch'],.29),('partial',p.gap,.24),('partial_upper',-p.gap,-.55),
        ('slopes',p.expand,.13),('loss',p.loss-q.loss,.00005),
        ('simple',p.low-cut('slim','facts').low,.20),
        ('business',h['switch'],.40),('business_expectation',j['switch'],.15),
        ('business_distance',-h.gap,-.02),('business_gap',j.gap,.14),
        ('pay_both',v.legal,.08),('block',v.harm,.28)])
    assert len(tests)==22
    return tests


def measure(src,out):
    keys,g=collection(src)
    all_choices=pd.concat(scenarios(keys,g),ignore_index=True)
    batch=['other','noise','rule','batch']
    summary=all_choices.groupby(batch).mean(numeric_only=True)
    r=license_trial(g['past'],roles()['past'])
    r['batch']=(keys-KEY)//QSIZE
    r['key']=keys
    l=r.groupby('batch').mean()
    t=fixed(summary,l)
    print(t.round(6).to_string(index=False))
    m=summary.groupby(level=[0,1,2]).mean()
    for label,frame in [('tests',t),('batches',summary.reset_index()),('means',m.reset_index()),
            ('licenses',l.reset_index()),('veto',r)]:
        frame.to_csv(out/(label+'.csv'),index=False,lineterminator='\n',float_format='%.10g')


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    src=BASE/'tables'
    if len(sys.argv)>2:
        src=out
        store(Path(sys.argv[2]),out)
    measure(src/'offices.npz',out)
