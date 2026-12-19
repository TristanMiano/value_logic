"""How much of the role will a few scalar judgments explain?"""
from birth import *
from support import Path,table,grade
import sys

USES=np.array([0.,0.,1.,1.])
CAN=np.array([0.,1.,0.,1.])


def appraise(price,env):
    f,g,h,k,z=env.T
    s=SHARE*((1.-h)*price[...,1]+h*price[...,3])
    r=h*((1-SHARE)*price[...,2]+SHARE*price[...,3])
    rate=returns(f,g,k,z,s)
    marginal=2*g*k*np.sqrt(f*rate)*r
    return s,rate,marginal


def weights(env):
    h=env[:,2]
    return np.column_stack([(1.-h)*(1.-SHARE),(1.-h)*SHARE,h*(1-SHARE),h*SHARE])


def income(price,env):
    s,r,m=appraise(price,env)
    return (weights(env)*(r[...,None]*USES*price-.5*price**2)).sum(-1)


def repeated(env,rho,start=0.,single=False):
    # Predict a fresh economy by iterating the marginal conditions without bids.
    p=np.zeros((len(env),4))+start
    for i in range(512):
        s,r,m=appraise(p,env)
        new=np.minimum(1.,r[:,None]*USES+rho*m[:,None]*CAN)
        if single or np.max(np.abs(new-p))<1.e-10:break
        p=new
    return new


def panels(seed,n):
    test=design(seed+4700000,n)
    high=design(seed+4900000,n)
    high[:,0]=.232+.048*(high[:,0]-.12)/.16
    high[:,1]=.80+.20*(high[:,1]-.30)/.70
    high[:,2]=.67+.27*(high[:,2]-.03)/.94
    high[:,3]=1.
    return test,high


def raw_matrix(env):
    f,g,h,k,z=env.T
    x=np.stack([f*12.5-2.5,(g-.65)/.35,h*2-1,k*2-1,z*2-1],axis=-1)
    sq=(x[:,:,None]*x[:,None,:])[:,np.triu_indices(5)[0],np.triu_indices(5)[1]]
    return np.column_stack([np.ones(len(f)),x,sq])


def measure(seed,w,rho,snap,dna,panel,fixed):
    # Population summaries. Predict the population's mean decisions from
    # information available before any trial, keep individual accuracy separate.
    trial,high,cal=panel
    a=evaluate(dna,w,trial)
    b=evaluate(dna,w,high)
    c=evaluate(dna,w,cal).mean(0)
    # Complete retirement of own eligibility is type 1. Retirement for
    # everyone gives zero evidence of role demand in the environment itself.
    nobody=high.copy()
    nobody[:,2]=0.
    null=evaluate(dna,w,nobody)
    # At current offers keep all returns exactly, freeze their dependence on
    # live supply. Matched to each member separately.
    frozen=np.empty_like(b)
    for i in range(len(dna)):
        alt=high.copy()
        alt[:,3]=0.
        alt[:,4]=b[i,:,6]
        frozen[i]=evaluate(dna[i:i+1],w,alt)[0]
        assert np.max(abs(frozen[i,:,4]-b[i,:,4]))<1.e-9
    # A replacement in one role has no effect on the others' bids.
    newer=b[:,:,:4].copy()
    newer[:,:,1]=0.
    lone=.5*((1-high[:,2])*SHARE*b[:,:,1]**2)
    collectively=income(newer,high)-b[:,:,7]
    want=b[:,:,4,None]*USES+rho*b[:,:,5,None]*CAN
    # Keep this diagnostic separate from prediction.
    main=a[:,:,:4].mean(0)
    peak=b[:,:,:4].mean(0)
    base_test,base_peak,oracle_test,oracle_peak,rival_test,rival_peak=fixed
    X=raw_matrix(cal)
    beta=np.linalg.solve(X.T@X+.02*np.eye(X.shape[1]),X.T@c[:,:4])
    premium=(c[:,:4]-repeated(cal,0.)).mean(0)
    out=dict(index=seed,width=w,spread=rho,age=snap,
             main=a[:,:,7].mean(),high=b[:,:,7].mean(),outside=income(base_peak,high).mean(),
             account=income(oracle_peak,high).mean(),private=income(base_test,trial).mean(),
             price=b[:,:,4].mean(),weight=b[:,:,5].mean(),
             excess=np.maximum(b[:,:,3]-b[:,:,4],0.).mean(),
             when=b[:,:,1].mean(),bare=b[:,:,0].mean(),flat=frozen[:,:,1].mean(),
             abandoned=null[:,:,1].mean(),claim=(b[:,:,1]>.05).mean(),
             escape=(frozen[:,:,1]>.05).mean(),nouse=(null[:,:,1]>.05).mean(),
             useless=(b[:,:,0]>.05).mean(),
             shared=collectively.mean(),lone=lone.mean(),
             waste=(.5*b[:,:,0]**2*(1-high[:,2])*(1-SHARE)).mean(),
             wage=np.abs(b[:,:,:4]-np.clip(want,0.,1.)).mean(),
             differs=np.abs(b[:10,:,:4]-b[10:,:,:4]).mean(),
             weak=(b[:,:,1]<.005).mean(),extra=(b[:,:,1]>.20).mean(),
             unprotected=(newer[:,:,3]>.05).mean(),raw0=b[:,:,2].mean(),
             raw1=b[:,:,3].mean(),alternative=income(rival_peak,high).mean())
    for prefix,env,y,pre,rule,rival in [('ordinary',trial,main,base_test,oracle_test,rival_test),
                                           ('peak',high,peak,base_peak,oracle_peak,rival_peak)]:
        general=np.clip(raw_matrix(env)@beta,0.,1.)
        fixed_price=np.clip(pre+premium,0.,1.)
        for title,m in [('material',pre),('feedback',rule),('opposite',rival),
                     ('same',fixed_price),('quadratic',general)]:
            out[prefix+'_'+title]=np.abs(m-y).mean()
    return out


def family(seed,w,rho,n,rounds,blocks):
    snap=np.array(rounds)
    hist=evolve(seed,w,20,blocks,snap,rho)
    trial,high=panels(seed,n)
    cal=design(seed+4860000,512)
    models=[repeated(env,j) for j in [0.,rho,1.-rho] for env in [trial,high]]
    return [measure(seed,w,rho,t,h,(trial,high,cal),models)
            for t,h in zip(snap,hist)]


def trial(seed):
    menu=[(0,0.),(0,1.),(4,0.),(4,.5),(4,1.),(16,0.),(16,1.)]
    data=[]
    for w,rho in menu:
        data+=family(seed,w,rho,160,[0,256,1024,3072],20)
    return data


def run(out,first,n,workers,fn=trial):
    import pandas as pd
    from concurrent.futures import ProcessPoolExecutor
    units=np.arange(first,first+n)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        z=pd.DataFrame([v for lines in pool.map(fn,units.tolist()) for v in lines])
    a=Path(out)
    a.mkdir(exist_ok=True,parents=True)
    z.to_csv(a/'hist.csv',index=False)
    avg=z.drop(columns='index').groupby(['width','spread','age'],sort=False).mean().reset_index()
    table(out,'duty_paths',avg.to_dict('records'))
    return z,units


if __name__=='__main__':run(sys.argv[1],*map(int,sys.argv[2:]))
