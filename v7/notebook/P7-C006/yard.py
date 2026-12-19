"""Audit partial price protection by controlled interventions on two anchors."""
import sys
from pathlib import Path
from works import (np, N, K, CUT, circle, mark, cut, quotes, rms, normalize,
                   policy_solve, scenarios, production, greedy, perron)
from quotes import technology, bids, ask
from support import grade, table, meanrow

GRID=np.array([.01,.10,.50,1.])


def solve(m,p,lam,beta,reference=None):
    # Leading dimension indexes economies. Rows are priced by their own
    # old target with weight beta and the new downstream appraisal otherwise.
    if reference is None:
        reference=p
    src=reference*beta
    v=p.copy()
    for it in range(40):
        action=greedy(m,v)
        rows=production(m,action)
        op=rows*(1.-beta[:,:,None])/lam[:,None,None]
        v=np.linalg.solve(np.eye(N)-op,src[...,None])[...,0]
        target=src+(1-beta)*quotes(m,v).max(-1)/lam[:,None]
        if abs(target-v).max()<1e-9:
            assert v.min()>0
            return v
    raise RuntimeError('dynamic controls')


def sites(keys):
    a=np.array([np.random.default_rng([337,k]).choice(N,3,replace=False) for k in keys])
    return a[:,0],a[:,1],a[:,2]


def mask(pair,weights):
    return sum(np.eye(N)[i]*b[:,None] for i,b in zip(pair,weights.T))


def elicit(m,p,lam,pair,weights,d=.30):
    beta=mask(pair,weights)
    return np.stack([solve(cut(m,i,d),p,lam,beta) for i in pair],1)


def invert(m,p,lam,pair,values,d=.30):
    # Linear equations for the two odds. Signed determinant, no rounding.
    a=values/p[:,None]
    expected=np.stack([quotes(cut(m,i,d),values[:,j]).max(-1)
                       for j,i in enumerate(pair)],1)/lam[:,None,None]
    b=(values-expected)/p[:,None]
    i,j=pair
    row=np.arange(len(m))
    ka=a[row,:,j]-a[row,:,i]
    mat=np.stack([b[row,:,i],-b[row,:,j]],2)
    t=np.linalg.solve(mat,ka[:,:,None])[:,:,0]
    return 1/(1+t)


def forecast(m,p,lam,pair,third,weights):
    # Revise the first protected aim. Also reduce output of an untested
    # supplier. All response commitments and old discount stay in force.
    ref=p*(1.+.35*np.eye(N)[pair[0]])
    return solve(cut(m,third,.21),p,lam,mask(pair,weights),ref)


def menu_error(pred,true):
    # Price relative to baseline, log offsets uniform on [-.25,.25].
    def cutpoints(diff):
        return np.clip(diff[...,None]-diff[...,None,:],-.25,.25)
    return (abs(cutpoints(pred)-cutpoints(true))).sum((-2,-1))/(.5*N*(N-1))


def estimate(keys,m,buyer,nstep,noise):
    # Include a continuous test with the exact oracle. Operational test uses
    # a discrete prior and compares forward models, robust to small noise.
    p,l=circle(m)
    q,k=circle(buyer)
    i,j,z=sites(keys)
    pair=(i,j)
    bvals=np.stack([np.random.default_rng([4320,a]).uniform(.01,1.,2) for a in keys])
    y=elicit(m,p,l,pair,bvals)
    bhat=invert(m,p,l,pair,normalize(y))
    assert np.max(abs(bhat-bvals))<1e-7
    row=np.arange(len(keys))
    grid=np.array([(u,v) for u in GRID for v in GRID])
    def label(a):
        return np.broadcast_to(a,(len(keys),len(a)))
    def signature(weights):
        pr=elicit(buyer,q,k,pair,weights)
        return mark(pr)-mark(q)[:,None]
    def future(weights):
        return mark(forecast(buyer,q,k,pair,z,weights))-mark(q)
    prediction=np.stack([signature(label(g)) for g in grid],1)
    later=np.stack([future(label(g)) for g in grid],1)
    # Draw one hidden degree pair per independent economy.
    truth=np.array([np.random.default_rng([8007,a]).integers(16) for a in keys])
    weights=grid[truth]
    raw=elicit(m,p,l,pair,weights)
    gen=np.random.default_rng([727,int(keys[0]),nstep])
    observation=bids(raw,gen,nstep,noise)
    before=bids(p,gen,nstep,noise)
    measured=observation-before[:,None]
    repeat=bids(raw[:,0],gen,nstep,noise)-before
    changes=mark(forecast(m,p,l,pair,z,weights))-mark(p)
    def method(tags):
        h=grid[tags]
        pred=later[row,tags]
        return dict(joint=(tags==truth)*1.,single=(h==weights).mean(-1),
                    mae=abs(h-weights).mean(-1),
                    error=menu_error(pred,changes),logerr=rms(pred-changes))
    error=((measured[:,None]-prediction)**2).mean(-1)
    result=dict(
        one=method(error[:,:,0].argmin(-1)),
        repeat=method((error[:,:,0]+((repeat[:,None]-prediction[:,:,0])**2).mean(-1)).argmin(-1)),
        both=method(error.sum(-1).argmin(-1)),
        hard=method(np.full(len(keys),len(grid)-1)),
        middle=method(np.full(len(keys),10)),
        oracle=method(truth))
    # One anchor at i. Compare first response to its own hit with a new
    # intervention adding a known, temporary, fully protected shop at j.
    beta=weights[:,0]
    d=1-(1-beta)*CUT
    first=p*(1-(1-d)[:,None]*np.eye(N)[i])
    rawhit=solve(cut(m,i),p,l,mask(pair,np.stack([beta,beta*0+1],1)))
    early=bids(first,gen,nstep,noise)-bids(p,gen,nstep,noise)
    pause=bids(rawhit,gen,nstep,noise)-bids(p,gen,nstep,noise)
    by1=mark(q[:,None]*(1-(1-GRID[None,:,None])*CUT*np.eye(N)[i][:,None]))-mark(q)[:,None]
    by2=prediction[:,3::4,0,:]
    def gradeprobe(x,model):
        b=GRID[rms(x[:,None]-model).argmin(-1)]
        return (b==beta)*1.,abs(b-beta)
    a,ea=gradeprobe(early,by1)
    b,eb=gradeprobe(pause,by2)
    # Free estimate of a reset probe: calibrated feedback from first impact
    # can be more informative than a second, potentially costly commitment.
    diag=dict(early=a,extra=b,early_mae=ea,extra_mae=eb,
              continuous=abs(bhat-bvals).max(-1),no_change=menu_error(np.zeros_like(changes),changes))
    return result,diag


def main(work):
    keys=np.arange(65000,65512)
    records,tests={},[]
    rows,side=[],[]
    for sample in [32,256,2048]:
        true,m,other=technology(keys,sample)
        for label,buyer in [('independent',other),('shared',m)]:
            for precision,n,val in [('usual',10,.015),('fine',16,.0001)]:
                out,d=estimate(keys,m,buyer,n,val)
                settings=dict(trials=sample,belief=label,observation=precision)
                for tag,r in out.items():
                    rows.append(meanrow(r,**settings,probe=tag))
                side.append(meanrow(d,**settings))
                records[sample,label,precision]=out,d
    table(work,'yard_choice',rows)
    table(work,'yard_scale',side)
    def r(name='both',field='joint',s=256,common=False,precision='usual'):
        return records[s,'shared' if common else 'independent',precision][0][name][field]
    def rate(field,common=False):
        return records[256,'shared' if common else 'independent','usual'][1][field]
    tests=[
        ('both',r(),'>',.40),
        ('two_hits',r()-r('repeat'),'>',.08),
        ('mae',r('repeat','mae')-r(field='mae'),'>',.05),
        ('improved_technology',r(s=2048)-r(s=32),'>',.10),
        ('improved_measurement',r(precision='fine')-r(),'>',.10),
        ('shared_beliefs',r(common=True)-r(),'>',.05),
        ('clean',r(common=True,precision='fine'),'>',.96,True),
        ('fixed_rival',r('hard','error')-r(field='error'),'>',.05),
        ('middle_rival',r('middle','error')-r(field='error'),'>',.02),
        ('transfer_repeat',r('repeat','error')-r(field='error'),'>',.01),
        ('close_to_oracle',r(field='error')-r('oracle','error'),'<',.02),
        ('introduce_reference',rate('extra'),'>',.75,True),
        ('beats_first',rate('extra')-rate('early'),'>',.05)]
    grade(work,'yard_tests',tests,keys)


if __name__=='__main__':
    main(Path(sys.argv[1]))
