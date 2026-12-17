"""Reconcile three measurements of transfer. Report summaries per lineage."""
from summary import interval,table,contrasts
from carry import *
from distill import SPECTRUM,FILTER,ORDERS
from corners import ROUTES,CUTS,FIELDS
from lineages import TRACK
from prizes import BASIS,FAMILIES


def collect(work,n,tests):
    runs=[]
    for k in tests:
        root=Path(work)/'chain'/str(n)/str(k)
        def load(name):
            with np.load(root/(name+'.npz')) as f:
                return dict(f)
        a,b,c,d=[load(name) for name in ['carry','distill','corners','lineages']]
        v=a['values']
        assert a['residual']<1.e-4
        prof=b['profiles']
        effects=b['scores']
        shifts=c['out']
        pairs=d['out']
        for data in (v,prof,effects,shifts,pairs):
            assert np.isfinite(data).all()
        for moment,row in [(0,'initial'),(1,'early'),(-1,'successor')]:
            np.testing.assert_allclose(v[moment,1,-1,:,:,MEASURE.index('earn')],
                                       effects[FILTER.index(row),:,:,ORDERS.index('gain')],
                                       rtol=.05,atol=.00010)
        np.testing.assert_allclose(shifts[0,:len(NAMES),FIELDS.index('gain')],
                                   effects[FILTER.index('successor'),:,:,0].mean(1),atol=1.e-10)
        np.testing.assert_allclose(prof[:,0],shifts[0,:len(NAMES),0],atol=1.e-10)
        np.testing.assert_allclose(b['corr'][:,28],shifts[0,:len(NAMES),FIELDS.index('corner')],
                                   atol=1.e-7)
        np.testing.assert_allclose(shifts[:,:,FIELDS.index('gain')],
                                   shifts[:,:,8:11].sum(2),atol=1.e-9)
        runs.append([v,a['rank'].reshape(HOPS+1,2,3,-1),prof,b['corr'],b['early'],
                     effects,shifts,pairs,b['s']])
    return tuple(np.stack(cols) for cols in zip(*runs))


def grade(work,tests=range(20,68)):
    fixed,spectrum=[],[]
    stages,details,profiles,uses,routes,features,repeat,filters=[],[],[],[],[],[],[],[]
    for n in [8,12]:
        v,rank,prof,corr,early,effects,shift,twins,amp = collect(work,n,tests)
        result = v.mean(-2)
        def term(key='energy',method='joint',step=-1,m=1):
            return result[:,step,m,-1,NAMES.index(method),MEASURE.index(key)]
        def win(key):
            return term(key,'win')
        def change(key,mode='win',cut='all'):
            return shift[:,CUTS.index(cut),list(ROUTES).index(mode),FIELDS.index(key)]
        def pair(key):
            return twins[:,-1,0,TRACK.index(key)]
        s=term()
        primary=[('joint',s,'>',.22),('leader',s-win('energy'),'>',.18),
                 ('group',s-term(m=0),'>',.12),
                 ('loss',term(step=1)-s,'>',.27),
                 ('match',term('same'),'>',.65),
                 ('repair',term('old_loss')-term('direct_loss'),'>',.11),
                 ('price',win('ratio'),'<',.16),
                 ('reset',win('scale_loss')-win('old_loss'),'>',.20),
                 ('reward',term('earn')-term('earn','permuted'),'>',.00025)]
        if n==8:
            primary.extend([('improve',win('earn')-win('teach'),'>',.0005),
                            ('balance',win('earn')-term('earn','balance'),'>',.002)])
        fixed += [(f'{k}{n}',obs,op,cut) for k,obs,op,cut in primary]
        challenge=[('share',change('fraction'),.92),('joint',change('effective','joint'),4),
                   ('hit',change('corner'),.55),('opposite',change('corner','opposite'),.55),
                   ('mixed',change('corner','trade')-change('corner','interference'),.30),
                   ('remove',change('gain',cut='random')-change('gain',cut='security'),.0004),
                   ('without',change('gain',cut='hold')-change('gain',cut='clear'),.0004),
                   ('singular',change('gain')-effects[:,FILTER.index('omit'),0,:,0].mean(1),.0004),
                   ('line',pair('output'),.60),('favor',pair('agree'),.30),
                   ('oppose',pair('opposed'),.20),('offer',pair('capture')-pair('clear'),.10)]
        spectrum += [(f'{k}{n}',obs,'>',cut) for k,obs,cut in challenge]
        for i,goal in enumerate(NAMES):
            col=dict(nboard=n,teacher=goal)
            for mi,m in enumerate(CAP):
                for depth in range(3):
                    u=rank[:,:,mi,depth,i]
                    for j,t in enumerate(SELECTED):
                        z=result[:,j,mi,depth,i]
                        stages.append(dict(**col,m=m,depth=depth+1,year=t,
                                           deficient=(u[:,t]<WIDTH).mean(),
                                           minimum=u[:,t].min(),
                                           **dict(zip(MEASURE,z.mean(0))),
                                           **interval(z[:,0])))
            for pos,k in enumerate(tests):
                p=result[pos,-1,1,-1,i]
                q=twins[pos,-1,i]
                details.append(dict(**col,seed=k,initial=p[MEASURE.index('teach')],
                                    late=p[MEASURE.index('earn')],power=p[0],
                                    agree=p[3],order=prof[pos,i,2],
                                    capture=corr[pos,i,28],route=q[TRACK.index('output')],
                                    often=q[TRACK.index('paid')]))
            profiles.append(dict(**col,**dict(zip(SPECTRUM,prof[:,i].mean(0))),
                            **{f'r{j+1}':x for j,x in enumerate(amp[:,i].mean(0))},
                            **interval(prof[:,i,2])))
            for j,label in enumerate(BASIS):
                v0=corr[:,i,j]
                features.append(dict(**col,basis=label,early=early[:,i,j].mean(),
                             strongest=(corr[:,i].argmax(-1)==j).mean(),**interval(v0)))
            for j,label in enumerate(FILTER):
                h=effects[:,j,i]
                filters.append(dict(**col,method=label,**dict(zip(ORDERS,h.mean((0,1)))),
                                    **interval(h[:,:,0].mean(1))))
                for b,label0 in enumerate(FAMILIES[:8]):
                    uses.append(dict(**col,method=label,family=label0,**interval(h[:,b,0])))
            for j,length in enumerate([1,5],start=1):
                pair_data=twins[:,j,i]
                repeat.append(dict(**col,steps=length,**dict(zip(TRACK,pair_data.mean(0))),
                                   **interval(pair_data[:,TRACK.index('output')])))
        for i,path in enumerate(ROUTES):
            for j,cut in enumerate(CUTS):
                u=shift[:,j,i]
                routes.append(dict(nboard=n,route=path,cut=cut,**dict(zip(FIELDS,u.mean(0))),
                                   **interval(u[:,FIELDS.index('gain')])))
    for label,tests0 in [('carry',fixed),('corners',spectrum)]:
        z=contrasts(work,label,tests0,True)
        print(label,sum(v['cleared'] for v in z),len(z))
    for title,rows in [('carry_years',stages),('carry_runs',details),('distill',profiles),
                        ('distill_prizes',features),('distill_controls',filters),
                        ('distill_users',uses),('corners_routes',routes),('lineages',repeat)]:
        table(work,title,rows)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
