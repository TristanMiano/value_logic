from certain import *
from dual_panel import panel as finite

SEQUENCES=[(),(F,),(R,),(F,F),(R,R),(F,R),(R,F),(F,R,F),(R,F,R),(F,R,F,R)]
SMALL=['ordinary','one','same','mixed','three']


def panel(seed,n=512):
    g=torch.Generator().manual_seed(91001+seed)
    w=torch.randint(4,(n,7),generator=g)
    mark=torch.randint(3,(n,),generator=g)
    sign=torch.randint(2,(n,),generator=g)
    out=[]
    for ids in SEQUENCES:
        v=w.repeat(2,1)
        v[torch.arange(2*n),mark.repeat(2)]=torch.cat((6+sign,8+sign))
        for p,t in zip((3,5,4,6),ids):
            v[:,p]=t
        out.append(v)
    small=finite(seed,n)[0][:5]
    return out,small


def cost(z,b,u):
    score=b+u
    y=score[:,None]>P
    rev=(np.log(2)*b.double()).sigmoid()[:,None]-(np.log(2)*(P-u[:,None]).double()).sigmoid()
    return 100*rev.abs()*(z!=y)


def sweep(net,w,arm):
    b,u=markov(w)
    z=net.sweep(net.receive(w)[:,-1])
    a=z[:,0]
    y=b[:,None]+u[:,None]>P
    c=b[:,None]+(-1 if diverse(arm) else 1)*u[:,None]>P
    yes=(a==y).all(1)
    return a,y,z,b,u,yes,yes&(z[:,1]==c).all(1)


@torch.no_grad()
def evaluate(net,data,arm):
    big,small=data
    scores,rights=[],[]
    for i,(w,ids) in enumerate(zip(big,SEQUENCES)):
        a,y,z,b,u,yes,both=sweep(net,w,arm)
        if i==0:
            base=z
            signs=(z[:,0,8]==z[:,1,8])
        cross=(ids.count(R)+ids.count(F))%2
        via=base[:,cross]
        if ids.count(F)%2:
            via=~via.flip(1)
        values=[(a!=y).float().mean(1),yes,cost(a,b,u).mean(1),both,
                (via==y).all(1),cost(via,b,u).mean(1),(a==via).all(1),a[:,8]==y[:,8]]
        scores.append(torch.stack(values,1).float().reshape(2,-1,len(values)).mean(1))
        rights.append(yes.reshape(2,-1))
    ok=torch.stack(rights,2)
    both=(ok[0]&ok[1])
    match=torch.stack([(signs[:len(both)]&~signs[len(both):]),both[:,1:3].all(1),
                    both[:,3:5].all(1),both[:,5:7].all(1),both[:,7:9].all(1),both.all(1)],1)
    soft=[]
    for w in small:
        a,y,z,b,u,yes,bc=sweep(net,w,arm)
        soft.append([float(yes.float().mean()),float(cost(a,b,u).mean()),float(bc.float().mean())])
    return torch.stack(scores).numpy(),match.float().mean(0).numpy(),np.asarray(soft)


def check():
    big,small=panel(9)
    for w,ids in zip(big,SEQUENCES):
        b,u=markov(w)
        b0,u0=markov(big[0])
        first=b+u
        other=b0+(-1)**len(ids)*u0
        ref=(-1)**ids.count(F)*other
        assert torch.equal(first[:,None]>P,ref[:,None]>P)
        a,c=(first[:,None]>P).chunk(2)
        assert (a==a[:,0:1]).all() and (c==c[:,0:1]).all()
        assert ((a==c)==(len(ids)%2==0)).all()
        assert (cost(first[:,None]>P,b,u)==0).all()
    assert all(np.isfinite(v).all() for v in evaluate(Customers(),(big,small),'one'))
    print('Two-customer recovery, control prices and reversal order checks passed.')


if __name__=='__main__':
    check()
