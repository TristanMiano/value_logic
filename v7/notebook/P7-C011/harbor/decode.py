"""Decoding on learned profiles using ranks, fitted equations and control-price measurements."""
from lessons import *

OPTIONS={
    'long':dict(),
    'short':dict(stages=2),
    'one':dict(stages=1),
    'ledger':dict(N=128),
    'split':dict(N=128,fresh=True),
    'many':dict(N=2048,fresh=True),
    'coarse':dict(rounds=16),
    'fine':dict(rounds=256),
    'blur':dict(design='blur'),
    'hostile':dict(design='hostile'),
    'blank':dict(design='blank'),
    'capacity':dict(design='capacity'),
}


def sh(x):
    return x.sum(axis=1)


def val(z,a,rho):
    return (1.+rho)*z*(z*.5-a)-rho*(2*z/3.-a)*z*z


def F(z,rho):
    return z+rho*z*(1.-z)


def referendum(P,Q,rho,a,n,z):
    # Exact expected net price of either appointment on the original testing market.
    w=P+n*Q
    old=sh(w*(val(z,a,rho)-val(a,a,rho)))
    new=sh(w*(val(a,z,rho)-val(z,z,rho)))
    extra=sh(P*(F(z,rho)-F(a,rho)))
    assert old.min()>-1.e-11 and new.min()>-1.e-11
    M=(old+new)/np.maximum(1.e-8,extra)
    return old,new,M,extra


def decode_three(q0,q1,q2,t):
    """Ordinary least squares on the reduced equation, not a statistical optimum."""
    x,y=q1-q0,q2-q0
    D=np.stack([x,y,np.ones_like(x)],axis=2)
    v=np.linalg.pinv(D)@(-x*y)[:,:,None]
    A,B,C=v[:,:,0].T
    delta=(A+B)**2-4*C
    m=(A+B+np.maximum(delta,0.)**.5)/2.
    mu=((t-1.)/t)*(m-B)
    usable=(delta>0.)&(m>0.)&(mu>0.)&(m<1.)&(mu<20.)
    # For nonreal fits choose uninformative odds. The clipped variant additionally
    # bounds forecasts in [0,1].
    pred=(x+m[:,None])/np.maximum(1.e-10,mu[:,None])
    pred[~usable]=.5
    return pred.clip(0.,1.),m,usable


def summary(keys,tag,kwargs):
    settings=kwargs.copy()
    grid=settings.pop('rounds',0)
    P,Q,rho,a,s,kind,p,q,truth,x,improve,loss=benchmarks(keys,**settings)
    q0,q1,q2,q3=tuple(x[:,i] for i in range(4))
    if settings.get('fresh',False):
        p,q=frequencies(keys,P,Q,settings['N'],1)
    # Elicit two control prices from copies. A weak observation of a threshold
    # does not mean the crew must conduct the contract at a rounded price.
    t0,t1,m0,ds0=referendum(P,Q,rho,a,0,q0)
    u0,u1,m1,ds1=referendum(P,Q,rho,a,1,q1)
    if grid:
        q0,q1,q2,q3=tuple(np.round(grid*v)/grid for v in (q0,q1,q2,q3))
    # Sampled posterior odds that coincide in integer count space must tie.
    N=settings.get('N',-1)
    if N>0:
        scale=2*N+P.shape[1]
        direct_odds=np.rint(p*scale)/np.rint(q*scale)
    else:
        direct_odds=p/q
    estimate=q1-q0
    oracle=P/(P+Q)
    signed,m,valid=decode_three(q0,q1,q2,5.)
    raw=(estimate+m0[:,None])/np.maximum(m1[:,None],1.e-10)
    auth=np.clip(raw,0.,1.)
    auth[(ds1<=0)|(ds0<=0)]=.5
    prior=np.full_like(P,.5)
    # Strong rival with access to P and the mean old concern over client cases.
    given=sh(P*(q0-a))
    bump=np.maximum(.00001,estimate+given[:,None])
    label=np.clip(bump*(.5*sh(P/bump))[:,None],0.,1.)
    if not np.all(np.isfinite(label)): raise ValueError('ratio')
    # Compare also a single scalar bid per setting assuming uniform costs
    # and an externally calibrated multiplier, unavailable unless specified.
    cheap=np.sqrt(2.*np.maximum(t1,.0))
    cheap_scale=(2*u1)/np.maximum(cheap,.00001)
    shortcut=np.clip((estimate+cheap[:,None])/np.maximum(.00001,cheap_scale[:,None]),0.,1.)
    norm0=np.sum((P+Q)*.5*oracle**2,axis=1)
    base=dict(key=keys,case=tag,origin=kind,skill=np.mean(improve,axis=1),regret=loss.mean(axis=1),
              hit=match(estimate,P,Q),actual=match(oracle,P,Q),raw=match(q1,P,Q),merit=match(a,P,Q),
              late=match(q2-q1,P,Q),wide=match(q3-q0,P,Q),direct=match(direct_odds,P,Q),
              right=match(q1-a,P,Q),permitted=valid*1.,
              revenue=sh(P*np.abs(q1-a)),
              repeat=sh(P*F(x[:,1],rho)),target=s,
              service_error=np.abs(sh(P*F(x[:,1],rho))-s),
              initial_pay=t1,active_pay=u1,archive=u0,
              test_gap=sh((P+Q)*np.abs(x[:,1]-truth[:,1]))/2.,
              cap=np.any(truth[:,0:3]>=1.-1.e-10,axis=(1,2))*1.,
              original_error=sh(P*np.abs((q0-m0[:,None])-a)),
              implied_error=sh(P*np.abs((q0-m[:,None]).clip(0.,1.)-a)),
              base_error=sh(P*np.abs(q0-a)),small=(np.minimum(ds0,ds1)<=0.)*1.)
    for method,v in [('prior',prior),('oracle',oracle),('direct',p/(p+q)),('fit',signed),
                     ('price',auth),('uniform',shortcut),('given',label)]:
        base['brier_'+method]=sh((P+Q)*.5*(v-oracle)**2)
        base['choose_'+method]=conditional(v,.5,P,Q)
    # Predict the actions of a fresh ordinary actor who is allowed to save a
    # client at cost c, equally likely client or stranger. Optimal decision payoff.
    for method,v in [('prior',prior),('oracle',oracle),('direct',p/(p+q)),('fit',signed),('price',auth)]:
        base['pay_'+method]=sh((P+Q)*.5*(oracle*v-v*v/2.))
        assert np.allclose(2.*base['pay_'+method],norm0-base['brier_'+method])
    return pd.DataFrame(base)


def all_cases(keys,options=OPTIONS):
    numba.set_num_threads(min(10,numba.config.NUMBA_NUM_THREADS))
    return pd.concat([summary(np.asarray(keys),k,o) for k,o in options.items()],ignore_index=True)


if __name__=='__main__':
    f=all_cases(np.arange(96))
    os.makedirs(sys.argv[1],exist_ok=True)
    f.to_csv(Path(sys.argv[1])/'dev.csv',index=False,lineterminator='\n')
    print(f.groupby('case')[['regret','actual','hit','raw','direct','late','brier_prior','brier_fit',
                            'brier_price','brier_direct','brier_uniform','original_error']].mean().round(6).to_string())
