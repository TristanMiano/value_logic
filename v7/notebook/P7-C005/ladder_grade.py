"""Retest the fixed simultaneous offer, including its charges."""
from needle import RULES,np,sys,Path
from book import table,grade,interval
from trustees_grade import IDS


def main(work):
    tests=[]
    fields=('fraction','price','purchase','debit','reordered','changed','share','loss')
    points=[]
    tails=[]
    shifted=[]
    for n in (8,12):
        full=np.stack([np.load(work/'needle_menu'/str(n)/f'{i}.npy') for i in IDS])
        x=full.mean(1)
        for a,i in enumerate(IDS):
            for b in (0,1):
                for k in ('ladder','feedback','wheel','grid'):
                    v=full[a,b,RULES.index(k)]
                    tails.append(dict(n=n,i=i,d=b,rule=k,end=v[-1,0],
                          last64=v[-64:,0].mean(),low=v[:,0].min(),
                          **dict(zip(fields,v[-64:].mean(0)))))
        y=x.mean(2)
        out=x[:,:,-1,0].T
        by=lambda k: RULES.index(k)
        l=by('ladder')
        dif=out[l]-out[0]
        for tag,v,op,cut in [('upper',dif,'<',.02),('lower',dif,'>',-.02),
                        ('salary',y[:,0,3]-y[:,l,3],'>',.00005),
                        ('grid',out[by('grid')]-out[l],'>',.03),
                        ('parent',y[:,l,5],'>',.95),
                        ('limited',out[by('feedback_one')]-out[l],'>',.10)]:
            tests.append((f'{n}_{tag}',v,op,cut))
        for q in ('ladder','feedback','grid'):
            a,b=by('wheel'),by(q)
            for tag,values in [('last',out[a]-out[b]),('average',y[:,a,0]-y[:,b,0]),
                               ('expense',y[:,a,3]-y[:,b,3])]:
                shifted.append(dict(board=n,reference=q,metric=tag,
                                    **interval(values,18)))
        for j,k in enumerate(RULES):
            points.append(dict(n=n,rule=k,end=out[j].mean(),**dict(zip(fields,y[:,j].mean(0)))))
    grade(work,'ladder_tests',tests,IDS)
    table(work,'ladder_total',points)
    table(work,'ladder_detail',tails)
    table(work,'ladder_rotation',shifted)


if __name__=='__main__':
    main(Path(sys.argv[1]))
