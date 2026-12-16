"""Reconstruct a price-versus-reliability reversal on complete six-position panels."""
from dual_run import (torch,np,sys,Path,SEEDS,SPLIT,fit,F,R,C,D,metrics,match,
                      panel,ci,wilson)
from itertools import product,combinations


def words(tokens):
    # The first named token precedes the second, all other tokens soft.
    out=[]
    for pos in combinations(range(6),len(tokens)):
        for v in product(*tokens):
            for soft in product(range(4),repeat=6-len(tokens)):
                seq=list(soft)
                for j,t in zip(pos,v):
                    seq.insert(j,t)
                out.append(seq)
    return torch.tensor(out)


@torch.no_grad()
def physical(model,w):
    # No hidden state or log-odds inversion in these targets.
    good=(w==C).any(1)^((w==F).any(1))
    u=0
    for t in w.T:
        u=torch.where(t==R,-u,u+(t==2).int()-(t==3).int())
    c=torch.arange(16,dtype=torch.float64)-7.5
    price=1/(1+torch.pow(2.,u[:,None].double()-c[None,:]))
    advantage=good[:,None].double()-price
    y=model.survey(model.receive(w)[:,-1])
    wrong=y!=good[:,None]
    costs=wrong*advantage.abs()
    failed=wrong.any(1)
    gross=costs.mean(1)
    return [wrong.double().mean(),gross.mean(),1-failed.double().mean(),
            (wrong.all(1)).double().mean(),gross[failed].mean(),
            costs.max(1).values.mean(),wrong.sum(1).double().mean()]


def run(folder,i):
    cert=words([[C,D],[F,R]])
    soft=words([])
    mixed=torch.cat([words([[F],[R]]),words([[R],[F]])])
    assert (len(cert),len(soft),len(mixed))==(15360,4096,7680)
    root=Path(folder)/'full'
    root.mkdir(exist_ok=True)
    for seed in list(SEEDS)[i::6]:
        path=root/f'{seed}.npz'
        if path.exists():
            continue
        with np.load(Path(folder)/'separate'/f'{seed}.npz') as a:
            trace=a['arr_0']
        sample=panel(seed)[0][8]
        rows=[]
        for k,(step,model) in enumerate(fit(seed,SPLIT)):
            with torch.no_grad():
                before=metrics(model,sample,SPLIT)
                assert np.max(abs(before-trace[k,8]))<1e-6
                p=physical(model,cert)
                sub=metrics(model,cert,SPLIT)
                assert np.allclose([p[0],100*p[1],p[2]],sub[:3],atol=1e-5)
                n=metrics(model,soft,SPLIT)
                u=metrics(model,mixed,SPLIT)
                # Two existing action schedules for every soft word.
                h=model.receive(soft)[:,-1]
                w=torch.cat([soft,torch.full((len(soft),1),F)],1)
                code=(model.survey(h).sum(1)-model.survey(model.receive(w)[:,-1]).sum(1))/2
                truth=((soft==0).int()-(soft==1).int()).sum(1)
                prob=lambda b:1/(1+torch.pow(2.,-b.double()))
                err=(prob(code)-prob(truth)).abs().mean()
                rows.append(np.r_[np.array([float(x) for x in p]),n[:3],u[:3],float(err)])
        tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,table=np.stack(rows))
        tmp.replace(path)
        print(seed,flush=True)


def report(folder):
    xx=[]
    for s in SEEDS:
        with np.load(Path(folder)/'full'/f'{s}.npz') as a:
            xx.append(a['table'])
    t=np.stack(xx)
    from fractions import Fraction
    from math import comb
    w=lambda b:1/(1+Fraction(2)**(-b))
    err=sum(comb(6,i)*comb(6,j)*abs(w(i+j-6)-w(i-3)) for i,j in product(range(7),repeat=2))/4096
    print('optimal if answers correct',err,float(err))
    for i in range(4):
        print('means',i,t[:,i].mean(0).round(7))
        advantage=float(err)-(1-t[:,i,9])-t[:,i,-1]
        print('lower advantage',ci(advantage,digits=6),wilson(advantage>0))
    changes=t[:,1]-t[:,3]
    a,b=changes[:,1],changes[:,2]
    for k in range(14):
        print('400 minus end',k,ci(changes[:,k],digits=6),int((changes[:,k]>0).sum()))
    print('both probability and mixed regret improve while full certificate falls',
          wilson((changes[:,-1]>0)&(changes[:,11]>0)&(b>0)))
    print('cost improves, completeness falls',wilson((a>0)&(b>0)))
    print('threshold',a.mean()/b.mean())
    for price in [0,.10,.20,.25,.50,1]:
        print('extra cost',price,ci(a-price*b,digits=6),wilson(a>price*b))


if __name__=='__main__':
    if len(sys.argv)>2:
        run(sys.argv[1],int(sys.argv[2]))
    else:
        report(sys.argv[1])
