"""Prospective tests of a paid teacher selected before the next customer."""
from ledger_plan import *
ALT=np.stack([(SIGNS.sum(1)>0).astype(float),(SIGNS.max(1)>0).astype(float)])
NULL=np.stack([(SIGNS[:,0]>0).astype(float),(SIGNS[:,0]*SIGNS[:,1]>0).astype(float)])


def fit_linear(seed,steps,n):
    # Fitted likelihood + OLS using just the same observed tuples. Infer the
    # frequencies at z=+1 and -1 by linear regression. Use the known binary
    # mixture form to update. Fit final price coefficients separately.
    g=np.random.default_rng(seed)
    u=np.zeros((3,2,2))
    v=np.zeros((3,2,4))
    a=np.zeros((2,8,8))
    b=np.zeros((2,8))
    for _ in range(steps):
        z,c,t,f,r,_=batch(g,n)
        design=np.stack([np.ones(n),z],1)
        for i in range(3):
            sel=c//4==i
            d=design[sel]
            u[i]+=d.T@d
            v[i]+=d.T@CODE[c[sel],4*i:4*i+4]
        d=z[:,None]*(f-f.mean(1,keepdims=True))
        for j in [0,1]:
            sel=t==j
            a[j]+=d[sel].T@d[sel]
            b[j]+=d[sel].T@(r-f.mean(1))[sel]
    base=np.array([[1,-1],[1,1]])@np.linalg.solve(u,v)
    both=np.maximum(base.transpose(1,0,2),0.)
    both/=both.sum(2,keepdims=True)
    return both.reshape(2,-1),np.einsum('ijk,ik->ij',np.linalg.pinv(a,rcond=1.e-8),b)


def linear_path(fit,z,tasks):
    likelihood,slopes=fit
    out=[]
    for dep in range(3):
        base=tasks.mean(1)
        ans=np.clip(base+z[:,None,None]*(slopes@(tasks-base[:,None]).T),0.,1.)
        prob=None
        if dep<2:
            q=(1+z[:,None])*.5
            prob=q*likelihood[1]+(1-q)*likelihood[0]
            z=np.clip(2*q*likelihood[1]/np.maximum(prob,1.e-10)-1,-1,1).ravel()
        out.append((ans,prob))
    return out


def one_shot(real,est,fee):
    first=plan(est,fee,'center',True)
    first[1][0][:]=3
    return first


def diagnostics(real,est):
    y,p=real[0]
    a,r=est[0]
    truth=real[1][0].reshape(-1,3,2,2,2,2)
    post=est[1][0].reshape(-1,3,2,2,2,2)
    # Indices: prior, teacher, old T, old Y, new T, terminal contract.
    # Compare old T with the opposite *possible* grade at identical old Y.
    out=dict(pre=np.abs(a-y).mean(),forecast=np.abs(r-p).mean())
    for j,k in enumerate("ABC"):
        for name,b in [('live',post),('invert',post[:,:,::-1])]:
            err=np.mean((b-truth)**2,axis=(4,5))
            out[k+'_'+name]=.5*np.mean(np.sum(err[:,j]*p.reshape(-1,3,2,2)[:,j],axis=(1,2)))
    # Independent cases should be exchangeable in the underlying model.
    w=real[1][1]
    mass=(p[:,:,None]*w.reshape(-1,12,12)).reshape(-1,3,4,3,4)
    q=real[2][0].reshape(-1,12,12,2,2)
    rates=est[2][0].reshape(-1,12,12,2,2)
    def avg(err):
        return np.mean(np.sum(np.mean(err,axis=(3,4)).reshape(mass.shape)*mass,axis=(1,2,3,4)))/9
    out['after']=avg(abs(rates-q))
    out['order']=avg(abs(rates-rates.transpose(0,2,1,3,4)))
    return out


def probe(m,seed,n=512,reset=False):
    rng=np.random.default_rng(seed+81336)
    z=rng.uniform(-1,1,n)
    fees=rng.uniform(.001,.018,(n,3))
    fees[:,2]*=.35

    def details(u,tasks=TEST):
        if type(m)==tuple:
            return paths(None,u,tasks)[0],linear_path(m,u,tasks)
        return paths(m,u,tasks,reset)
    real,est=details(z)
    out=diagnostics(real,est)
    if m is not None and type(m)!=tuple and not reset:
        out.update(scales(m,z))
    assert abs(np.max(abs(real[0][1].reshape(-1,3,4).sum(2)-1)))<1.e-10
    for name in ['center','change','plug','now']:
        m0=comparison(real,est,fees,'center' if name=='now' else name,name=='now')
        for k,v in m0.items():
            out[name+'_'+k]=v
    # Two objectives with lower relevance, and two with exactly none.
    for label,tasks in [('alt',ALT),('null',NULL)]:
        R,E=details(z,tasks)
        r0=comparison(R,E,fees/3)
        for k in ('star','gain','plan','use','number','stop','spent'):
            out[label+'_'+k]=r0[k]
    # Reversal in gross single-teacher demand at a common affordable fee.
    v=rng.uniform(.02,.23,n//2)
    for label,w in [('low',v),('high',rng.uniform(.81,.89,n//2))]:
        r0,e0=details(np.r_[w,-w])
        fee=np.full((n,3),.0005)
        a=one_shot(r0,e0,fee)
        target=one_shot(r0,r0,fee)
        true=target[0][0]
        assert np.all(true==(0 if label=='low' else 1))
        out[label+'_correct']=np.mean(a[0][0]==true)
        out[label+'_gain']=evaluate(r0,e0,fee,a)[0].mean()
        out[label+'_star']=evaluate(r0,r0,fee,target)[0].mean()
    # Same priors as the rational example. The first case has an extremely
    # small one-step margin. The second gives a more substantial buffer.
    R,E=details(np.array([.5,-.5]))
    for label,charge in [('thin',.01),('room',.010875)]:
        f=np.full((2,3),charge)
        best=plan(R,f)
        once=one_shot(R,R,f)
        assert (best[0][0]==0).all() and (once[0][0]==3).all()
        a,b=plan(E,f),one_shot(R,E,f)
        out[label+'_twice']=np.mean(a[0][0]==0)
        out[label+'_once']=np.mean(b[0][0]==3)
        out[label+'_switch']=np.mean((a[0][0]==0)&(b[0][0]==3))
        out[label+'_gain']=evaluate(R,E,f,a)[0].mean()
        out[label+'_first']=evaluate(R,E,f,b)[0].mean()
        out[label+'_star']=evaluate(R,R,f,best)[0].mean()
    assert np.isfinite(list(out.values())).all()
    return out

@torch.no_grad()
def scales(m,z):
    # Prediction rank, deviation and projection occupancy. This evaluation
    # may see hidden states and truth. Actual purchase policies cannot.
    h=m.source(tens(z))
    y=children(m,h).numpy().astype(float)
    p,post=reference(z)
    basis=m.source(tens(np.array([1.]))).numpy().astype(float)[0]
    true=post[:, :, None]*basis
    quoted=m.quote.weight.numpy().astype(float).reshape(2,8,-1)
    centered=(quoted-quoted.mean(1,keepdims=True)).reshape(16,-1)
    sing=np.linalg.svd(centered,compute_uv=False)
    grouped=y.reshape(len(z),12,-1)
    shift=(grouped-true)
    component=(shift@basis)/(basis@basis)
    away=shift-component[:,:,None]*basis
    average=lambda d:np.sum(d*p)/(3*len(z))
    error=np.linalg.norm(shift@centered.T,axis=2)
    norm=np.linalg.norm(shift,axis=2)
    assert np.all(error>=sing[-1]*norm-1.e-8)
    # Check strong-prior exceptions on a rare but perfectly revealing record.
    v=read(m,tens(y),TEST[:1])[:,1,0].reshape(len(z),12)*2-1
    tough=(abs(z)>.8)[:,None]&(REC[:,0]==1)&(REC[:,2]==1)&(z[:,None]*GRADES[REC[:,1]]<0)
    return dict(weak=sing[-1],strong=sing[0],drift=average(norm)/np.linalg.norm(basis),
                perpendicular=average(np.linalg.norm(away,axis=2))/np.linalg.norm(basis),
                response=average(error),rare=abs(v-post)[tough].mean())
