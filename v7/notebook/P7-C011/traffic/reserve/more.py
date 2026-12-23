"""Unlisted economies with an unannounced change of service leverage."""
from newtown import *
from exam import *

def interview(w,L,b,e):
    p=.70
    q=.30 if e>0 else .70
    d=np.log(p/(1.-p))/b
    c=L*(1.-p)*d*.40/(1.-L*(1.-p)/p)
    assert 0<c<.09
    debit=.60*c
    left=ask(w,.125-debit,p,q)
    right=ask(w,.125,p,1.-q)
    return 1. if left>right else .2


def record(w,tree,j,k,x):
    L,b,e,a=FURTHER[j]
    wh=shift(w,0.)
    pricesign=sign(w)
    old=diff(formula(x,L,b,e*a))
    neutral=diff(formula(x,L,b,0.))
    i,_=book_query(wh,tree)
    t,r=TYPES[i]
    s,h=guess(wh)
    mag=interview(w,s,h,pricesign)
    actual=diff(behavior(x,CASH,w))
    flags=dict(batch=(k-STARTING)//4,key=k,world=j,weight=L,beta=b,direction=e,
               strength=a,sign=int(e==pricesign),estimate=mag,correct=int(mag==a),ident=i)
    for l,v in [('old',actual),('ideal_zero',neutral),('zero',diff(behavior(x,CASH,wh))),
               ('prior',diff(formula(x,L,b,e*.6))),('coded',diff(formula(x,t,r,pricesign))),
               ('code_avg',diff(formula(x,t,r,pricesign*.6))),('continuous',diff(formula(x,s,h,pricesign))),
               ('more',diff(formula(x,s,h,pricesign*mag)))]:
        flags[l]=np.mean((v>0.)==(old>0.))
        flags[l+'_loss']=gain(old,v).mean()
        flags[l+'_past']=np.mean((v>0.)==(actual>0.))
    return flags


def part(args):
    k,g=args
    t=committee(HERE/'questions.json')
    x=tasks(k,1024)
    return pd.DataFrame([record(w,t,j,k,x) for j,w in enumerate(g)])


def score_file(f,out):
    g=np.load(f)['g']
    assert g.shape==(36,128,52)
    with ProcessPoolExecutor(8) as workers:
        d=pd.concat(list(workers.map(part,enumerate(np.swapaxes(g,0,1),STARTING))),ignore_index=True)
    agg=d.groupby(['strength','batch']).mean()
    a,b=agg.loc[1.],agg.loc[.2]
    u=d.groupby('batch').mean()
    tests=intervals([
        ('miss',a.coded_loss-a.old_loss,.00002),
        ('use',a.coded,.90),
        ('weak',b.old-b.coded,.005),
        ('value',b.coded_loss-b.ideal_zero_loss,.00005),
        ('read',a.sign-b.sign,.04),
        ('cost',u.prior_loss,.000005),
        ('extra',u.more-u.continuous,.002),
        ('recover',u.correct,.68)])
    print(tests.to_string(index=False))
    for name,df in [('new_means',d.groupby('strength').mean().reset_index()),
            ('new_batches',agg.reset_index()),('new_tests',tests),('new_markets',d.groupby('world').mean().reset_index())]:
        df.to_csv(out/(name+'.csv'),index=False,lineterminator='\n',float_format='%.10g')


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    if len(sys.argv)>2:
        g=population(Path(sys.argv[2]))
        f=out/'new.npz'
        np.savez_compressed(f,g=g)
    else:
        f=HERE/'tables'/'new.npz'
    score_file(f,out)
