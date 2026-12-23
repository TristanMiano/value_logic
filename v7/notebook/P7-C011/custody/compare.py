"""The same number of opportunities on different dates and exact controls for rare events."""
from dates import *
from hearing import stats
from scipy.stats import beta
ROOT=HERE/'dates'


def collect(f,out):
    files=sorted(Path(f).glob('run*.npz'))
    assert len(files)==BLOCKS
    ff=[np.load(q) for q in files]
    keys=np.concatenate([q['keys'] for q in ff])
    u=json.loads((Path(f)/'config.json').read_text())
    assert u['arms']=={name:asdict(s) for name,s in catalog().items()}
    assert np.array_equal(keys,np.arange(COUNT*BLOCKS)+ORIGIN2)
    np.savez_compressed(out/'picked.npz',keys=keys,**{name:np.concatenate([q[name][-1] for q in ff],axis=1)
                        for name in ('weights','shift','variance')})


def check(src,out):
    z=np.load(src/'picked.npz')
    rows=[]
    for j,(tag,s) in enumerate(catalog().items()):
        g=z['weights'][j].astype(float)
        v=values(g,s)
        stat=stats(v,2)
        rows.append(pd.DataFrame(dict(tag=tag,batch=(z['keys']-ORIGIN2)//COUNT,
            split=z['shift'][j,:,0],loss=test_loss(v,s.goal),cash=test_loss(v),
            intends=stats(v,s.goal)['want'],**stat)))
    d=pd.concat(rows)
    h=d.groupby(['tag','batch']).mean()
    trials=[]
    steady=h.loc['steady']
    for tag in ('start','middle','finish'):
        trials.extend([('loss_'+tag,h.loc[tag].loss-steady.loss,.015),('paid_'+tag,h.loc[tag].want-steady.want,.09)])
    trials.extend([
        ('late',h.loc['finish'].loss-h.loc['train'].loss,.008),
        ('intense',steady.loss-h.loc['common'].loss,.003),
        ('only_early',h.loc['start'].loss-h.loc['all'].loss,.03),
        ('correlation',h.loc['never'].want,.45)])
    counts=[]
    for tag in ['all','truth_H','truth_G','truth_I','truth_A']:
        u=h.loc[tag]
        fail=u.want>0. if tag=='all' else u.intends<1.
        x=int(fail.sum())
        ceiling=1. if x==BLOCKS else beta.ppf(.99,x+1,BLOCKS-x)
        req=.025 if tag=='all' else .12
        counts.append([tag,BLOCKS,x,ceiling,req,int(ceiling<req)])
    risk=pd.DataFrame(counts,columns='arm blocks exceptions upper threshold clear'.split())
    tests=intervals(trials)
    assert (h.loc['never'].split==0).all()
    table=h.groupby('tag').mean()
    for name,frame in [('means',table.reset_index()),('tests',tests),('exact',risk),('blocks',h.reset_index())]:
        frame.to_csv(out/(name+'.csv'),index=False,lineterminator='\n',float_format='%.10g')
    print(table[['loss','split','want','picky','bid','undo','any_effect']].round(5).to_string())
    print(tests.round(5).to_string(index=False))
    print(risk.to_string(index=False))


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    src=ROOT
    if len(sys.argv)>2:
        collect(Path(sys.argv[2]),out)
        src=out
    check(src,out)
