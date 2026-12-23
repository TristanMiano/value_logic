"""Development and evaluation panels. One paired evolutionary history per independent market."""
from evolve import *
from scipy.stats import t as student,beta as betadist

EARLY=['none','rush','smart','choice','brief']
def generated(key,alt=False):
    rng=np.random.default_rng([key,512341])
    if alt:
        return Market(rng.uniform(.14,.5),rng.uniform(1.,11.))
    return Market(rng.uniform(.24,.43),rng.uniform(3.,8.))


def rulers(w,tau=200.):
    """Evolution of a small individual difference in willingness, without further deliberate edits.
    Measure a reaction slope with changes in the competitor's aid, then challenge the forecast.
    """
    k=1.e-4
    # Best response of a cash-only judge to an exogenously committed counterpart.
    def reply(q):
        l,h=0.,1.
        for _ in range(48):
            t=(l+h)/2
            p=expit(w.beta*(t-q))
            if t<w.beta*(1.-p)*(w.g-.5*t*t):
                l=t
            else:
                h=t
        return .5*(l+h)
    slope=(reply(w.zero+k)-reply(w.zero-k))/(2*k)
    o=auction(w)
    # Equal-weight contest against the partner or a resident comparator
    d=o.revenue[Z+1,Z]
    from_same=expit(tau*(d-o.revenue[Z,Z+1]))
    outside=expit(tau*(d-o.revenue[Z,Z]))
    def expected(share):
        return share*from_same+(1.-share)*outside
    threshold=(.5-outside)/(from_same-outside)
    a=o.target[Z,Z]
    return dict(alpha=w.slope,numerical=slope,root=threshold,delta=abs(threshold-slope),
                below=.5-expected(slope-.15),above=expected(slope+.15)-.5,
                appointment=A[a],direct=o.bid[Z,Z],other=o.revenue[Z,a]-o.revenue[a,Z],
                local=w.local,g=w.g,beta=w.beta)


def setup(w):
    return (panel((-1.,0.,1.),EARLY)+
            [('none',0,w.slope-.15),('none',0,w.slope+.15)])


def studied(keys,second=False,**kw):
    frames=[]
    for k in keys:
        w=generated(k,second)
        d=branches(w,6,setup(w),np.array([k]),**kw)
        d['rate']=np.where(d.lambda_.isin([-1.,0.,1.]),d.lambda_.map({-1.:'equal',0.:'global',1.:'local'}),
                           np.where(d.lambda_>w.slope,'above','below'))
        for name,val in rulers(w).items():
            d[name]=val
        frames.append(d)
    return pd.concat(frames,ignore_index=True)


def overview(d):
    names=['birth','sd','retire','disp','cash','help','bought','temporary','pcost','higher']
    return d.groupby(['mode','inherit','rate'])[names].mean().round(4)


if __name__=='__main__':
    d=studied(range(24))
    Path(sys.argv[1]).mkdir(exist_ok=True,parents=True)
    d.to_csv(Path(sys.argv[1])/'develop.csv',index=False,lineterminator='\n')
    print(overview(d).to_string())
