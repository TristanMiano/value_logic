"""How much does a repeated fit help predict subsequent losses?"""
from forecast import *
from summary import interval,contrasts,table


def grade(work,tests=range(20,68)):
    primary,report,details=[],[],[]
    for n in [8,12]:
        x=np.stack([np.load(work/'chain'/str(n)/str(k)/'forecast.npz')['results']
                    for k in tests])
        assert np.isfinite(x).all()
        for y in ['energy','actual','maximum','good']:
            idx=LOSSES.index(y)
            np.testing.assert_allclose(x[...,idx],np.broadcast_to(x[:,:1,...,idx],x[...,idx].shape),
                                       atol=1.e-9)
        assert abs(x[:,MENU.index('oracle'),...,LOSSES.index('annual')]).max()<1.e-9
        assert abs(x[:,MENU.index('oracle'),...,LOSSES.index('release')]).max()<1.e-8
        assert x[...,LOSSES.index('rank')].min()>-.4
        def q(method,what):
            return x[:,MENU.index(method),1,2,NAMES.index('joint'),LOSSES.index(what)]
        sample=[('power',q('vote','mse')-q('back','mse'),'>',.025),
                ('price',q('back','squared')-q('two','squared'),'>',.002),
                ('bias',q('back','bias'),'<',-.035),
                ('repeat',q('pair','mse')-q('two','mse'),'>',.006),
                ('loss',q('distinct','absolute'),'<',.045),
                ('policy',q('one','annual')-q('distinct','annual'),'>',.004),
                ('priority',q('distinct','rank'),'>',.10),
                ('budget',q('two','release'),'<',.015)]
        primary.extend((f'{f}{n}',v,dir,c) for f,v,dir,c in sample)
        for i,c in enumerate(MENU):
            for m,count in enumerate(CAP):
                for depth in range(3):
                    for j,method in enumerate(NAMES):
                        y=x[:,i,m,depth,j]
                        report.append(dict(board=n,reader=c,size=count,layer=depth+1,teacher=method,
                                       **dict(zip(LOSSES,y.mean(0))),
                                       **interval(y[:,LOSSES.index('annual')])))
            for j,method in enumerate(NAMES):
                for k,line in zip(tests,x[:,i,1,-1,j]):
                    val=dict(zip(LOSSES,line))
                    details.append(dict(board=n,reader=c,teacher=method,seed=k,
                                    **{q:val[q] for q in ('actual','estimate','mse','squared',
                                                          'annual','rank','maximum')}))
    z=contrasts(work,'forecast',primary,True)
    print('forecast',sum(v['cleared'] for v in z),len(z))
    table(work,'forecast_prices',report)
    table(work,'forecast_runs',details)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
