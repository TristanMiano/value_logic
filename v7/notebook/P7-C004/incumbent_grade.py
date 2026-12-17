"""Adoption and joint correction under complete information about each test panel."""
from incumbent import *
from summary import contrasts,table,interval
from tunnel_grade import exact


def grade(work,keys=range(401,437)):
    criteria,tests,records,main,report,jobs=[],[],[],[],[],[]
    for n in (8,12):
        u,v,c=[np.stack(a) for a in zip(*load(work,n,keys))]
        menu='open'
        fixed=renew(u,v,menu,4,.04)
        closed=renew(u,v,'neural',4,.04)
        for stat,margin in [('fee',.55),('new',.50)]:
            a=exact(fixed[:,STAT.index(stat)],.05/4)
            criteria.append(dict(nboard=n,condition=stat,**a,target=margin,cleared=int(a['lower']>margin)))
        for name,w,t in [('lesser',fixed[:,9],.002),('total',fixed[:,11],.002),
                         ('menu',fixed[:,11]-closed[:,11],.001),
                         ('screen',closed[:,20],.003 if n==8 else .001)]:
            tests.append((f'{name}{n}',w,'>',t))
        # Verify the same-best-response test with a direct payoff sum.
        ids=MENU['open']
        for i,k in enumerate(keys):
            def rebate(a,b,h):
                return u[i,h,[a,b][h]]-.0003*([a,b][h]==4)-.04*(1.-v[i,a,b])
            base=np.array([rebate(4,4,j) for j in [0,1]])
            rel=np.array([[[rebate(a,b,j) for j in range(2)] for b in ids] for a in ids])-base
            inc=list(ids).index(4)
            leave=ids!=4
            own=np.r_[rel[leave,inc,0],rel[inc,leave,1]]
            np.testing.assert_allclose([own.max(),rel.min(2).max(),rel.mean(2).max()],
                                       [-fixed[i,2],fixed[i,9],fixed[i,11]],atol=1.e-10)
            main.append(dict(nboard=n,world=k,**dict(zip(STAT,fixed[i]))))
            for j,label in enumerate(CHOICES):
                if j==6:
                    continue
                jobs.append(dict(nboard=n,world=k,goal=label,first=u[i,0,j],second=u[i,1,j],
                                 match=v[i,j,j],withA=v[i,4,j],withB=v[i,j,4],
                                 equal=c[i,0,j,j],different=c[i,1,j,j]))
        for setname,subset in MENU.items():
            for j in subset:
                for price in COSTS:
                    z=renew(u,v,setname,j,price)
                    row=dict(nboard=n,menu=setname,incumbent=CHOICES[j],price_rate=price)
                    # Indices of arms are categorical, so report frequencies.
                    stats={key:z[:,a].mean() for a,key in enumerate(STAT)
                           if key not in ('best','match_only','best_cash')}
                    records.append(dict(**row,**stats,**interval(z[:,11])))
                    if j==4:
                        for a in subset:
                            report.append(dict(**row,choice=CHOICES[a],share=(z[:,13]==a).mean(),
                                     by_stability=(z[:,18]==a).mean(),by_price=(z[:,19]==a).mean()))
    out=contrasts(work,'incumbent',tests,True)
    for tag,rows in [('events',criteria),('pairs',main),('table',records),
                     ('choose',report),('offers',jobs)]:
        table(work,'incumbent_'+tag,rows)
    print(sum(a['cleared'] for a in criteria),4,sum(i['cleared'] for i in out),8)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
