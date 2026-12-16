"""Use two of a buyer's own judgments to organize the files that carry them."""
from recall import INTRO,tree,Customers,torch,np,nn,generate,markov,N,F,R,panel,evaluate
from pathlib import Path
from finite_gate import weights,search,Digital
from estimates import ci,boot,wilson
import sys

GROUPS=['direct','own','first','pool','long','truth']
TRIALS=range(76500,76532)
BATCH=24
STEPS=4200
WARM=1400


def sample(g,mode):
    # Exactly match the background stream, customers and price cards in all groups.
    w,l,k,r=generate(g,'two')
    w=torch.cat([w,torch.zeros((N,2),dtype=torch.long)],1)
    pos=torch.arange(BATCH)
    dest=pos%4
    w[:BATCH,:3]=INTRO[dest]
    new=torch.randint(7,(BATCH,),generator=g)
    turns=4+torch.randint(2,(BATCH,6),generator=g)
    if mode=='long':
        l[:BATCH]=new+3
        w[:BATCH,3:]=turns
    else:
        l[:BATCH]=3+(pos//4%3>0).long()
        w[:BATCH,3]=torch.where(pos//4%3==1,F,R)
    return w,l,k,r


def grouping(net,h):
    # A genuine self-answer. No label is read by this step.
    with torch.no_grad():
        z=net.answer(h,h.new_full((len(h),),.5))>0
        return z[:,0].long()+2*z[:,1].long()


def classify(b,u):
    return (b+u>.5).long()+2*(b-u>.5).long()


def dispersion(h,group):
    one=torch.eye(4)[group]
    m=(one.T@h)/one.sum(0).clamp(min=1)[:,None]
    return (h-m[group]).square().mean()


def fit(seed,mode):
    torch.manual_seed(seed)
    g=torch.Generator().manual_seed(354680+seed)
    net=Customers()
    opt=torch.optim.Adam(net.parameters(),lr=.006)
    diagnostics=[]
    for step in range(STEPS):
        w,l,k,r=sample(g,mode)
        x=net.receive(w)[torch.arange(N),l-1]
        b,u=markov(w,l)
        y=(b+(1-2*r)*u>k).float()
        logits=net.answer(x,k)[torch.arange(N),r]
        task=nn.functional.binary_cross_entropy_with_logits(logits,y)
        loss=task
        if step>=WARM:
            h=x[:BATCH]
            own=grouping(net,h)
            target=classify(b[:BATCH],u[:BATCH])
            groups=dict(own=own,first=own%2,pool=0*own,truth=target)
            penalty=dispersion(h,groups.get(mode,own))
            if mode in groups:
                loss=loss+min(1.,(step-WARM+1)/800)*penalty
            diagnostics.append([float((own!=target).float().mean()),float(penalty.detach()),
                                float(task.detach())])
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return net.eval(),np.asarray(diagnostics).reshape(4,-1,3).mean(1)


@torch.no_grad()
def inspect(net,mode):
    # Compare references to outputs of one operation in both hidden and action space.
    h=net.receive(INTRO)[:,-1]
    A=[]
    for op in (F,R):
        w=torch.cat([INTRO,torch.full((4,1),op)],1)
        v=net.receive(w)[:,-1]
        target=[1,0,2,3] if op==F else [0,1,3,2]
        A.append([float((v-h[target]).norm(dim=1).mean()),
                  float((v-h[target]).norm(dim=1).max())])
    code=((net.sweep(h)[:,:,8])==torch.tensor([[1,1],[0,0],[1,0],[0,1]])).all()
    # Simultaneous distance between signs (zero if collapsed).
    d=float(torch.pdist(h).min())
    return np.array([float(code),d,np.mean(A,0)[0],np.max(A,0)[1]])


def run(folder,idx):
    mode=GROUPS[idx]
    base=Path(folder)/mode
    base.mkdir(parents=True,exist_ok=True)
    for seed in TRIALS:
        f=base/f'{seed}.npz'
        if f.exists():
            continue
        net,d=fit(seed,mode)
        h=inspect(net,mode)
        st=tree(net,'same')
        m,t,s=evaluate(net,panel(seed),'two')
        assert all(np.isfinite(z).all() for z in (d,h,st,m,t,s))
        temp=f.with_suffix('.tmp.npz')
        np.savez(temp,d=d,h=h,v=st,m=m,t=t,s=s,**{k:v.numpy() for k,v in net.state_dict().items()})
        temp.replace(f)
        print(mode,seed,flush=True)


def check():
    for seed in range(30):
        sets=[]
        for mode in GROUPS:
            w,l,k,r=sample(torch.Generator().manual_seed(seed),mode)
            b,u=markov(w,l)
            if mode!='long':
                assert l[:BATCH].max()==4
                copies=classify(b[:BATCH],u[:BATCH]).bincount()
                assert (copies==6).all()
            else:
                assert l[:BATCH].max()<=9
            w2=w[BATCH:]
            active=torch.arange(w.shape[1])[None,:]<l[BATCH:,None]
            assert not ((w2>=6).cumsum(1).bool() & ((w2==F)|(w2==R)) & active).any()
            sets.append((w[BATCH:],l[BATCH:],k,r))
        assert all(torch.equal(a,b) for row in sets for a,b in zip(row,sets[0]))
    # Differentiation of within-group scatter with a stopped choice.
    h=torch.randn(24,16,requires_grad=True)
    p=dispersion(h,torch.arange(24)%4)
    p.backward()
    assert torch.allclose(h.grad.reshape(6,4,16).sum(0),torch.zeros((4,16)),atol=1e-7)
    print("Matched histories, roles, intervention coverage and gradients passed.")


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(sys.argv[1],int(sys.argv[2]))
