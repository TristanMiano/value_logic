"""Move the informative price across time while keeping input streams fixed."""
from objection import (sample,adverse,pack,ledger,bound,torch,np,EYE,F,R,grouping,
                        dispersion,setup,P,sys,markov,TRIALS,Path,ci,boot)
from recall import tree

ARMS=['early','belief','contract','late']
CHECKS=[0,200,600,1600]
DEPTHS=[4,5,6,7,8,10]
N=32
M=2*N
HERE=['action','all','ceiling','probe','distance','trigger','fullbook']
LATER=['read','exact','order','strict','swap','uncut','mae']


def training(g,arm):
    w,l,k,r=sample(g,'own')
    w=torch.cat((w,torch.zeros((4*N,9),dtype=torch.long)),1)
    j=torch.randint(4,(N,),generator=g)
    switch=4+torch.randint(2,(N,),generator=g)
    n=torch.randint(8,12,(N,),generator=g)
    axis=torch.randint(2,(N,),generator=g)
    c=r[M:M+N]
    sign=(1-2*(j%2))*(1-2*((j//2)==(switch-4)).long())
    s=sign*torch.where(j>=2,1-2*c,1)
    adverse_soft=(s*torch.where(axis==1,1-2*c,1)>0).long()+2*axis
    chunks=torch.arange(18)[None]-n[:,None]-2
    new=torch.where(chunks<0,j[:,None],torch.where(chunks==0,switch[:,None],adverse_soft[:,None]))
    new[:,:2]=torch.tensor([0,1])
    w[M:]=new.repeat(2,1)
    l[M:M+N]=n+3
    l[M+N:]=n+7
    r[M+N:]=c.clone()
    low=2.5*s
    high=(4.5+torch.randint(3,(N,),generator=g))*s
    late=((arm in ['belief','late'])&(axis==0))|((arm in ['contract','late'])&(axis==1))
    k[M:M+N]=torch.where(late,low,high)
    k[M+N:]=torch.where(late,high,low)
    return w,l,k,r


def cases(neutral):
    # Last index is strength. It changes no correct current decision.
    out=[]
    for pair in neutral:
        for j in range(4):
            for op in (4,5):
                for n in range(8,12):
                    if pair is None:
                        out.append([j]*4+[0,1]+[j]*(n-4)+[op])
                    else:
                        out.append([*pair]+[j]*n+[op])
    return out


def file(net,seq):
    w,l=pack(seq)
    return net.receive(w)[torch.arange(len(w)),l-1]


def factual(net,h,n):
    # Privileged strength supervision on all 32 familiar sequences,
    # with a single linear reader of strength and nearest-file baseline.
    seq=cases([(0,1)])
    train=file(net,seq).double()
    t=ledger(seq)[:,0].abs().double()-9.5
    d=train.mean(0)
    a=train-d
    q=h.double()-d
    v=torch.linalg.solve(a.T@a+.001*torch.eye(16,dtype=torch.double),a.T@t)
    pred=(q@v+9.5).round().clamp(8,11)
    near=(t[torch.cdist(q,a).argmin(1)]+9.5)
    return (pred==n).double().mean(),(near==n).double().mean()


def quantify(net,seq):
    h=file(net,seq)
    value=ledger(seq)
    s=value.sign()
    n=value[:,0].abs()
    now=net.sweep(h)
    expected=value[:,:,None]>P
    correct=now==expected
    strict0=correct.all(2).all(1)
    hsh=torch.cat((now.flatten(1).long(),s.long()),dim=1)
    counts=np.unique(hsh.numpy(),axis=0,return_inverse=True)[1].reshape(-1)
    best=np.stack([np.bincount(counts,weights=(n.numpy()==u)) for u in range(8,12)]).max(0).sum()/len(n)
    closed=correct[:,:,5:11].all(2).all(1)
    basic=[float(correct.double().mean()),float(strict0.double().mean()),best,*factual(net,h,n),
           float(closed.double().mean()),float(strict0.reshape(-1,4).all(1).double().mean())]
    result=[]
    for axis in (0,1):
        seen=[]
        for role in (0,1):
            suffix=adverse(s,role,axis,max(DEPTHS))
            z=net.gru(EYE[suffix],h[None].contiguous())[0][:,[j-1 for j in DEPTHS]]
            z=net.sweep(z.reshape(-1,16))[:,role].reshape(len(s),len(DEPTHS),16)
            steps=torch.tensor(DEPTHS)[None,:]
            label=s[:,role,None]*(n[:,None]-steps)
            full=z==(label[:,:,None]>P)
            read=s[:,role,None]*(z.sum(2)-8)+steps
            error=(read-n[:,None]).abs()
            # Endpoint donor substitutions from a state with all questions aligned.
            # With correct current books on both endpoints, all later prices must
            # agree with the respective counterfactual, for both 8 and 11.
            hit=full.all(2)
            clean=hit&strict0[:,None]
            paired=clean.reshape(-1,4,len(DEPTHS))
            swap=paired[:,0]&paired[:,-1]
            seq_scores=[(error==0).double().mean(0),hit.double().mean(0),
                        full.double().mean((0,2)),clean.double().mean(0),
                        swap.double().mean(0),paired.all(1).double().mean(0),error.double().mean(0)]
            seen.append(torch.stack(seq_scores,1).numpy())
        result.append(np.stack(seen))
    return np.asarray(basic),np.stack(result)


@torch.no_grad()
def inspect(net):
    v=[quantify(net,cases(s)) for s in [[(1,0),(2,3),(3,2)],[None],[(0,1)]]]
    return np.stack([x[0] for x in v]),np.stack([x[1] for x in v]),tree(net,'same')[-1,2]


def train(folder,seed,arm):
    g=torch.Generator().manual_seed(357709+seed)
    net=setup(folder,'own',seed).float()
    opt=torch.optim.Adam(net.parameters(),lr=.0015)
    evidence=[]
    for step in range(CHECKS[-1]+1):
        if step in CHECKS:
            evidence.append(inspect(net.eval()))
            net.train()
        if step==CHECKS[-1]:
            break
        w,l,k,r=training(g,arm)
        b,u=markov(w,l)
        h=net.receive(w)[torch.arange(len(l)),l-1]
        p=net.answer(h,k)[torch.arange(len(l)),r]
        y=b+(1-2*r)*u>k
        loss=torch.nn.functional.binary_cross_entropy_with_logits(p,y.float())
        loss=loss+dispersion(h[:24],grouping(net,h[:24]))
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return net,[np.stack(x) for x in zip(*evidence)]


def run(folder,target,i):
    arm=ARMS[i]
    place=Path(target)/arm
    place.mkdir(parents=True,exist_ok=True)
    for seed in TRIALS:
        path=place/f'{seed}.npz'
        if path.exists():
            continue
        net,(a,t,s)=train(folder,seed,arm)
        assert all(np.isfinite(v).all() for v in [a,t,s])
        tmp=path.with_suffix('.temp.npz')
        np.savez(tmp,a=a,t=t,z=s,**{k:v.numpy() for k,v in net.state_dict().items()})
        tmp.replace(path)
        print(arm,seed,flush=True)


def check():
    for seed in range(40):
        samples=[]
        for arm in ARMS:
            w,l,k,r=training(torch.Generator().manual_seed(seed),arm)
            b,u=markov(w,l)
            score=b+(1-2*r)*u
            n=score[M:M+N]
            assert torch.equal(score[M+N:],n-4*n.sign())
            assert (k[M:]*score[M:]>0).all()
            assert (n.abs()>=8).all() and (n.abs()<=11).all()
            assert ((k[M:,None]==P).sum(1)==1).all()
            high=k[M+N:].abs()>2.5
            if arm=='early':
                assert not high.any()
            if arm=='late':
                assert high.all()
            samples.append((w,l,r,k[:M],k[M:].reshape(2,N).sort(0)[0]))
        assert all(torch.equal(a,b) for x in samples for a,b in zip(samples[0],x))
    for neutral in [None,(1,0),(2,3),(3,2)]:
        allseq=cases([neutral])
        q=ledger(allseq)
        assert (q.abs()==torch.arange(8,12).repeat(8)[:,None]).all()
        for a in (0,1):
            for i in (0,1):
                adv=adverse(q.sign(),i,a,10)
                cmd=adv.reshape(-1,4,10)
                assert (cmd==cmd[:,:1]).all()
                for d in DEPTHS:
                    rec=ledger([w+v[:d].tolist() for w,v in zip(allseq,adv)])[:,i]
                    n=q[:,i].abs()
                    assert ((rec[:,None]>P).sum(1)-8==q[:,i].sign()*(n-d)).all()
    print("Schedules, thresholds, signed order recovery and equal suffixes passed.")


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(*sys.argv[1:3],int(sys.argv[3]))
