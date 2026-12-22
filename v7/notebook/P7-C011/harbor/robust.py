"""Counter-interventions. Numerical regularization, elicitation error and alternate prior forecasts."""
from decode import *


def recover3(x,penalty=4.e-5,steps=70):
    """Joint projected least squares on 3 schedules (no labels).
    Variables are a_i, z_i at equal exposure, and 3 positive shadow prices.
    Filter all updates by squared distance plus broad weak shrinkage.
    """
    out=x[:,:3]
    zero,one,five=[out[:,k] for k in range(3)]
    m,k=one.shape
    # Initializations calibrated on pilot salaries. Avoid coding any true interests.
    M=np.stack((np.minimum(zero.min(1),.13),np.full(m,.23),np.full(m,.53)),axis=1)
    z=np.clip(.5+4.*(one-zero),.01,.99)
    a=np.clip(zero-M[:,0,None],0.,1.)
    ridge=np.full(m,.01)
    def calc(z,a,M):
        slopes=np.stack((np.ones_like(z),z,z/(5.-4.*z)),axis=1)
        dz=np.stack((np.zeros_like(z),M[:,1,None]+0.*z,M[:,2,None]*5./(5.-4.*z)**2),axis=1)
        pred=a[:,None]+M[:,:,None]*slopes
        err=pred-out
        reg=((z-.5)**2).sum(axis=1)+.1*((a-.18)**2).sum(axis=1)
        return np.sum(err*err,axis=(1,2))+penalty*reg,err,slopes,dz
    val,err,slopes,dz=calc(z,a,M)
    I=np.arange(k)
    pos=np.tile(I,3)
    u=np.arange(3*k)
    eye=np.eye(2*k+3)
    for t in range(steps):
        jac=np.zeros((m,3*k,2*k+3))
        jac[:,u,pos]=1.
        jac[:,u,k+pos]=dz.reshape(m,-1)
        jac[:,u,2*k+u//k]=slopes.reshape(m,-1)
        JT=jac.transpose((0,2,1))
        norm=JT@jac
        rhs=(JT@err.reshape(m,-1,1))[:,:,0]
        norm[:,I,I]+=.1*penalty
        norm[:,I+k,I+k]+=penalty
        rhs[:,:k]+=.1*penalty*(a-.18)
        rhs[:,k:2*k]+=penalty*(z-.5)
        delta=np.linalg.solve(norm+ridge[:,None,None]*eye,rhs[:,:,None])[:,:,0]
        b=np.clip(a-delta[:,:k],0.,1.)
        w=np.clip(z-delta[:,k:2*k],.001,.999)
        N=np.clip(M-delta[:,2*k:],.0001,3.)
        v,*_=calc(w,b,N)
        take=v<val
        for old,new in ((z,w),(a,b),(M,N)):
            old[take]=new[take]
        ridge=np.clip(np.where(take,ridge/2.,ridge*4.),1.e-10,1.e4)
        val,err,slopes,dz=calc(z,a,M)
    return z,a


def interview(rng,P,Q,rho,a,x,n,k):
    # An archive and a successor vote on the same evidence. Sample the
    # categories below-archive, between, above for each class in a block.
    low=F(np.minimum(x,a),rho)
    diff=np.abs(F(x,rho)-F(a,rho))
    # Between counts are sufficient for both the summed price and the change
    # in assistance. No classwise counts are returned to the analyst.
    hit1=rng.multinomial(k,np.r_[P*diff,1.-np.sum(P*diff)])[:-1]
    hit2=rng.multinomial(n*k,np.r_[Q*diff,1.-np.sum(Q*diff)])[:-1]
    denom=hit1@np.sign(x-a)
    num=(hit1+hit2)@np.abs(x-a)
    return num/denom if denom>0 else 0.


def measure(keys,P,Q,rho,a,x,n,k):
    return np.array([interview(np.random.default_rng([key,2710000,n,k]),p,q,r,b,g,n,k)
                     for key,p,q,r,b,g in zip(keys,P,Q,rho,a,x)])


def extended(keys,kw,assess=None):
    spec=kw.copy()
    grid=spec.pop('rounds',0)
    P,Q,rho,a,s,kind,p,q,truth,x,gap,loss=benchmarks(keys,**spec)
    q0,q1,q2=np.moveaxis(x[:,:3],1,0)
    d=x[:,:3] if not grid else (np.round(x[:,:3]*grid)/grid)
    inc=d[:,1]-d[:,0]
    oracle=P/(P+Q)
    def error(y):
        return sh(.5*(P+Q)*(y-oracle)**2)
    joint,base=recover3(d)
    rec=dict(joint=error(joint),joint_a=sh(P*np.abs(base-a)),joint_hit=match(joint,P,Q),
             joint_task=conditional(joint,.5,P,Q))
    for k in [64,256,1024]:
        m0=measure(keys,P,Q,rho,a,q0,0,k)
        m=measure(keys,P,Q,rho,a,q1,1,k)
        pred=np.clip((inc+m0[:,None])/np.maximum(1.e-10,m[:,None]),0.,1.)
        miss=(m0<=0.)|(m<=0.)
        pred[miss]=.5
        rec['interview'+str(k)]=error(pred)
        rec['failure'+str(k)]=miss*1.
        rec['acc'+str(k)]=conditional(pred,.5,P,Q)
    if assess is not None:
        for name,hat in assess(d).items():
            rec['ml_'+name]=error(hat)
            rec['class_'+name]=conditional(hat,.5,P,Q)
    return pd.DataFrame(rec)


def fit_panel(keys):
    # A meta-learner with privileged targets. Learn typical probability from
    # price level or change, comparing labels from independent cultures.
    from sklearn.ensemble import ExtraTreesRegressor
    from sklearn.isotonic import IsotonicRegression
    key=np.array(keys)
    P,Q,_,_,_,_,_,_,_,x,*_=benchmarks(key)
    mu=P+Q
    actual=P/mu
    z=x[:,1]-x[:,0]
    iso=IsotonicRegression(out_of_bounds='clip').fit(z.ravel(),actual.ravel(),sample_weight=mu.ravel())
    def features(x):
        a,b,c=np.moveaxis(x[:,:3],1,0)
        inc=b-a
        aux=[a,b,c,inc,c-b]
        vec=[]
        for v in aux:
            vec.extend((v,v*0+v.mean(axis=1,keepdims=True),v*0+v.std(axis=1,keepdims=True)))
        return np.stack([u.ravel() for u in vec],axis=1)
    f=ExtraTreesRegressor(n_estimators=48,n_jobs=1,min_samples_leaf=5,random_state=123)
    f.fit(features(x),actual.ravel(),sample_weight=mu.ravel())
    def predict(x):
        sh=x[:,0].shape
        return dict(iso=iso.predict((x[:,1]-x[:,0]).ravel()).reshape(sh),
                    trees=f.predict(features(x)).reshape(sh))
    return predict


def whole(keys,fitkeys,options):
    numba.set_num_threads(min(9,numba.config.NUMBA_NUM_THREADS))
    learner=fit_panel(fitkeys)
    return pd.concat([pd.concat([summary(keys,k,v).reset_index(drop=True),
                               extended(keys,v,learner)],axis=1) for k,v in options.items()],ignore_index=True)


if __name__=='__main__':
    options={t:OPTIONS[t] for t in ('long','short','ledger','split','coarse','capacity','blur','hostile')}
    a=whole(np.arange(96),np.arange(200,520),options)
    a.to_csv(Path(sys.argv[1])/'pilots.csv',index=False,lineterminator='\n')
    print(a.groupby('case')[['brier_fit','joint','brier_price','interview64','interview256',
                             'interview1024','ml_iso','ml_trees']].mean().round(6).to_string())
