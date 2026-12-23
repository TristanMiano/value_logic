"""Forecasts for contested offers. All measurements use a whole independently drawn market."""
from owners import *
from scipy.stats import t as student, beta

def crossover(h):
    a,C,H=h[:3]
    return float(((C[0]-C[-1])+a[0]*(H[0]-H[-1]))/(a.size-1))


def calendar(h,key,design):
    a,C,H=h[:3]
    b=crossover(h)
    N=len(a)-1
    assert b>0
    for name,g in [('low',.40*b),('high',.72*b),('near',.94*b),('over',1.01*b),
                   ('open',.05),('fixed',.10),('good',.20)]:
        q=h.at(g)
        w=q.utility()[0]
        work=solve(q)
        first=solve(q,1.,power=(np.arange(len(a))==0))
        later=solve(q,1.,power=(np.arange(len(a))>0))
        allr=solve(q,1.)
        light=solve(q,theta=.25)
        half=solve(q,theta=.5)
        family=solve(q,theta=.75)
        j=work.end[0]
        own=int(w.argmax())
        jp=allr.end[0]
        fee=int(allr.owner[0]>=0)
        bought=int(allr.owner[0]==0)
        delta=w[jp]-fee-w[j]
        marginal=w[jp]-fee-w[later.end[0]]+int(later.owner[0]>=0)
        assert marginal>=-1.e-9
        assert np.isclose(w[first.end[0]]-(first.owner[0]>=0),max(w[own]-1.,w[j]))
        assert not fee or abs(w[own]-w[jp])<1.e-9
        assert solve(q,theta=0.).end[0]==own
        # Trusted delegate performs the same scheduled visits but every retirement
        # returns to the founding threshold. Allow the founder to choose the endpoint.
        wret=q.n*(q.private_bill-q.private_bill[0]-a[0]*(q.private-q.private[0]))
        reset=w+wret
        assert reset.argmax()>=own and wret.min()>-1.e-8
        yield dict(key=key,design=design,price=name,switch=b,g=g,
                   fixed=own,light=light.end[0],half=half.end[0],family=family.end[0],full=j,
                   founder=first.end[0],universal=jp,paid=fee,personal=bought,individual=int(first.owner[0]>=0),
                   pay_and_lose=int(fee and delta<-.01),own_and_lose=int(bought and delta<-.01),
                   same=int(fee and j==jp),no_buy_loss=int(not fee and delta<-.01),
                   loss=int(delta<-.01),gain=int(delta>.01),all_gain=delta,one_gain=w[first.end[0]]-w[j]-(first.owner[0]>=0),
                   residual=marginal,accuracy_fee=w[own]-w[j],private=q.private[j],
                   retirement_gain=reset.max()-w[own],reset=int(reset.argmax()),
                   cash=q.cash[j]-q.cash[0],help=q.help[j]-q.help[0],oldvalue=w[j]-w[0])


def create(keys,designs=('steps','heterogeneous','bursts')):
    return pd.DataFrame(x for key in keys for design in designs for x in calendar(uneven(key,design=design),key,design))


def tests(d):
    out=[]
    for tag,t in d.groupby('design'):
        lo,hi,near,over,op,fi,gd=[t[t.price==p].set_index('key').sort_index()
                                 for p in ('low','high','near','over','open','fixed','good')]
        assert all(t.index.equals(lo.index) for t in (hi,near,over,op,fi,gd))
        gap=lo.full-hi.full
        gain=(hi.g-lo.g)*gap.clip(lower=0)
        measures=[
            ('decline',(gap>=5)*1.,.74),
            ('weight',(lo.family>=hi.family+5)*1.,.62),
            ('regret',gain,.61),
            ('restrict',hi.light-hi.full,30.),
            ('moderate',hi.light-hi.fixed,8.),
            ('ramp',hi.fixed-lo.fixed,9.),
            ('jump',over.full-near.full,85.),
            ('interest',lo.private-hi.private,.054),
            ('pressure',lo.pay_and_lose,.52),
            ('disposition',-lo.all_gain,.22),
            ('still_useful',hi.all_gain,.67),
            ('price',near.all_gain,3.5),
            ('latent',op.no_buy_loss,.065 if tag=='bursts' else .17),
            ('flat',fi.pay_and_lose,.31),
            ('high',gd.gain,.75),
            ('expire',near.retirement_gain,1.9)]
        for name,v,threshold in measures:
            out.append((tag,name,np.asarray(v),threshold))
    z=[]
    for tag,name,v,target in out:
        assert np.isfinite(v).all()
        sd=v.std(ddof=1)
        n=len(v)
        mean=v.mean()
        radius=student.isf(.025/len(out),n-1)*sd/(n**.5)
        low,high=mean-radius,mean+radius
        if name in ('decline','weight','pressure','latent','flat','high'):
            x=int(v.sum())
            low=beta.ppf(.025/len(out),x,n-x+1) if x>0 else 0.
            high=beta.isf(.025/len(out),x+1,n-x) if x<n else 1.
        z.append((tag,name,mean,sd,n,low,high,target,int(low>target)))
    return pd.DataFrame(z,columns='design contrast mean sd n low high target clear'.split())


def describe(d):
    return d.drop(columns='key').groupby(['design','price']).mean().reset_index()


def report(d,folder):
    folder=Path(folder)
    folder.mkdir(exist_ok=True,parents=True)
    for tag,t in [('routes',d),('avg',describe(d)),('tests',tests(d))]:
        t.to_csv(folder/(tag+'.csv'),index=False,lineterminator='\n',float_format='%.11g')


if __name__=='__main__':
    import concurrent.futures
    subset='pilot' if len(sys.argv)<3 else sys.argv[2]
    if subset=='pilot':
        d=create(np.arange(64))
        print(tests(d).pivot(index='contrast',columns='design',values='mean').round(3))
    elif subset=='test':
        with concurrent.futures.ProcessPoolExecutor(4) as pool:
            parts=list(pool.map(create,np.arange(170001,170513).reshape(16,-1)))
        d=pd.concat(parts,ignore_index=True)
        report(d,sys.argv[1])
        t=tests(d)
        print(t[t.clear==0].to_string(index=False))
    else:
        raise ValueError(subset)
