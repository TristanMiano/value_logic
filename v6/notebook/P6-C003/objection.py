"""At a full price book, does greater competence help with a later objection?"""
from appeal import inputs,pack,ledger,bound,setup,Path,TRIALS,torch,np,P,F,R,ci,boot,sys
from organize import sample,tree,markov,grouping,dispersion
from certain import EYE
from certain_panel import finite

ARMS=['finish','head','evidence','terms','both']
TIME=[0,100,400,1400]
LABELS=['current','perfect','ceiling','cap','bothsat','narrow','short','tree','retained']
READS=['evidence','terms']
N=64


def batch(g,arm):
    w,l,k,r=sample(g,'own')
    # Keep first half as in the old stream. Replace the other half with long runs.
    w=torch.cat([w,torch.zeros((2*N,5),dtype=torch.long)],1)
    n=torch.randint(3,12,(N,),generator=g)
    sign=torch.randint(4,(N,),generator=g)
    op=4+torch.randint(2,(N,),generator=g)
    dominant=torch.randint(2,(N,),generator=g).bool()
    shift=torch.randint(1,5,(N,),generator=g).minimum(n-1)
    pos=torch.arange(N)+N
    w[pos,:2]=torch.tensor([0,1])
    w[pos,2:]=sign[:,None]
    w[pos,n+1]=torch.where(dominant,sign+6,sign)
    l[pos]=n+3
    # A matching reversal produces opposing evidence on the same account.
    move=((arm in ['evidence','both'])&(op==F)&(sign<2))
    move|=((arm in ['terms','both'])&(op==R)&(sign>=2))
    w[pos,n+2-shift*(move&~dominant).long()]=op
    return w,l,k,r


def adverse(s,c,axis,n):
    # For B the commercial token contributes with opposite sign.
    d=s[:,c].long()*(-1 if c and axis else 1)
    return ((d>0).long()+2*axis)[:,None].expand(-1,n)


@torch.no_grad()
def study(net,seed):
    seq=inputs()
    words,l=pack(seq)
    q=ledger(seq)
    s=q.sign()
    h=net.receive(words)[torch.arange(len(l)),l-1]
    z=net.sweep(h)
    now=q[:,:,None]>P
    good=z==now
    y=(q.abs()[:,0]>10.5)
    pure=(words[:,2]<2)
    finite_case=(torch.arange(len(l))%2==0)
    yes=net.answer(h,torch.full((len(h),),.5))>0
    wanted=2*yes.long()-1
    cap=torch.stack([net.answer(h,wanted[:,i]*k)[:,i]*wanted[:,i]>0
                     for i in (0,1) for k in (2.5,7.5)],1).all(1)
    future=[]
    for a in range(2):
        results=[]
        for i in (0,1):
            w=adverse(s,i,a,8)
            v=net.gru(EYE[w],h[None].contiguous())[0]
            decision=net.answer(v[:,-1],s[:,i]*2.5)[:,i]*s[:,i]>0
            early=net.answer(v[:,3],s[:,i]*2.5)[:,i]*s[:,i]>0
            full=net.sweep(v[:,-1])[:,i]==((q[:,i]-8*s[:,i])[:,None]>P)
            results.append(torch.stack([decision==y,early==(q[:,i].abs()>6.5),full.all(1)],1))
        trials=torch.stack(results,1)
        masks=[torch.ones(len(h),dtype=torch.bool),finite_case,~finite_case,
               finite_case&(pure==(a==0)),finite_case&(pure!=(a==0))]
        future.append([trials[m].double().mean(0).numpy() for m in masks])
    old=finite(seed+31100,512)[0][3]
    b,u=markov(old)
    thought=net.sweep(net.receive(old)[:,-1])
    exact=torch.stack([b+u,b-u],1)[:,:,None]>P
    performance=tree(net,'same')[-1,2]
    sat=(q[:,0].abs()>=8)
    narrow=good[:,:,5:11].all(2).all(1)
    stage=[good.double().mean(),good.all(2).all(1).double().mean(),bound(z,y),
           (cap==y).double().mean(),good[sat].all(2).all(1).double().mean(),
           narrow.double().mean(),(thought==exact).double().mean(),
           performance,torch.tensor((cap[y]).double().mean().item()).item()]
    return np.array(stage),np.asarray(future)


def learn(folder,seed,arm):
    net=setup(folder,'own',seed).float()
    if arm=='head':
        net.gru.requires_grad_(False)
    net.train()
    opt=torch.optim.Adam((p for p in net.parameters() if p.requires_grad),lr=.0015)
    g=torch.Generator().manual_seed(405681+seed)
    results=[]
    for step in range(TIME[-1]+1):
        if step in TIME:
            results.append(study(net.eval(),seed))
            net.train()
        if step==TIME[-1]:
            break
        w,l,k,r=batch(g,arm)
        h=net.receive(w)[torch.arange(len(w)),l-1]
        b,u=markov(w,l)
        t=net.answer(h,k)[torch.arange(len(w)),r]
        loss=torch.nn.functional.binary_cross_entropy_with_logits(t,(b+(1-2*r)*u>k).float())
        if arm!='head':
            loss=loss+dispersion(h[:24],grouping(net,h[:24]))
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return [np.stack(x) for x in zip(*results)]


def run(folder,target,i):
    arm=ARMS[i]
    place=Path(target)/arm
    place.mkdir(parents=True,exist_ok=True)
    for seed in TRIALS:
        path=place/f'{seed}.npz'
        if path.exists():
            continue
        a,t=learn(folder,seed,arm)
        assert np.isfinite(a).all() and np.isfinite(t).all()
        tmp=path.with_suffix('.temp.npz')
        np.savez(tmp,a=a,t=t)
        tmp.replace(path)
        print(arm,seed,flush=True)


def check():
    for seed in range(30):
        aligned=[]
        for arm in ARMS:
            w,l,k,r=batch(torch.Generator().manual_seed(seed),arm)
            b,u=markov(w,l)
            active=torch.arange(14)[None]<l[:,None]
            aligned.append([torch.where(active,w,12).sort(1)[0],l,k,r])
            new=w[N:]
            mask=(new>=4)&(new<6)
            assert (mask.sum(1)==1).all()
            flipped=mask.long().argmax(1)
            early=flipped<l[N:]-1
            assert (flipped>=l[N:]-5).all()
            if arm=='evidence':
                assert (new[early,2]<2).all()
            if arm=='terms':
                assert (new[early,2]>=2).all()
            if arm in ['finish','head']:
                assert not early.any()
            assert (new[early]<6).all()
        assert all(torch.equal(a,b) for x in aligned for a,b in zip(x,aligned[0]))
    q=ledger(inputs())
    for c in (0,1):
        for a in (0,1):
            adv=adverse(q.sign(),c,a,8)
            full=ledger([w+x.tolist() for w,x in zip(inputs(),adv)])
            assert torch.equal(full[:,c],q[:,c]-8*q[:,c].sign())
    print("Matched active tokens, customer, price, allowed lessons and actual challenge labels passed.")


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(*sys.argv[1:3],int(sys.argv[3]))
