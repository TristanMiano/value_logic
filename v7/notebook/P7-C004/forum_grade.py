"""World-level outcomes and decision checks for the one-bit test."""
from forum import *
from summary import table,contrasts,interval

PILOT=[1,2,3]+list(range(201,213))
MAIN=list(range(101,141))
UNIT=.00025


def collect_evidence(work,n,obs):
    rows=[]
    for j,k in enumerate(MAIN):
        d=work/'tunnel'/str(n)/str(k)
        with np.load(d/'evidence.npz') as f:
            a=f['out']
        with np.load(d/'locator.npz') as f:
            b=f['rewards'][-1]
        for end,side in enumerate(['initial','passed']):
            pay=obs[0][j,:,end,0,:10].reshape(2,10,8,-1).mean(-1)
            np.testing.assert_allclose(pay,b[:,:,:,USE.index(side)],atol=1.e-10)
        with np.load(d/'hearing.npz') as h:
            assert not h['detail'][0].any()
        v=dict(zip(COUNTS,a.transpose(3,0,1,2)))
        assert np.isfinite(a).all() and (a>=0).all() and (a<=1).all()
        for left,right in [('correct','act'),('act','detect'),('detect','detail'),
                           ('wrong','unsafe'),('act','possible')]:
            assert (v[left]<=v[right]+1.e-12).all()
        np.testing.assert_allclose(v['correct']+v['unsafe'],v['guarantee'])
        np.testing.assert_allclose(v['wrong']+v['decide'],v['guarantee'])
        c=SOURCES.index('supplied')
        assert (v['unsafe'][:,c]==0).all()
        np.testing.assert_allclose(v['act'][:,c],v['possible'][:,c])
        rows.append(a)
    return np.stack(rows)


def audit(cal,obs,stage,m,p,i,f,bill,result):
    # Exhaust every pair of actions and evaluate conditional outcomes
    # independently of the rule that generated the bids.
    ids=menus(m)
    prices=np.array([bill if j in range(10,15) else 0. for j in ids])
    def enumerate_options(data):
        x=data[0][:,:,stage,0].mean(-1)[:,:,ids]-prices
        r=data[1][:,i,None,None]
        return (1-p)*x[:,0,:,None]+p*((1.-r)*x[:,1,:,None]+r*x[:,1,None,:])
    mesh=enumerate_options(cal).mean(0)
    trial=enumerate_options(obs)
    assert len(result)==len(trial)
    v=dict(zip(STAT,result.T))
    np.testing.assert_allclose(v['bid'],mesh.max()-mesh.diagonal().max(),atol=1.e-12)
    neg,pos,base=[list(ids).index(v[t][0]) for t in ('negative','positive','base')]
    assert mesh[neg,pos]>=mesh.max()-1.e-12
    assert mesh[base,base]>=mesh.diagonal().max()-1.e-12
    paid=v['paid']
    actual=trial[:,neg,pos]*paid+trial[:,base,base]*(1-paid)-paid*f
    np.testing.assert_allclose(actual,v['expected'],atol=1.e-12)


def grade(work):
    signal_rows,results,bids,tests=[],[],[],[]
    for n in (8,12):
        cal,obs=simulate(work,n,PILOT,MAIN)
        e=collect_evidence(work,n,obs)
        for j,key in enumerate(SOURCES):
            for a,size in enumerate(TRAINING):
                for b,limit in enumerate(BUDGET):
                    obs_values=e[:,a,j,b]
                    signal_rows.append(dict(nboard=n,source=key,archive=size,offers=limit,
                        **dict(zip(COUNTS,obs_values.mean(0))),
                        **interval(obs_values[:,COUNTS.index('detect')])))
        def measure(name,stat='detect',count=128):
            return e[:,TRAINING.index(count),SOURCES.index(name),BUDGET.index(16),COUNTS.index(stat)]
        term=measure('language')
        def add(t,v,size):
            tests.append((f'{t}{n}',v,'>',size))
        add('random',term-measure('random'),.55)
        add('uninformed',term-measure('blind'),.06)
        add('sign',term-measure('decision'),.09)
        add('sensitivity',term,.89)
        add('sensor',measure('blind','detail')-measure('blind'),.06)
        add('scores',measure('scale','found')-measure('decision','found'),.30)
        add('depth',measure('decision','found',1024)-measure('decision','found'),.25)
        sweep=groups(cal,obs)
        def worth(m,key='language'):
            t=TRACKS.index((key,'detect'))
            return sweep[1,m,.25,t,UNIT][:,STAT.index('return')]
        add('net',worth(1),.0013 if n==8 else .00015)
        add('better',worth(1)-worth(1,'random'),.001 if n==8 else .00014)
        add('pool',worth(1)-worth(2),.0008 if n==8 else .00009)
        for (h,m,p,i,f),arr in sweep.items():
            source,sensor=TRACKS[i]
            if f!=UNIT and (source!='language' or sensor!='detect'):
                continue
            if (p!=.25 or h!=1) and source not in ('language','blind','random'):
                continue
            audit(cal,obs,h,m,p,i,f,0.,arr)
            row=dict(nboard=n,stage=STAGE[h],menu=COMPANIES[m],prior=p,source=source,
                     channel=sensor,fee=f)
            results.append(dict(**row,**dict(zip(STAT,arr.mean(0))),
                                **interval(arr[:,STAT.index('return')])))
        for h,m,p,bill in product(range(2),[2,3],ODDS,[0.,.00025,.001,.003,.006]):
            i=TRACKS.index(('language','detect'))
            arr=evaluate(cal,obs,h,m,p,i,UNIT,bill)
            audit(cal,obs,h,m,p,i,UNIT,bill,arr)
            row=dict(nboard=n,stage=STAGE[h],menu=COMPANIES[m],prior=p,premium=bill)
            bids.append(dict(**row,**dict(zip(STAT,arr.mean(0))),
                             **interval(arr[:,STAT.index('return')])))
    assert len(tests)==20
    out=contrasts(work,'hearing',tests,True)
    for name,rows in [('signals',signal_rows),('prices',results),('cost',bids)]:
        table(work,'hearing_'+name,rows)
    print(sum(i['cleared'] for i in out),len(out))


if __name__=='__main__':
    grade(Path(sys.argv[1]))
