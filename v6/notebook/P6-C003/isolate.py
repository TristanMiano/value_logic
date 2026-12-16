"""Does an unrestricted neural comparison learn a reusable personal score?"""
from verdict import (Court,at,torch,np,ARMS,SEEDS,TIMES,LEARN,Cases,load,
                     join,choose,pairprob,Path,sys)
from estimates import ci

SCORERS=['native','odd','tangent','anchors','symonly','residual','swapped','random','pc','fixed']
METERS=['ref','peer','agrees','power','error','riskBound','shift','outside']
STEPS=[100,1200]


def parts(net):
    w=net.contest[0]
    a,b=w.weight.detach().double().chunk(2,dim=1)
    return a+b,a-b,w.bias.detach().double(),net.contest[2].weight[0].detach().double()


def derivative(x):
    p=x.sigmoid()
    return p+x*p*(1-p)


def direct(mid,diff,v):
    silu=torch.nn.functional.silu
    return (silu(mid+diff*.5)-silu(mid-diff*.5))@v


def frame(net,training,seed):
    # Common mean in the representation of training cases.
    c,d,b,v=parts(net)
    p=training.sample(np.random.default_rng(7736),8192)
    h=net.represent(torch.as_tensor(training.x[p[:,0,None],p[:,1:]])).double()
    mean=h.mean((0,1))
    barrier=c@mean+b
    direction=d.T@(v*derivative(barrier))
    delta=h[:,0]-h[:,1]
    moment=delta.T@delta/len(delta)
    lam,q=torch.linalg.eigh(moment)
    assert lam.min()>0
    # The operator uses the training disagreement metric. Every one-dimensional
    # exchange has equal mean squared change in this metric on the sample.
    normal=q*lam.sqrt()
    a=normal.T@direction
    a/=a.norm()
    z=torch.randn(24,dtype=torch.double,generator=torch.Generator().manual_seed(83219+seed))
    z-=a@z*a
    other=torch.linalg.solve(normal.T,z)
    pc=q[:,-1]
    def dual(u):
        t=moment@u
        return u,t/(u@t)
    anchors=h[:16].reshape(-1,24).clone()
    return (c,d,b,v,barrier,mean,anchors,lam.max()/lam.min(),
            dual(direction),dual(other),dual(pc))


def projected(delta,frame):
    u,v=frame
    return (delta@u)[:,None]*v


@torch.no_grad()
def evaluate(net,training,test,seed):
    ctrl=frame(net,training,seed)
    c,d,b,v,barrier,mean,anchors,cond,main,rand,pc=ctrl
    h=test.hidden(net).double()
    allgap=[]
    bounds=[]
    # A common set of 32 opponents from a separate population of items.
    # Opponents may agree with a claim; never interpreted as actual extra votes.
    keys,ids=torch.unique(test.q[:,:1]*h.shape[1]+test.q[:,1:],return_inverse=True)
    claim=h.reshape(-1,h.shape[-1])[keys]
    appraisal=0
    a=claim@(c+d).T*.5
    g=claim@(c-d).T*.5
    for u in anchors:
        appraisal=appraisal+(torch.nn.functional.silu(a+(c-d)@u*.5+b)
                      -torch.nn.functional.silu(g+(c+d)@u*.5+b))@v
    anchor_gap=(appraisal[ids[:,0]]-appraisal[ids[:,1]])/len(anchors)
    for start in range(0,len(test.q),8192):
        rows=test.q[start:start+8192]
        x,y=h[rows[:,:1],rows[:,1:]].unbind(1)
        u=(x+y)*.5@c.T+b
        delta=x-y
        z=delta@d.T
        part=projected(delta,main)@d.T
        full=direct(u,z,v)
        tangent=delta@main[0]
        odd=z@(v*.5)
        part_only=direct(u,part,v)
        minus=direct(u,z-part,v)
        act=direct(u,z-2*part,v)
        mix=direct(u,z-2*projected(delta,rand)@d.T,v)
        wide=direct(u,z-2*projected(delta,pc)@d.T,v)
        flat=direct(barrier,z,v)
        scores=[full,odd,tangent,anchor_gap[start:start+len(rows)],
                part_only,minus,act,mix,wide,flat]
        allgap.append(torch.stack(scores,1).numpy())
        # Bound via the derivative on the actual pair segment. Within
        # [-2,2] the derivative is increasing (see analytic note).
        left=u-z.abs()/2
        right=u+z.abs()/2
        dl,dr=derivative(left),derivative(right)
        low=torch.minimum(dl,dr)
        high=torch.maximum(dl,dr)
        # Avoid reliance on a decimal location of an extremum. On
        # [-2,2] monotone, on either outside part use global enclosure.
        low=torch.where(left< -2,torch.minimum(low,low.new_full((),-.25)),low)
        high=torch.where(right>2,torch.maximum(high,high.new_full((),1.25)),high)
        # If the segment lies in a tail, both endpoints and its extremum
        # are enclosed by the corresponding one-sided addition.
        bigger=torch.maximum((low-derivative(barrier)).abs(),(high-derivative(barrier)).abs())
        bound=((z.abs()*bigger)@v.abs())
        assert (bound+1e-10>=(full-tangent).abs()).all()
        bounds.append(torch.stack([bound,tangent.abs()],1).numpy())
    gap=np.concatenate(allgap)
    check=np.concatenate(bounds)
    g0=gap[:,0]
    p,t=test.p,test.t
    pairs=[]
    trios=[]
    for d1 in gap.T:
        same=(d1*g0>0)+.5*((d1==0)|(g0==0))
        chosen=(d1>0).astype(float)+.5*(d1==0)
        ref=p.hit[:,1]+chosen*pairprob(p.hit.astype(float))
        peer=p.peer[:,1]+chosen*pairprob(p.peer)
        sec=np.column_stack([p.avg(q) for q in [ref,peer,same,d1*d1,(d1-g0)**2,
                    (check[:,1]>check[:,0]),(g0-d1)*g0,abs(d1)>1]])
        pairs.append(sec)
        rule=choose(join(d1,test.edges))
        trios.append(np.column_stack([t.avg((rule*q).sum(1)) for q in [t.hit,t.peer]]))
    return np.stack(pairs),np.stack(trios),float(cond)


@torch.no_grad()
def test_frame(folder):
    train=Cases(load(folder),LEARN)
    net=at(folder,SEEDS[0],'pair',1200).double()
    net.hidden.float()
    c,d,b,v,z,mu,anc,_,target,control,pc=frame(net,train,SEEDS[0])
    x=net.represent(torch.as_tensor(train.take(train.q[:300])[0])).double()
    delta=x[:,0]-x[:,1]
    u=x.mean(1)@c.T+b
    gap=direct(u,delta@d.T,v)
    assert torch.allclose(net.gap(x),gap,atol=1e-11)
    p=projected(delta,target)
    xp=x+torch.stack([-p,p],dim=1)
    assert torch.allclose(net.gap(xp),direct(u,(delta-2*p)@d.T,v),atol=1e-11)
    assert torch.allclose(xp.mean(1),x.mean(1))
    assert torch.allclose((delta-2*p)@target[0],-delta@target[0])
    assert torch.allclose((delta-2*projected(delta,control))@target[0],delta@target[0])
    step=1e-6
    assert torch.allclose(direct(z,step*delta@d.T,v)/step,delta@target[0],atol=1e-8)
    print("Learned SiLU, midpoint, intervention, unchanged control and tangent identity passed.")


def run(folder,part,idx):
    train=Cases(load(folder),LEARN)
    test=Court(folder,part)
    for arm in ['pair','panel']:
        for seed in list(SEEDS)[idx::4]:
            dest=Path(folder)/part/f'metric_{arm}{seed}.npz'
            if dest.exists():
                continue
            a,t,k=zip(*(evaluate(at(folder,seed,arm,s),train,test,seed) for s in STEPS))
            assert all(np.isfinite(z).all() for z in a+t)
            tmp=dest.with_suffix('.tmp.npz')
            np.savez(tmp,a=np.stack(a),t=np.stack(t),k=k)
            tmp.replace(dest)
            print(arm,seed,flush=True)


if __name__=='__main__':
    if len(sys.argv)==2:
        test_frame(sys.argv[1])
    else:
        run(*sys.argv[1:3],int(sys.argv[3]))
