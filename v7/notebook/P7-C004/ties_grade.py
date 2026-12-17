"""Score the interventions on independent worlds including two new sets of students."""
from pathlib import Path
import sys
import ast
import numpy as np
from summary import interval,table
from tunnel_grade import exact
from rebuild_grade import READOUT,PENALTIES


def constants():
    tree=ast.parse(Path(__file__).with_name('ties.py').read_text(encoding='utf-8'))
    return [ast.literal_eval(stmt.value) for stmt in tree.body if isinstance(stmt,ast.Assign)]


ARMS,DETAIL=constants()


def data(d):
    with np.load(d/'ties.npz') as f:
        q,z,p,r=[f[h] for h in ('metrics','detail','parameters','direct')]
    assert np.isfinite(q).all() and np.isfinite(z).all()
    # A has exactly the same incentive in the three middle arms and the
    # two archived-vs-independent arms. Its measured gain cannot change.
    for l,m in [(4,5),(4,6),(1,2)]:
        np.testing.assert_allclose(q[...,l,4],q[...,m,4],atol=1.e-6)
    np.testing.assert_allclose(p[0,:,0],p[1,:,0],atol=1.e-10)
    for i in [0,1]:
        a,b,c=p[i,:,0],p[i,:,1],p[i,:,8]
        np.testing.assert_allclose(a@b,a@c,atol=1.e-10)
        np.testing.assert_allclose((b+c)/2,a*(a@b),atol=1.e-10)
        assert abs(a@p[i,:,9])<1.e-10
    np.testing.assert_allclose(q[...,1,:,2],np.sum(z[...,0]*z[...,3],axis=2),atol=2.e-6)
    return q,z,r.mean(0)


def grade(work,keys=range(401,437)):
    trials,detail,grades,bounds,tests=[],[],[],[],[]
    for n in (8,12):
        q,z,r=[np.stack(u) for u in zip(*(data(work/'rebuild'/str(n)/str(k)) for k in keys))]
        def get(i,l=2):
            return q[:,2,1,1,i,l]
        def cut(i,m=0,s=3):
            return z[:,2,1,m,i,s]
        def add(label,v,h,u=None,how='>'):
            tests.append((f'{label}{n}',v,how,h if n==8 or u is None else u))
        add('exact',get(4)-get(0),.10,.15)
        add('separate',get(4)-get(5),.13,.20)
        add('moves',get(4,1),.94)
        add('resolved',cut(4),.84)
        add('opposed',cut(6),.30,how='<')
        add('common',cut(6,1),.93)
        add('large',get(7)-get(0),.12,.16)
        add('cost',get(0,3)-get(7,3),.0015,.00045)
        add('agreement',get(1)-get(8),.025,how='abs<')
        add('real',get(1,3)-get(8,3),.0017,.0007)
        add('tied',cut(1,s=5)-cut(8,s=5),.0014,.0005)
        add('noise',get(9),.80)
        for l in range(3):
            for j,arm in enumerate(ARMS):
                for g,size in enumerate([1,16]):
                    row=dict(nboard=n,layer=l+1,arm=arm,group=size)
                    for p,reg in enumerate(PENALTIES):
                        values=q[:,l,g,p,j]
                        ok=(values[:,:2]>=.75).all(1)&(values[:,2]>=.80)
                        grades.append(dict(**row,reg=reg,
                                **dict(zip(READOUT[:8],values.mean(0)[:8])),
                                direct=r[:,j].mean(),**exact(ok)))
                        if (l,g,p)==(2,1,1):
                            point=exact(ok,.05/20)
                            bounds.append(dict(**row,**point,cleared=int(point['lower']>.80)))
                            for k,y in enumerate(values):
                                trials.append(dict(**row,world=keys[k],
                                    **dict(zip(READOUT[:8],y[:8])),direct=r[k,j],
                                    on_ties=cut(j)[k],off_ties=cut(j,m=1)[k],
                                    tied_gain=cut(j,s=5)[k],active_gain=cut(j,m=1,s=5)[k]))
                    for m,state in enumerate(['equal','different']):
                        obs=z[:,l,g,m,j]
                        detail.append(dict(**row,counts=state,
                                      **dict(zip(DETAIL,obs.mean(0))),**interval(obs[:,3])))
    assert len(tests)==24
    report=[]
    for name,net,how,b in tests:
        iv=interval(net,len(tests))
        yes={'>':iv['lower']>b,'<':iv['upper']<b,'abs<':max(-iv['lower'],iv['upper'])<b}
        report.append(dict(test=name,**iv,direction=how,target=b,cleared=int(yes[how])))
    table(work,'ties',report)
    table(work,'ties_units',[dict(world=k,**{tag:v[i] for tag,v,_,_ in tests}) for i,k in enumerate(keys)])
    for key,rows in [('jobs',trials),('situations',detail),('grade',grades),('strong',bounds)]:
        table(work,'ties_'+key,rows)
    print(sum(row['cleared'] for row in report),24,sum(row['cleared'] for row in bounds),20)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
