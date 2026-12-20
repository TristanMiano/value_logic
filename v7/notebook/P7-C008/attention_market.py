"""Study 10. New neural judges, brokers and observers on hidden origins."""
import sys
from pathlib import Path
import numpy as np
import torch
from evidence import child, stamp, check_finite
from owners import judges, EXPOSURES
from berth import F as H, response
from measure import cka

A = 3.
HOP = .45
BOUNDS = 5.
FEES = np.arange(-40,41)/64
WIDTHS = (8,32)
COPIES = 3


def sample(root, rep, n, tests):
    # Balanced diagnostics. H has three centered orthogonal contrasts.
    g=np.random.default_rng(child(root, 860))
    Q=g.uniform(-.08,.08,(3,3))
    np.fill_diagonal(Q,g.uniform(.56,.78,3))
    price=g.uniform(.185,.255,3)
    other=g.uniform(-1.5,1.5,(tests,3))
    # Actual procedures. Buy unconditionally or follow one of two possible
    # replies to each result. Refusal is always available at zero.
    L=Q@H.T
    D=(1 + np.concatenate([L,-L]))/2
    truth=np.concatenate([np.ones((1,4)),D])/4
    cost=np.r_[0.,price,price]
    assert np.all((truth>=0)&(truth<=.25))
    g=np.random.default_rng(child(root,rep, n, 863))
    if n:
        # n transactions under each procedure. One draw jointly records
        # whether a purchase was made and its origin if so. The broker sees
        # historical receipts, not the formula for future trial outcomes.
        W=np.array([g.multinomial(n,np.r_[t,1.-t.sum()])[:4] for t in truth])/n
        noise=g.normal(0,.12/np.sqrt(n),len(cost))
    else:
        W, noise=truth.copy(),np.zeros_like(cost)
    return Q,price,truth,cost,W,noise,other


def fit(roots, rep, width):
    log, hidden, _ = judges(roots,width,rep)
    return response(log[256]).swapaxes(-1,-2),hidden


def query(mass, costs, noise, stakes, b, mask=None, steps=13):
    """Learned procedure values. Return purchase fractions by fee search only.

    b may depend on the market. Fees extreme enough that even an agent
    wrong about means has both guaranteed blind decisions here.
    """
    intercept = np.einsum('wms,was->wma', stakes, mass) - costs[:,None] + noise[:,None]
    slope = mass.sum(2)
    base = mass @ H
    if b.ndim==2:
        extra = np.einsum('waq,tq->wta',base,b)
    else:
        extra = np.einsum('waq,wtq->wta',base,b)
    g=intercept[:,:,None]+extra[:,None]
    if mask is not None:
        g[...,~mask]=-100
    # Observe which of unconditional buy, test, or refusal won. With the
    # actual law these purchase probabilities are 1, 1/2 and 0 respectively.
    # Use exact crossing prices internally, then report only the bins
    # resolved by a binary search on each of the two unconditional rates.
    buy = g[...,0]
    active = g[...,1:]
    m = slope[:,None,None,1:]
    assert np.all((m>0)&(m<1))
    low = np.minimum(buy,np.min((buy[...,None]-active)/(1.-m),-1))
    high = np.maximum(buy,np.max(active/m,-1))
    if steps:
        assert low.min()>-2*BOUNDS and high.max()<2*BOUNDS
        unit=2*BOUNDS/2**steps
        def approx(x):
            return -BOUNDS + (np.floor((x+BOUNDS)/unit)+.5)*unit
        low,high=approx(low),approx(high)
    return (high+low)*.5,(high-low)*.5


def rebates():
    xs=[np.zeros(3)]
    for s in (1.,-1.):
        for a in np.eye(3):
            xs += [s*A*a, *(s*A*a+HOP*np.eye(3)), *(s*A*a-HOP*np.eye(3))]
    return np.stack(xs)


def decode(mids,widths):
    """Observer sees only the two population demand breakpoints at each bonus."""
    mu=mids[...,0]
    Y=widths[...,1:].reshape(*mu.shape,2,3,7)
    C=Y[...,0]
    plus,minus=C[...,0,:],C[...,1,:]
    alpha=(plus-minus)/2
    rise = (Y[...,1:4]-Y[...,4:7])/(2*HOP)
    L=(rise[...,0,:,:]-rise[...,1,:,:])/2
    diag=np.diagonal(L,axis1=-2,axis2=-1)
    costs=(A*diag-(plus+minus)/2)/2
    # Remove small numerical directions from closed tests.
    U,S,V=np.linalg.svd(L,full_matrices=False)
    keep=S>.19
    inverse=(V.swapaxes(-2,-1)*np.where(keep,1./np.maximum(S,1.e-15),0)[...,None,:])@U.swapaxes(-2,-1)
    coef=(inverse@alpha[...,None])[...,0]
    d=mu[...,None]+coef@H.T
    return d,mu,L,costs,alpha,keep.sum(-1)


def forecast(d,L,costs,bonuses):
    score=(d@H)*.25
    mu=d.mean(-1)
    W=np.einsum('wmij,wmtj->wmti',L,bonuses[:,None]+score[:,:,None])
    width=np.maximum(0.,np.max(abs(W)-2*costs[:,:,None],-1))
    return mu,width


def circuits(roots, worlds, rep, n, mask=None):
    # All copies and arms are crossed within the same world, never independent evidence.
    Q,price,truth,cost,W,noise,other=(
        np.stack(r) for r in zip(*(sample(k,rep,n,24) for k in roots)))
    a,b=query(W,cost,noise,worlds,rebates(),mask)
    d,mu,L,fees,alpha,rank=decode(a,b)
    new_means,new_spread=query(W,cost,noise,worlds,other,mask,0)
    _,pred=forecast(d,L,fees,other)
    base=alpha@H.T+mu[...,None]
    neutral=np.broadcast_to(mu[...,None],d.shape)
    def error(x):
        return np.abs(x-worlds).mean(2)
    def disagree(x):
        return np.mean((x[...,None]>FEES)!=(worlds[...,None]>FEES),axis=(2,3))
    def mae(x):
        return np.mean(abs(x),axis=-1)
    origin=worlds.mean(-1)
    low=abs(origin[...,None]-new_means)
    # A symmetric naive buyer assumes the two wide offers disclose their
    # entire contrast and ignores the measurement and selection of costly evidence.
    ordinary=b[...,0]
    mismatch=np.max(abs(alpha),axis=2)
    block=np.maximum(0,mismatch-ordinary)/2
    scores=dict(mae=error(d),mean_only=error(neutral),uncorrected=error(base),
        free_choices=disagree(d),blind_choices=disagree(neutral),
        unscaled_choices=disagree(base),
        no_test=ordinary<=0., opposition=mismatch,
        mean_error=abs(origin-mu), shifted_mean=mae(low),
        rank=rank, signal=np.mean(abs(L-Q[:,None]),axis=(2,3)),
        fees=mae(fees-price[:,None]), passive_lower=block,
        new_error=mae(pred-new_spread), new_zero=mae(new_spread),
        unobserved=mae(worlds-origin[...,None]), silent=ordinary,
        amplitude=mae(worlds), quiet_large=(ordinary<=0.)&(mismatch>.13))
    f,edge=test_lines(a,b,worlds,W,cost,other,truth,new_spread)
    scores.update(f)
    check_finite(*scores.values(),d,edge)
    return scores, (a,b,d,other,new_means,new_spread,edge)


def lines(mids,widths):
    # In four coordinates (intercept then three slopes) fit a line through
    # the two threshold vectors at every signed diagnostic incentive.
    at=rebates()[1::7]
    W=np.column_stack([np.ones(4),H])
    def coef(y):
        z=y[...,1:].reshape(*y.shape[:-1],6,7)
        grad=(z[...,1:4]-z[...,4:7])/(2*HOP)
        y0=z[...,0]-(grad*at).sum(-1)
        approx=z[...,0:1]+np.sum((rebates()[1:].reshape(6,7,3)-at[:,None])*grad[...,None,:],-1)
        return np.concatenate([y0[...,None],grad],-1),abs(z-approx).max((-1,-2))
    lo,e0=coef(mids-widths); hi,e1=coef(mids+widths)
    diff=hi-lo
    square=np.sum(diff*diff,axis=-1)
    norm=diff/np.sqrt(np.maximum(square,1.e-15))[...,None]
    P=np.eye(4)-norm[...,None]*norm[...,None,:]
    origin=np.einsum("...jab,...jb->...a",P,lo)
    M=(np.linalg.pinv(P.sum(-3))@origin[...,None])[...,0]
    m=np.sum((M[...,None,:]-lo)*diff,-1)/np.maximum(square,1.e-15)
    dev=np.linalg.norm(M[...,None,:]-lo-m[...,None]*diff,axis=-1).max(-1)
    def process(beta,frequency):
        return np.concatenate([frequency[...,None],beta[...,1:]],-1)@W.T/4
    m=np.clip(m,0.,1.)
    blind=process(M,np.ones_like(M[...,0]))
    theta=m[...,None]*hi
    R=process(theta,m)
    C=np.concatenate([blind[...,None,:],R[...,:3,:]-R[...,3:,:]],-2)
    y=np.concatenate([M[...,0:1],theta[...,:3,0]-theta[...,3:,0]],-1)
    d=(np.linalg.pinv(C,rcond=.12)@y[...,None])[...,0]
    expense=(R*d[...,None,:]).sum(-1)-theta[...,0]
    return d,M,R,expense,dev,np.maximum(e0,e1)


def test_lines(a,b,worlds,W,cost,other,pub,target):
    d,M,R,expense,dev,affine=lines(a,b)
    out=dict(edge_error=np.mean(abs(worlds-d),2),
        edge_decisions=np.mean((worlds[...,None]>FEES)!=(d[...,None]>FEES),axis=(2,3)),
        predicted_mass=np.mean(abs(R-W[:,None,1:]),(2,3)),
        actual_mass=np.mean(abs(R-pub[:,None,1:]),(2,3)),
        mass_mistake=np.mean(abs(W-pub),(1,2))[:,None]*np.ones_like(dev),
        estimated_cost=np.mean(abs(expense-cost[:,None,1:]),-1),
        affine_departure=affine,intersection=dev, large_residual=dev>.025)
    # Use the inferred model to forecast new opportunities, pairing costs.
    Q=np.column_stack([np.ones(4),H])
    blind=np.concatenate([np.ones_like(M[...,0:1]),M[...,1:]],-1)@Q.T/4
    P=np.concatenate([blind[...,None,:],R],-2)
    means=np.concatenate([M[...,0:1],(R*d[...,None,:]).sum(-1)-
                           np.tile((expense[...,:3]+expense[...,3:])/2,2)],-1)
    new=means[:,:,None,:]+np.einsum('wmia,wta->wmti',P@H,other)
    m=R.sum(-1).clip(.05,.95)[:,:,None]
    lo=np.minimum(new[...,0], np.min((new[...,0:1]-new[...,1:])/(1-m),axis=-1))
    hi=np.maximum(new[...,0], np.max(new[...,1:]/m,axis=-1))
    out['edge_spread']=abs((hi-lo)/2-target).mean(2)
    # The same fit need not infer any stake if forecasting new offers using
    # the *existing* procedures. Just intersect the lines learned above.
    up=(a+b)[...,1:].reshape(*a.shape[:2],6,7)
    grad=(up[...,1:4]-up[...,4:7])/(2*HOP)
    raw0=up[...,0]-(grad*rebates()[1::7]).sum(-1)
    raw=(raw0[:,:,None,:]+np.einsum('wmia,wta->wmti',grad,other))
    maxval=M[:,:,0:1]+np.einsum('wma,wta->wmt',M[:,:,1:],other)
    lo=np.minimum(maxval,np.min((maxval[...,None]-m*raw)/(1-m),axis=-1))
    hi=np.maximum(maxval,np.max(raw,axis=-1))
    out['no_ends_spread']=abs((hi-lo)/2-target).mean(2)
    return out,d


def measured(roots,out):
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    from evidence import grade, table
    from itertools import combinations
    panels,stability={},[]
    for width in WIDTHS:
        all_d,raws,hidden=[],[],[]
        for rep in range(COPIES):
            stakes,h=fit(roots,rep,width)
            hidden.append(h)
            all_d.append(stakes)
            x=stakes.reshape(len(roots),-1,4)
            for n in (0,256,1024,16384):
                scores,detail=circuits(roots,x,rep,n)
                panels.setdefault((width,n),[]).append(scores)
                if n==256:
                    raws.append(detail[-1].reshape(stakes.shape))
                stamp(out, f"att_{width}_{rep}_{n}", d=stakes, mids=detail[0],
                      widths=detail[1],half=detail[2],other=detail[3],edge=detail[-1])
            print('finished', width,rep, flush=True)
        def order(d):
            return d[...,None]>FEES
        def miss(a,b):
            return (order(a)!=order(b)).mean((2,3,4))
        stats=[]
        for r,s in combinations(range(COPIES),2):
            stats.append(np.stack([cka(hidden[r][0],hidden[s][0]),cka(hidden[r][1],hidden[s][1]),
                miss(all_d[r],all_d[s]),miss(raws[r],raws[s]),miss(raws[r],all_d[s]),
                miss(all_d[r],raws[r]),miss(all_d[s],raws[s])],0))
        u=np.mean(stats,(0,2))
        for idx,e in enumerate(EXPOSURES):
            v=u[:,idx]
            stability.append(dict(width=width,training=e,blocks=len(roots),layer1=v[0],layer2=v[1],
                owners_differ=v[2],readers_differ=v[3],cross=v[4],self=(v[5]+v[6])/2))
    table(out,'attention_stable',stability)
    rows=[]
    saved={}
    for (width,n),group in panels.items():
        for idx,e in enumerate(EXPOSURES):
            row=dict(width=width,ntrial=n,training=e,blocks=len(roots))
            for key in group[0]:
                x=np.stack([p[key] for p in group]).reshape(COPIES,len(roots),6,2)[:,:,idx]
                v=x.mean((0,2))
                saved[width,n,e,key]=v
                row[key]=v.mean()
            rows.append(row)
        a=np.stack([p['no_test'] & (p['passive_lower']>.067) for p in group])
        saved[width,n,'match','strong']=a.reshape(COPIES,len(roots),6,2)[:,:,4].mean((0,2))
    table(out,'attention',rows)

    def v(key,n=256,e=None):
        arms=(e,) if e is not None else EXPOSURES
        return np.mean([saved[w,n,k,key] for k in arms for w in WIDTHS],0)
    err=v('edge_decisions')
    grade(out,'attention_tests',[
        ('fixed_signal',v('strong',0,'match')>=.9,'>',.8,True),
        ('correct_half',v('mae',0),'<',.01),
        ('sparse_premium',v('edge_error'),'<',.05),
        ('sparse_decisions',err,'<',.04),
        ('mean_gain',v('blind_choices')-err,'>',.035),
        ('half_gain',v('free_choices')-err,'>',.12),
        ('unscaled_gain',v('unscaled_choices')-err,'>',.11),
        ('match_gain',v('blind_choices',256,'match')-v('edge_decisions',256,'match'),'>',.18),
        ('simple_gain',v('edge_decisions',256,'separate')-v('blind_choices',256,'separate'),'>',.001),
        ('forecast_not_truth',v('actual_mass')-v('predicted_mass'),'>',.009),
        ('charge',v('estimated_cost'),'<',.015),
        ('more_experience',v('edge_error')-v('edge_error',16384),'>',.012),
        ('new_prices',v('edge_spread'),'<',.01),
        ('direct_prices',v('no_ends_spread'),'<',.01),
        ('same_pricing',v('no_ends_spread')-v('edge_spread'),'<',.003)
    ],roots)


if __name__=='__main__':
    here=Path(sys.argv[1])
    start,total=map(int,sys.argv[2:4])
    measured(np.arange(start,start+total),here)
