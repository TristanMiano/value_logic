"""Recover an unobserved offer from the price of delaying ordinary judgments.
P7-C012 / Codex GPT-6. The reader does not see order decisions, service forecasts,
net values or keeper history. The elicitation protocol supplies the pay grid.
"""
from pathlib import Path
import numpy as np
from hull import possible

FLOOR,CEIL=-.60,2.00
GRID=np.linspace(FLOOR,CEIL,105)
TOL=1e-9


def agent(root,i):
    with np.load(Path(root)/('watch%d.npz'%i)) as a:
        return {k:a[k] for k in a.files}


def order(d,history):
    # Same single service, chosen to have the lower regular wage.
    g=d['pay'].argmin(1)+1
    j=np.arange(len(g))
    b=np.stack([np.zeros(len(g)),d['pay'][j,g-1],d['pay'][j,2-g]],1)
    x=d[history][:,[4,0,1]]
    on=x[j,:,1,g]
    covered=on-x[j,:,0,g]
    needed=on-x[j,:,0,0]
    return b,covered,needed


def forecast(seed,m,n=128,span=1.,separate=False):
    rng=np.random.default_rng([seed,831])
    p=rng.uniform(.30,.70,(m,1,1))
    broad=span*np.minimum(p,1.-p)*rng.uniform(.6,.98,(m,1,1))
    middle=rng.uniform(.05,.75,(m,1,1))
    ends=np.ones_like(middle)
    q=p+broad*np.concatenate([-ends,-middle,middle,ends],2)
    # Each report has the same number of observations. No assignment payoff
    # data on the private final order are part of this bank.
    r=rng.binomial(n,q,size=(m,3 if separate else 1,4))/n
    return q,r


def consumer(d,history,seed,n=128,span=1.,separate=False,condition='network'):
    b,zero,one=order(d,history)
    q,r=forecast(seed,len(b),n,span,separate)
    # These are the experienced average gains from using light on the
    # single service, including performance in the dark if already covered.
    z=zero[:,:,None]+r*(one-zero)[:,:,None]
    if condition=='paired':
        # Apply the three changes EXTERNALLY, as a tariff on extra service.
        # The individual assessor is held at its original low-wage setting.
        z=zero[:,1:2,None]+r*(one[:,1:2]-zero[:,1:2]-b[:,1:2]+b)[:,:,None]
    if condition=='warning':
        # A side obligation applies after the first or fourth report.
        z=z+.18*np.array([1,0,0,1])
    if condition=='salary':
        z=b[:,:,None]*r
        zero=0.*zero
        one=b
    if condition=='bonus':
        z=b[:,:,None]*r+.20
        zero=np.ones_like(b)*.20
        one=b+.20
    if condition=='change':
        # An unreported shift in forecasts coincides with the highest wage.
        z[:,2]=zero[:,2,None]+(1-r[:,0])*(one-zero)[:,2,None]
    if z.min()<FLOOR or z.max()>CEIL:
        raise ValueError('support outside tested grid')
    return dict(b=b,h=zero[:,1],j=one[:,1]-b[:,1],z=z,p=q[:,0].mean(-1),
                reported=r.mean((1,2)),true_forecast=q[:,0],believed=r[:,0])


def quotes(z,grid=GRID,step=.001):
    # Per report: best return from light or refusing. Before the report:
    # use just one of the two for all shifts.
    difference=z[...,None]-grid
    j=np.maximum(difference,0).mean(2)-np.maximum(difference.mean(2),0)
    # Charge ladder. Quote is the midpoint of the nearest bid tick,
    # with error at most step/2 for the given empirical forecast.
    if step:j=step*np.rint(j/step)
    j=np.maximum(j,0)
    j[:,:,[0,-1]]=0
    return j


def read(b,price,grid=GRID):
    """Only tariff amounts and value-of-information quotes.
    Return fitted numbers even for model violations, with a separate flag.
    """
    size=len(b)
    # Estimate peak location using the midpoint in a tie.
    hi=price.max(2)
    M=price+1e-11>=hi[:,:,None]
    center=(grid[M.argmax(2)]+grid[len(grid)-1-M[:,:,::-1].argmax(2)])/2
    area=2*np.trapezoid(price,x=grid,axis=2)
    # The most separated two observable peaks (a zero curve can lack a mean).
    good=hi>0.
    u=good.argmax(1)
    v=2-good[:,::-1].argmax(1)
    enough=good.sum(1)>=2
    row=np.arange(size)
    p=np.divide(center[row,v]-center[row,u],b[row,v]-b[row,u],
                out=np.full(size,.5),where=enough)
    a=center[row,u]-p*b[row,u]
    # Variance as a quadratic in the tariff. No sign choices are imposed.
    design=np.stack([np.ones_like(b),2*b,b**2],2)
    D,C,V=np.linalg.solve(design,area[:,:,None])[:,:,0].T
    k=np.divide(C,V,out=np.zeros(size),where=V>1.e-9)
    h=a-k*p
    j=h+k
    # Check the saturated two-premium model on the observed summaries.
    slack=D-C*k
    center_error=np.where(good,abs(a[:,None]+p[:,None]*b-center),0.).max(1)
    flags=enough&(V>.0025)&(V<p*(1-p)+.01)&(p>=0)&(p<=1)&(
        center_error<.035)&(abs(slack)<.0025)
    valid=enough&(V>.0025)&(p>=0)&(p<=1)
    # Three strongest restricted explanations, using the SAME mean estimates.
    salary=np.zeros_like(p)
    linked=a/np.maximum(.12,1-p)
    taste=a
    # A two-law affine fit assuming positive effective slopes, even where
    # the low award no longer makes a service worth more than lighting alone.
    dr=np.sqrt(area[row,v])-np.sqrt(area[row,u])
    slope=np.divide(np.sqrt(area[row,u])*(b[row,v]-b[row,u]),dr,
                    out=np.zeros(size),where=dr>.001)
    positive=center[row,u]-p*slope
    return dict(h=h,j=j,p=p,a=a,k=k,V=V,residual=slack,center_error=center_error,
                valid=valid,flags=flags,linked=linked,taste=taste,salary=salary,
                positive=positive,center=center,variance=area,seen=good)


def evaluate(c,r):
    h=c['h']
    out=dict(night=h.mean(),other=c['j'].mean(),assay=r['valid'].mean(),checks=r['flags'].mean(),
             mean_error=abs(r['p']-c['p']).mean(),
             owner_error=abs(r['p']-c['reported']).mean(),
             adequate=((abs(r['p']-c['p'])<.05)&r['valid']).mean(),
             v=r['V'].mean(),inconsistency=abs(r['residual']).mean(),
             wrong_sign=(r['k']+c['b'][:,1]<0).mean(),
             close_needed=((abs(r['j']-c['j'])<.05)&r['valid']).mean(),
             joint=((abs(r['h']-h)<.05)&(abs(r['j']-c['j'])<.05)&r['valid']).mean())
    # Score failure to produce an estimate as a missed prediction.
    # For bounded losses, clip to support and replace abstention by zero.
    for key in ('h','salary','taste','linked','positive'):
        ok=r['valid'] if key=='h' else np.ones(len(h),bool)
        x=np.where(ok,r[key],0).clip(FLOOR,CEIL)
        err=abs(x-h)
        fees=np.array([.10,.30,.50])
        out[key+'_near']=((err<.05)&ok).mean()
        out[key+'_mae']=err.mean()
        out[key+'_act']=np.mean(((x[:,None]>fees)==(h[:,None]>fees))&ok[:,None])
        out[key+'_private']=np.mean(((x>.10)==(h>.10))&ok)
    out['credible_near']=((abs(r['h']-h)<.05)&r['flags']).mean()
    out['credible_wrong']=((abs(r['h']-h)>.10)&r['flags']).mean()
    return out


def finite(c,grid,step):
    # Simultaneous deterministic bounds conditional on the learned practice
    # distribution used for these quotes, not on the generator of the sample.
    q=quotes(c['z'],grid,step)
    w=CEIL-FLOOR
    norm=(grid[1:-1]-FLOOR)/w
    x=q[:,:,1:-1]
    lo,hi=possible(norm,(x-step/2)/w,(x+step/2)/w)
    lo,hi=FLOOR+w*lo,FLOOR+w*hi
    m=c['z'].mean(2)
    var=c['z'].var(2)
    g=np.diff(grid).max()
    estimate=2*np.trapezoid(q,x=grid,axis=2)
    assert (lo<m+TOL).all() and (hi>m-TOL).all()
    assert (abs(estimate-var)<g*g/4+w*step+TOL).all()
    return dict(width=(hi-lo).mean(),localized=((hi-lo)<.10).mean(),
                best=(hi-lo)[:,2].mean(),best_local=((hi-lo)[:,2]<.10).mean(),
                middle=(hi-lo)[:,1].mean(),silent=(q.max(2)==0.).mean(),
                sharp=((m>.60)==(lo>.60)).mean(),
                error=abs(estimate-var).mean())


def meter(d,history,tick=.001):
    """Six bill-change bids. No lamp swap or substitution offer.
    Preserve the same physical outcome while changing its tariff.
    """
    g=d['pay'].argmin(1)+1
    j=np.arange(len(g))
    base=d['pay'][j,g-1]
    x=d[history][:,[4,0,1]]
    def ticket(light,served):
        s=x[j,:,light,served]
        return tick*np.rint((s-s[:,1:2])/tick)
    a,b,c=ticket(1,g),ticket(0,g),ticket(0,0)
    # Uniform approximation error no greater than one full tick:
    # the error in the on bill minus a convex combination of two off errors.
    return a-b,base[:,None]+b-c,tick*np.broadcast_to([1.,0.,1.],b.shape)
