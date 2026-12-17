"""Does sharing errors look like sharing a lesson? Change only the residual."""
from currents import *
from currents_fit import collect,tensor,encode,assess,diff,torch,pack,STUDY,EVAL
from learn import ridge
from stability import compare, moments, cka
import time

ARMS=('exact','archived','independent','small','fixed','separate','opposed','large',
      'archived_flip','random')
DETAIL=('scope','own','slope','verdict','reward','advantage','opportunity','metric',
        'power','transfer','payout','fraction','fit','agree_value','supported')
# Conditional measurements at starts where the true protected counts
# would tie, and at those where they would differ.


def rewards(d,n,k):
    a,b,x,c=read(d)
    rng=np.random.default_rng([450188,n,k])
    w=[]
    for i in range(2):
        with np.load(d/f'community{i}.npz') as f:
            p=fit(contrasts(f['y']),f['cash'].astype(float)[:,:96])
            w.append(p*np.sign(a@p))
    # Orthogonal perturbations, independent of prices. Preserve the
    # coefficients on each real site, not just the sum on the sites.
    r=rng.standard_normal((2,len(a)))
    r[:,a!=0]=0.
    r/=np.linalg.norm(r,axis=1,keepdims=True)
    result=[]
    for i in range(2):
        weights=[a,w[0],w[i],a+.05*r[0],a+.40*r[0],a+.40*r[i],
                 a+(.40 if i==0 else -.40)*r[0],a+1.20*r[0],2*a*(a@w[0])-w[0],r[0]]
        out=np.stack(weights,1)
        out/=np.linalg.norm(out,axis=0)
        result.append(out)
    pairs=np.stack(result)
    np.testing.assert_array_equal(pairs[0,:,4:7],np.broadcast_to(pairs[0,:,4:5],(len(a),3)))
    return pairs


def profile(nets,scores,prices,mask,w,reg,group):
    plans=[]
    for u in nets:
        z=diff(pack(u,group))
        q=ridge(z[:,:STUDY],prices[:STUDY],z[:,STUDY:],reg*group)
        plans.append(q)
    v0,v1=plans
    game=prices[STUDY:]
    decoded=compare(v0,v1)
    benefit=.25*(torch.sign(v0)+torch.sign(v1))*game
    best=.5*abs(game)
    own=compare(*scores)
    rows=[]
    for j in (0,1):
        take=torch.as_tensor(mask==j,device=v0.device)
        ratio=take.float().mean()
        def avg(v):
            return v[:,take].flatten(1).mean(1)
        dot=(avg(v0*v1)/(avg(v0**2)*avg(v1**2)).sqrt().clamp_min(1.e-12))
        trust=decoded*abs(game)
        common=abs(scores[0])+abs(scores[1])
        true=.5*(torch.sign(scores[0])+torch.sign(scores[1]))*w[None]
        steps=[ratio,avg(own),dot,avg(decoded),avg(benefit),avg(benefit)*ratio,
               best[take].mean(),avg(trust)/avg(abs(game)[None]),avg(common)*.5,
               avg(true)*ratio,avg(true),avg(1-decoded)*ratio,.5*abs(w[take]).mean(),
               avg(torch.sign(v0)*torch.sign(v1)*benefit),avg(benefit)/best[take].mean()]
        rows.append(torch.stack(torch.broadcast_tensors(*steps),-1))
    return torch.stack(rows).cpu().numpy()


def run(work,n,k):
    d=work/'rebuild'/str(n)/str(k)
    a,b,x,c=read(d)
    pos=np.r_[np.arange(STUDY),np.arange(1024,1024+EVAL)]
    with np.load(d/'cases.npz') as f:
        exam=tensor(encode(f['y'][pos]))
    new=tensor(c[pos,:96])
    core=x[1024:]@a
    mask=(core!=0.).astype(int)
    cash=tensor(core[:,None])
    params=rewards(d,n,k)
    batches,scores=[],[]
    seeds=np.random.SeedSequence([7409,n,k]).generate_state(2)
    for i in range(2):
        with np.load(d/f'train{i}.npz') as f:
            y=f['y']
        u=(raw(y)@params[i]).astype('f')
        a1,q=collect((tensor(encode(y)),u),exam,None,seeds[i],512,16,scalar=True)
        batches.append(a1)
        scores.append(diff(q)[:,:,STUDY:,:])
        if i==0:
            for t in (5,6):
                torch.testing.assert_close(scores[0][:,4], scores[0][:,t],atol=.00005,rtol=.00005)
    metrics=[]
    detail=[]
    for j,uv in enumerate(zip(*batches)):
        per=[]
        sliced=[]
        for m in (1,16):
            results=assess(*uv,new,m)[:,0,:10]
            per.append(results)
            # First ten only. Remove the extra untrained bank added by collect.
            pred=[s[:m].mean(0) for s in scores]
            conditional=profile([v[:,:10] for v in uv],pred,new,mask,cash,18.75,m)
            np.testing.assert_allclose(conditional[:,:,5].sum(0),results[1,:,3],atol=1.e-6)
            np.testing.assert_allclose(1.-conditional[:,:,11].sum(0),results[1,:,2],atol=1.e-6)
            sliced.append(conditional)
        metrics.append(per)
        detail.append(sliced)
    for u in (metrics,detail):
        assert np.isfinite(u).all()
    direct=[]
    for w in params:
        g=x@w
        targets=c[:,:96]
        z=np.sign(g[1024:])[:, :,None]*np.sign(g[:128].T@targets[:128])[None]
        direct.append(.5*(z*targets[1024:,None]).mean((0,2)))
    np.savez(d/'ties.npz',metrics=metrics,detail=detail,parameters=params,direct=direct)


if __name__=='__main__':
    work=Path(sys.argv[1])
    for v in map(int,sys.argv[2:]):
        start=time.perf_counter()
        run(work,*divmod(v,1000))
        print(v,round(time.perf_counter()-start,2),flush=True)
