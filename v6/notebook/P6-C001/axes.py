"""Re-express the very same value function in different units before probing."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np
import csv
from game_train import partition,train_cases,outputs,rng,GROUP,LEFT
from game_prices import game,CHANGES,CHILD,DRAW

def centered(a):
    return a-a.mean(axis=0)

def within(x,k):
    y=x.copy()
    for i in np.unique(k):
        y[k==i]=centered(y[k==i])
    return y

def stats(x,s,train,test,g,model,which):
    use=train&game.continuing&(LEFT==2)
    X=centered(x[use])
    t=centered(s[use])
    n,p=X.shape
    C=X.T@X/n
    v=X.T@t/n
    i,j=CHILD[test].T
    D=(x[i]-x[j])*(DRAW[test,0]-DRAW[test,1])[:,None]
    def decide(w):
        return np.mean(np.sign(D@w)+1,axis=0)/2
    def ridge(a):
        P=C.diagonal()*(a**2)
        lam=.01*P.mean()/(a**2)
        return np.linalg.solve(C+np.diag(lam),v)
    def norm(x):
        a=np.sqrt(np.maximum(0.,np.diag(x)))
        return np.divide(1.,a,out=np.ones_like(a),where=a>1.e-10)
    sigma=norm(C)
    normalized=ridge(sigma)
    direct=ridge(np.ones(p))
    W=within(x[train],GROUP[train])
    Z=within(x[train],LEFT[train]+20*(~game.continuing[train]))
    change=g.uniform(-1.,1.,size=(32,p))
    scaled=10.**change
    original=x@model[2*which]+model[2*which+1]
    nextlayer=(x*scaled[0])@(model[2*which]/scaled[0,:,None])+model[2*which+1]
    assert abs(original-nextlayer).max()<1.e-9
    assert np.allclose(decide(ridge(norm(C*scaled[0,None,:]*scaled[0,:,None])*scaled[0])),
                       decide(normalized),atol=1.e-6)
    # All variables inactive in the earlier reading get zero coefficient
    # even if later evaluations activate them.
    slope=D*v
    envelope=((slope.min(1)<-1.e-10)&(slope.max(1)>1.e-10)).mean()
    scores=np.stack([D@ridge(a) for a in scaled],axis=1)
    win=(np.sign(scores)+1.)/2
    out=dict(plain=decide(direct),unit=decide(normalized),flip=envelope,
             changed=win.mean(),same=np.mean(np.sign(D@direct)[:,None]==np.sign(scores)),
             best=win.mean(0).max(),worst=win.mean(0).min())
    for tag,M in (("rotation",W),("time",Z),("both",np.vstack((Z,W)))):
        A=M.T@M/len(M)
        for mult in (.01,.1,1.,10.):
            b=np.linalg.pinv(C+mult*A,rcond=1.e-10,hermitian=True)@v
            out[tag+str(mult)]=decide(b)
    return out

def run(seed):
    train,held=partition(seed)
    _,mods=next(train_cases(seed,["cells"]))
    model=mods[0]
    a,h,z=outputs(model,"cells")
    g=rng(seed,684)
    res={"seed":seed}
    for j,(name,x) in enumerate((("first",a),("last",h)),1):
        r=stats(x,z[:,0],train,held&CHANGES,g,model,j)
        res.update({name+"_"+k:float(v) for k,v in r.items()})
    return res

def report(rows):
    a={k:np.array([float(r[k]) for r in rows]) for k in rows[0] if k!="seed"}
    for k,x in a.items():
        print(k,round(x.mean(),4),round(x.std(ddof=1),4))

if __name__=="__main__":
    import argparse
    from multiprocessing import Pool
    cli=argparse.ArgumentParser()
    cli.add_argument("file")
    cli.add_argument("--first",type=int,default=82101)
    cli.add_argument("--n",type=int,default=80)
    cli.add_argument("--workers",type=int,default=4)
    config=cli.parse_args()
    if os.path.exists(config.file):
        report(list(csv.DictReader(open(config.file))))
    else:
        with Pool(config.workers) as pool:
            rows=list(pool.imap(run,range(config.first,config.first+config.n)))
        with open(config.file,"x",newline="") as f:
            out=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
            out.writeheader()
            out.writerows(rows)
        report(rows)
