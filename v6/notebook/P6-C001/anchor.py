"""Use old variations to choose a metric. Revert on unpriced contrasts."""
from axes import (centered,within,stats,np,csv,os,partition,train_cases,outputs,
                  rng,GROUP,LEFT,game,CHANGES,CHILD,DRAW)
from game_train import initial
from game_run import ROT

def choose(gap):
    return (np.sign(gap)+1.)/2

def anchored(x,s,old,train,i,j,g):
    l=centered(x[old])
    t=centered(s[old])
    p=x.shape[1]
    W=within(x[train],GROUP[train])
    Z=within(x[train],LEFT[train]+20*(~game.continuing[train]))
    h=np.vstack((l/np.sqrt(len(l)),W/np.sqrt(2*len(W)),Z/np.sqrt(2*len(Z))))
    y=np.r_[t/np.sqrt(len(l)),np.zeros(len(W)+len(Z))]
    d=x[i]-x[j]
    def solve(A):
        m=h@A
        a=d@A
        u,b,V=np.linalg.svd(m,full_matrices=False)
        use=b>1.e-8*b[0]
        res=a-(a@V[use].T)@V[use]
        err=np.linalg.norm(res,axis=1)/np.maximum(np.linalg.norm(a,axis=1),1.e-12)
        inside=err<1.e-6
        sol=V[use].T@((u[:,use].T@y)/b[use])
        prediction=np.where(inside,a@sol,s[i]-s[j])
        return inside,prediction,use.sum()
    inside,pred,r=solve(np.eye(p))
    U,_=np.linalg.qr(g.normal(size=(p,p)))
    V,_=np.linalg.qr(g.normal(size=(p,p)))
    A=(U*np.geomspace(.1,10.,p))@V.T
    covered,other,z=solve(A)
    return dict(fair=choose(pred).mean(),covered=inside.mean(),rank=r,
                change=(choose(pred)!=choose(other)).mean(),
                span_change=(inside!=covered).mean(),rank_change=int(r!=z),
                diff=abs(pred-other).max())

def run(seed):
    train,held=partition(seed)
    _,models=next(train_cases(seed,["cells","score"]))
    net=models[0]
    first,last,z=outputs(net,"cells")
    s=z[:,0]
    fixed=outputs([w[0] for w in initial(seed,["cells","score"])],"cells")[0]
    old=train&game.continuing&(LEFT==2)
    use=held&CHANGES
    i,j=np.array([a[np.argsort(-d)] for a,d in zip(CHILD[use],DRAW[use])]).T
    assert np.all(game.Y[i,1]>game.Y[j,1])
    rotated=s[ROT[use]].mean(axis=2)
    out=dict(seed=seed,n=len(i),native=choose(s[i]-s[j]).mean(),
             rotation=choose(np.sum(rotated*(2*DRAW[use]-1),axis=1)).mean())
    g=rng(seed,1551)
    for k,x in (("first",first),("last",last),("fixed",fixed)):
        for key,v in anchored(x,s,old,train,i,j,g).items():
            out[k+"_"+key]=v
        if k=="fixed":
            continue
        values=stats(x,s,train,use,g,net,1 if k=="first" else 2)
        out.update({k+"_"+key:v for key,v in values.items()
                    if key in ("plain","flip","unit","same","changed","best","worst")})
    return out

def summary(rows):
    from scipy.stats import t
    a={k:np.array([float(row[k]) for row in rows]) for k in rows[0]}
    for k,x in a.items():
        if k!="seed":
            print(k,*np.round([x.mean(),x.std(ddof=1),x.max()],6))
    pairs=[("first_plain","first_changed"),("first_fair","native"),
           ("first_fair","fixed_fair"),("first_fair","last_fair")]
    for j,k in pairs+[("first_fair","first_plain"),("first_fair","rotation"),
                       ("first_fair","first_changed")]:
        x=a[j]-a[k]
        m=4 if (j,k) in pairs else 1
        sig=x.std(ddof=1)
        step=sig/np.sqrt(len(x))
        delta=t.ppf(1-.05/(2*m),len(x)-1)*step
        print(j,k,*np.round([x.mean(),sig,x.mean()-delta,x.mean()+delta],6),
              format(min(1.,2*m*t.sf(abs(x.mean()/step),len(x)-1)),".3g") if sig else "zero SD")

if __name__=="__main__":
    import argparse
    from multiprocessing import Pool
    p=argparse.ArgumentParser()
    p.add_argument("output")
    p.add_argument("--first",type=int,default=101101)
    p.add_argument("--n",type=int,default=96)
    p.add_argument("--workers",type=int,default=4)
    args=p.parse_args()
    if os.path.exists(args.output):
        rows=list(csv.DictReader(open(args.output)))
    else:
        with Pool(args.workers) as pool:
            rows=list(pool.imap(run,range(args.first,args.first+args.n)))
        with open(args.output,"x",newline="") as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    summary(rows)
