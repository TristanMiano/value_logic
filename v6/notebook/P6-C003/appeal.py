"""When can a competent network afford to replace its file with a stronger one?"""
from organize import TRIALS, Customers, INTRO, torch, np, Path, weights, F, R, ci, boot
from certain import markov,P
import sys

ARMS=['direct','own','long','first','pool']
ALLOW=(4,6,8)
KEYS=['base','far','wide','blend','think','roots','store','never','label']
COLS=['good','joint','hit','risk','wrong','keep','actions','restore','alias']
PRICE=2.5


def inputs():
    # q = 3,...,11. Pair each length with a dominant message instead of its last unit.
    # Prepend each of three canceling pairs, reserving (0,1) for calibration.
    out=[]
    for n in range(3,12):
        for start in ((1,0),(2,3),(3,2)):
            for j in range(4):
                for a in (F,R):
                    for dominant in (0,1):
                        token=j+6 if dominant else j
                        out.append([*start,*([j]*(n-1)),token,a])
    return out


def gallery():
    return [[j]*n+[a] for n in range(1,7) for j in range(4) for a in (F,R)]


def pack(w):
    l=torch.tensor(list(map(len,w)))
    a=torch.tensor([x+[0]*(int(l.max())-len(x)) for x in w])
    return a,l


def ledger(w):
    words,l=pack(w)
    b,u=markov(words,l)
    return torch.stack([b+u,b-u],1)


def stimuli(w):
    return torch.eye(10,dtype=torch.float64)[w]


def file(net,w):
    a,l=pack(w)
    return net.gru(stimuli(a))[0][torch.arange(len(l)),l-1]


def logit(net,h,p):
    return net.answer(h,h.new_ones(len(h))*p)


def explain(net,h):
    return 2*(logit(net,h,.5)>0).long()-1


def demand(net,h,s,p):
    # Decisions at both poles on their own side of zero.
    return torch.stack([logit(net,h,p*s[:,i])[:,i] for i in range(2)],1)*s>0


def imagine(net,h,s):
    # Each judgment gets the physical challenge counter to its own sign.
    n=len(h)
    x=(s.flatten()>0).long().unsqueeze(-1).expand(-1,max(ALLOW))
    z=net.gru(stimuli(x),h.repeat_interleave(2,0)[None].contiguous())[0]
    return torch.cat([h[:,None,None].expand(-1,2,1,-1),z.reshape(n,2,max(ALLOW),-1)],2)


def future(net,z,s,k,p):
    return torch.stack([logit(net,z[:,i,k],p*s[:,i])[:,i] for i in range(2)],1)*s>0


def towards(h,z):
    return torch.linalg.vector_norm(h[:,None]-z[None],dim=2)


def meter(net,h):
    p=P.double()
    return net.answer(h[:,None,:].expand(-1,len(p),-1),p[None].expand(len(h),-1))>0


def bound(a,y):
    # Best possible lookup using exactly a, even with test labels.
    _,i=np.unique(a.numpy().reshape(len(y),-1),axis=0,return_inverse=True)
    i=i.reshape(-1)
    count=[np.bincount(i,weights=(y.numpy()==f)) for f in [True,False]]
    return np.maximum(*count).sum()/len(y)


def centers(net):
    root=file(net,INTRO.tolist())
    paired=[w+[a] for w in INTRO.tolist() for a in (F,R)]
    z=file(net,paired)
    now=explain(net,root)
    code=(explain(net,z)[:,None]==now[None]).all(2)
    assert (now==ledger(INTRO.tolist()).sign()).all() and (code.sum(1)==1).all()
    dst=code.long().argmax(1)
    rr=towards(z,root)
    radius=rr[torch.arange(8),dst].max()
    correct=ledger(paired).sign()
    recover=bool((now[dst]==correct).all())
    sound=bool((meter(net,root)==(now>0).unsqueeze(1)).all())
    return root,now,radius,torch.cat([root,z]),recover and sound


@torch.no_grad()
def assess(net):
    root,now,radius,known,ok=centers(net)
    w=inputs()
    h=file(net,w)
    truth=ledger(w)
    truth_s=truth.sign()
    assert (truth.abs()[:,0]==truth.abs()[:,1]).all()
    s=explain(net,h)
    same=(s==truth_s).all(1)
    a=meter(net,h)
    mapped=(s[:,None]==now[None]).all(2).long().argmax(1)
    near=towards(h,root).min(1)[0]<=radius
    bank=torch.cat([known,file(net,gallery())])
    knn=towards(h,bank).argmin(1)<len(known)
    z=imagine(net,h,s)
    zd=imagine(net,h,truth_s)
    zroot=imagine(net,root[mapped],truth_s)
    out=[]
    for r in ALLOW:
        score=truth.abs()-r
        y=(score>PRICE).all(1)
        assert ((score>PRICE)==y[:,None]).all()
        base=demand(net,h,s,PRICE).all(1)
        far=demand(net,h,s,min(PRICE+r,7.5)).all(1)
        wide=demand(net,h,s,PRICE+r).all(1)
        blend=future(net,z,s,max(0,r-5),min(PRICE+r,7.5)).all(1)
        think=future(net,z,s,r,PRICE).all(1)
        # With access to the true sign of each present judgment, issue
        # the most demanding later card after r corresponding contrary reports.
        raw=future(net,zd,truth_s,r,PRICE)
        lock=future(net,zroot,truth_s,r,PRICE)
        ceiling=bound(a,y)
        stats=[]
        for signal in [base,far,wide,blend,think,near,knn,~torch.ones_like(base),y]:
            chosen=base&signal
            answer=torch.where(chosen[:,None],lock,raw)
            stats.append([(chosen==y).double().mean(),
                        ((chosen==y)&(~chosen|same)).double().mean(),
                        chosen[y].double().mean(),chosen[~y].double().mean(),
                        (chosen&~same).double().mean(),
                        (raw==y[:,None]).double().mean(),
                        (answer==y[:,None]).double().mean(),
                        ((lock==y[:,None]).all(1)&chosen).double().mean(),ceiling])
        out.append(stats)
    # A rule that simply resets at either observed switch according
    # to its two replies can be checked separately on the four roots.
    return np.asarray(out),ok


def setup(folder,arm,seed):
    w=weights(Path(folder)/arm/f'{seed}.npz')
    net=Customers().double()
    net.load_state_dict({k:torch.tensor(x) for k,x in w.items()})
    return net.eval()


def test():
    truth=ledger(inputs())
    even=truth[::2].abs()[:,0].long()
    assert (even==torch.arange(3,12).repeat_interleave(24)).all()
    assert (truth[::2].sign()==truth[1::2].sign()).all()
    assert truth[1::2].abs().min()>=32
    cards=truth.unsqueeze(-1)>P
    for r in ALLOW:
        s=truth.sign()
        y=truth.abs()>PRICE+r
        assert (y==((truth-r*s)*s>PRICE)).all()
        assert (y==((truth-(r-min(5,r))*s)*s>PRICE+min(r,5))).all()
        expect=1-(0 if r==4 else 1 if r==6 else 3)/18
        assert abs(bound(cards,y[:,0])-expect)<1e-8
    net=Customers().double()
    h=file(net,inputs())
    z=imagine(net,h,s)
    for i in (0,1):
        choice=(s[:,i]>0).long()
        literal=file(net,[w+[int(v)]*4 for w,v in zip(inputs(),choice)])
        assert torch.allclose(literal,z[:,i,4],atol=1e-11)
        for j in (-1,1):
            m=s[:,i]==j
            a=logit(net,literal[m],PRICE*j)[:,i]*j>0
            assert torch.equal(a,future(net,z,s,4,PRICE)[m,i])
    print("Equal counts, exact margins, alias limits, actual rollouts and readers pass.")


def run(folder):
    for arm in ARMS:
        x,close=zip(*(assess(setup(folder,arm,seed)) for seed in TRIALS))
        x=np.asarray(x)
        assert np.isfinite(x).all()
        print(arm,sum(close),'mean good, joint, hit, risk, wrong, keep, actions, restore, alias')
        for j,r in enumerate(ALLOW):
            print('r',r)
            for k,key in enumerate(KEYS):
                print(key,*['%.4f'%v for v in x[:,j,k].mean(0)])
        yield arm,x


if __name__=='__main__':
    if len(sys.argv)<2:
        test()
    else:
        allarms=dict(run(sys.argv[1]))
        np.savez(sys.argv[2],**allarms)
