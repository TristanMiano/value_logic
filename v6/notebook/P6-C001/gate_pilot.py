"""Explore exposure, reuse and repair on development worlds."""
import numpy as np
from gate import rng, ball, MIX, matrix, train, Job


def blind(job,n=1024,source=101,radius=.9):
    g=rng(job.seed,source)
    theta=g.uniform(0,2*np.pi,(3,n,1))
    p=(np.concatenate([np.cos(theta),np.sin(theta)],axis=-1)@MIX)*radius
    z=p@matrix(job.seed).T
    fair=(z@job.orient).prod(axis=0).mean(1)
    assert np.max(abs(fair-(-1 if job.twin else 1)*p.prod(axis=0).mean(1)))<1.e-11
    return *z,fair


def quote_map(f,n=1024):
    x=ball(rng(f.job.seed,88),n)
    q=f.quotes(f.earlier(x))
    t=np.linalg.lstsq(np.column_stack([q,np.ones(n)]),x,rcond=1.e-6)[0]
    return lambda h: f.quotes(h)@t[:-1]+t[-1]


def diagnostics(f,n=1024):
    g=rng(f.job.seed,89)
    u,v=ball(g,n),ball(g,n)
    p,q=u@f.job.orient,v@f.job.orient
    early=f.earlier(u)
    pair=f.combine(early,f.earlier(v))
    natural=f.earlier((p*q)@f.job.orient.T)
    rmse=lambda z: np.mean(z*z)**.5
    scores=f.job.factors.T*.25
    repair=quote_map(f)
    out=[rmse(f.quotes(early)-p@scores),rmse(f.quotes(pair)-(p*q)@scores),
         rmse(pair-natural)/rmse(early),rmse(repair(pair)@f.job.orient-p*q)]
    x,y,z,a=blind(f.job,n)
    h=f.combine(f.earlier(x),f.earlier(y))
    true=(x@f.job.orient)*(y@f.job.orient)@f.job.orient.T
    for e in (h,f.earlier(repair(h)),f.earlier(true)):
        pred=f.quotes(f.combine(e,f.earlier(z)))[:,0]
        out.extend([rmse(pred-a),np.mean(pred*a>0),abs(a[pred*a<0]).sum()/abs(a).sum()])
    return out


def main():
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--kinds",nargs="+",default=["basic","streak","count","tied","named"])
    p.add_argument("--dim",type=int,default=4)
    p.add_argument("--n",type=int,default=1)
    p.add_argument("--batch",type=int,default=96)
    p.add_argument("--steps",type=int,default=4096)
    p.add_argument("--peak",type=float,default=.006)
    p.add_argument("--encoder",type=int,nargs="*",default=[32])
    p.add_argument("--joiner",type=int,nargs="*",default=[64])
    p.add_argument("--reader",type=int,nargs="*",default=[24])
    p.add_argument("--activation",default="silu")
    args=p.parse_args()
    jobs=[Job(i,kind,t) for kind in args.kinds for i in range(501,501+args.n)
          for t in (False,True)]
    print("primitive pairs misalignment repair_error | original, repaired, oracle: price_RMS accuracy lost",flush=True)
    for step,models in train(jobs,dim=args.dim,encoder=args.encoder,joiner=args.joiner,
                             reader=args.reader,activation=args.activation,batch=args.batch,
                             steps=args.steps,peak=args.peak,keep=(args.steps//2,)):
        for kind in args.kinds:
            stats=[diagnostics(f) for f in models if f.job.kind==kind]
            vals=np.mean(stats,0)
            print(step,kind,*[format(x,".4f") for x in vals],flush=True)


if __name__=="__main__":
    main()
