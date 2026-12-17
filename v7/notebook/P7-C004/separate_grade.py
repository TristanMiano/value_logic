"""Coverage, coordination costs and communication under two histories."""
from commission import *
from summary import contrasts

SHARE=(0,16,64,128,192,256)


def files(work,n,keys):
    for k in keys:
        with np.load(work/'rebuild'/str(n)/str(k)/'separate.npz') as f:
            yield f['gains'].astype(float),f['agreement'].astype(float),f['broadcast']


def main(work):
    trials,tests,table_rows,conditions=[],[],[],[]
    for n in (8,12):
        cal,base,_=[np.stack(z) for z in zip(*files(work,n,range(1,5)))]
        gains,matches,info=[np.stack(z) for z in zip(*files(work,n,KEYS))]
        old=install(cal[:,-1],base[:,-1],'neural')
        assert old==(4 if n==8 else 7)
        def add(k,x,target):
            tests.append((f'{k}{n}',x,'>',target))
        add('match',matches[:,-1,old,old]-matches[:,0,old,old],.04 if n==8 else .07)
        direct=info[:,1,2]
        alt=gains[:,0,:,11].mean(1)
        premium=direct-alt+PRESSURE*(1.-matches[:,0,11,11])
        add('saving',premium,.003 if n==8 else .005)
        add('exact',matches[:,0,10,10]-matches[:,0,11,11],0.)
        add('gain',alt-gains[:,0,:,10].mean(1),0.)
        for a,shared in enumerate(SHARE):
            g=gains[:,a]
            v=matches[:,a]
            for env,j in [('previous',old),('new',install(cal[:,a],base[:,a],'neural')),
                          ('public',install(cal[:,a],base[:,a],'open'))]:
                trust=renew(g,v,'open',j,PRESSURE)
                before=g[:,:,j]-DUE-PRESSURE*(1.-v[:,j,j,None])
                after=g[:,:,11]-PRESSURE*(1.-v[:,11,11,None])-CHANGE
                approve=(after>before).all(1)
                broadcast=(direct[:,None]-CHANGE>before).all(1)
                steady=trust[:,0]
                if not shared and env=='previous' and n==12:
                    add('lost',1.-steady,.18)
                # The active fee applies to every installed incumbent. In the
                # public arm it can apply to the proposal itself, so report
                # approval only if the contract actually changes.
                metrics=dict(match=v[:,j,j],award=g[:,:,j].mean(1),remain=steady,
                   dependent=trust[:,7],surplus=before.mean(1),actual=approve,
                   consent=broadcast,switch=approve*steady,switch_bit=broadcast*steady,
                   upgrade=(after-before).mean(1),replace=direct-CHANGE-before.mean(1),
                   orientation=direct-g[:,:,11].mean(1)+PRESSURE*(1.-v[:,11,11]))
                if j==11:
                    for tag in ('actual','consent','switch','switch_bit','upgrade','replace'):
                        del metrics[tag]
                label=dict(nboard=n,shared=shared,appointment=env,selected=CHOICES[j])
                for key,price in metrics.items():
                    table_rows.append(dict(**label,metric=key,**interval(price.astype(float))))
                if env=='previous' and shared==0:
                    for t,k in enumerate(KEYS):
                        trials.append(dict(**label,world=k,**{key:h[t] for key,h in metrics.items()},
                                    conflicts=info[t,1,0],zeros=info[t,1,4]))
            for i in MENU['open']:
                conditions.append(dict(nboard=n,shared=shared,teacher=CHOICES[i],
                    gain=g[:,:,i].mean(),match=v[:,i,i].mean(),
                    **interval(v[:,i,i]-matches[:,-1,i,i])))
    assert len(tests)==9
    result=contrasts(work,'separate',tests,True)
    for name,rows in [('trials',trials),('methods',conditions),('price',table_rows)]:
        table(work,'separate_'+name,rows)
    print(sum(z['cleared'] for z in result),len(tests))


if __name__=='__main__':
    main(Path(sys.argv[1]))
