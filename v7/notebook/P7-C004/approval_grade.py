"""Evaluate local authority and alternatives on the same neural lineages."""
from mandate import *
from summary import table,interval,contrasts


def loadsets(work,n,tests):
    rows=[]
    for k in tests:
        root=Path(work)/'chain'/str(n)/str(k)
        with np.load(root/'approval.npz') as p:
            stats,offers0=p['decisions'],p['protocols']
        with np.load(root/'mandate.npz') as p:
            schedules=p['result']
        assert np.isfinite(schedules).all() and np.isfinite(stats).all()
        # In a duplicate between two programs, report the share
        # assigning authority only if the implementation really differs.
        assert np.isfinite(offers0).all()
        np.testing.assert_allclose(offers0[...,1:7].sum(-1),1.,atol=1.e-8)
        np.testing.assert_allclose(offers0[:,:,:,-1,:,:,:,:,DEEDS.index('annual')],0.)
        for i,goal in enumerate(TARGETS):
            for j,news in enumerate(VALUES):
                loc=stats[NEWS.index(news),1,1,-1,NAMES.index(goal),TRIAL.index('regret')]
                np.testing.assert_allclose(loc,schedules[i,j,:,0].mean(),atol=1.e-8)
        rows.append((stats,offers0,schedules.mean(2)))
    return [np.stack(q) for q in zip(*rows)]


def grade(work,tests=range(20,68)):
    main,actual,control,panel,detail = [],[],[],[],[]
    for n in [8,12]:
        d,b,m=loadsets(work,n,tests)
        def acts(h,name='informed',goal='joint'):
            return d[:,NEWS.index(h),1,1,-1,NAMES.index(goal),TRIAL.index(name)]
        def which(c,goal='joint'):
            return b[:,3,1,0,COVERS.index(c),2,1,-1,NAMES.index(goal),DEEDS.index('rehearse')]
        def plan(field,h=.35,goal='joint'):
            return m[:,TARGETS.index(goal),VALUES.index(h),ROWS.index(field)]
        tests0 = [('accurate',acts(.35)-acts(.35,goal='win'),'>',.55),
                  ('stay',acts(.35,'energy','win')-acts(.35,'energy'),'>',.30),
                  ('pay',acts(.75,'first')-acts(.75,'first','win'),'>',.10),
                  ('drop',acts(1.05,'release','win')-acts(1.05,'release'),'>',.68),
                  ('agree',acts(.35,'offer'),'<',.06),
                  ('schedule',plan('gain'),'>',.012),
                  ('delay',plan('delay'),'>',.20),
                  ('refresh',which(.5)-which(.5,'win'),'>',.55),
                  ('coverage',which(.5)-which(.9),'>',.55)]
        if n==8:
            tests0 += [('horizon',plan('gain',.75,'win'),'>',.06),
                       ('toll',plan('hire',.75,'win'),'>',.62)]
        main.extend((f'{k}{n}',x,o,s) for k,x,o,s in tests0)
        for i,h in enumerate(NEWS):
            for j,fee in enumerate(FEES):
                for k,goal in enumerate(NAMES):
                    keys=dict(nboard=n,teacher=goal,information=h,fee=fee)
                    for size,u in enumerate(CAP):
                        for q in range(3):
                            v=d[:,i,j,size,q,k]
                            actual.append(dict(**keys,group=u,depth=q+1,
                                       **dict(zip(TRIAL,v.mean(0))),
                                       **interval(v[:,TRIAL.index('informed')])))
                    if j==1 and (goal in TARGETS or h==.75):
                        for r,ra in enumerate(ARCHIVE):
                            for s,depth in enumerate(COVERS):
                                for t,sub in enumerate(STORAGE):
                                    if goal not in TARGETS and (r!=0 or sub!=.50):
                                        continue
                                    z=b[:,i,j,r,s,t,1,-1,k]
                                    control.append(dict(**keys,file=ra,fraction=depth,retain=sub,
                                                        **dict(zip(DEEDS,z.mean(0))),
                                                        **interval(z[:,DEEDS.index('annual')])))
        for i,name in enumerate(TARGETS):
            for j,value in enumerate(VALUES):
                v=m[:,i,j]
                col=dict(nboard=n,teacher=name,information=value)
                panel.append(dict(**col,**dict(zip(ROWS,v.mean(0))),
                                  **interval(v[:,ROWS.index('gain')])))
                for k,r in zip(tests,v):
                    detail.append(dict(**col,seed=k,**dict(zip(ROWS,r))))
    result=contrasts(work,'approval',main,True)
    print('approval',sum(row['cleared'] for row in result),len(result))
    for title,rows in [('rules',actual),('contracts',control),('schedules',panel),('runs',detail)]:
        table(work,'approval_'+title,rows)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
