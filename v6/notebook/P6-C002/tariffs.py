"""Which inspection questions should be asked before a sale?"""
from resale_test import *
from office_summary import interval,load
from scipy.special import logit

BEGIN,STOP=651901,651937
SIGMAS={'fine':.002,'main':.01,'coarse':.02}


def delayed(a,w,s):
    # Uniform [0,CAP] charge, add noise to the quoted threshold before clipping.
    lo=-a/s
    hi=(CAP-a)/s
    phi=lambda u:np.exp(-.5*u*u)/np.sqrt(2*np.pi)
    p=ndtr(hi)-ndtr(lo)
    moment=phi(lo)-phi(hi)
    first=a*p+s*moment+CAP*ndtr(-hi)
    second=(a*a+s*s)*p+2*a*s*moment+s*s*(lo*phi(lo)-hi*phi(hi))+CAP**2*ndtr(-hi)
    return (w*first-.5*second).mean()/CAP


def best(b):
    z=np.clip(b,0,CAP)
    return z*(b-.5*z)/CAP


def old_oracle(d,w,other,s,B=64):
    # True and counterfactual first-panel means are supplied to this customer.
    # Give it the bin of its posterior, then bound the value of extra digits.
    t=d[:,None]/s
    cuts=logit(np.arange(1,B,dtype=float)/B)
    at=cuts[None,:]/np.where(t>0,t,1)
    at[t[:,0]==0,:]=np.where(cuts<0,-np.inf,np.inf)
    p=lambda a:np.diff(ndtr(a),axis=1,prepend=0.,append=1.)
    p1,p0=p(at-t/2),p(at+t/2)
    joint=(p1+p0)*.5
    u=np.divide(p1,p0+p1,out=np.zeros_like(p1),where=joint>0)
    total=0
    for i in range(w.shape[1]):
        total+=np.sum(joint*best(other[:,i,None]+u*(w-other)[:,i,None]))
    bot=total/w.size
    return bot,bot+np.mean((w-other)**2)/(8*CAP*B**2)


@torch.no_grad()
def quote(model,seed,n=1024):
    x,y,_,__,q,r,w,blind=exposures(np.random.default_rng(seed+9827),n)
    U=np.tile(TABLES['AND'],(len(x),1))
    v=pair(model,enter(model,x),enter(model,y),U)
    swap=lambda a:a.reshape(2,2,n,-1)[:,::-1].reshape(a.shape)
    z=price(model,v)
    dist=np.linalg.norm(z-swap(z),axis=1)
    b=price(model,pair(model,v,enter(model,r),U))
    tests=probes(model,v)
    a=tests['two']
    out={'opt':value(w,w),'blind':value(blind,w),'late':value(b,w),
         'marked':value(receipts(a*r),w),'single':value(receipts(tests['one']*r),w),
         'bias':np.mean((a-q)**2),'distance':np.mean(dist)}
    alt=swap(w)
    assert np.max(abs(alt-receipts(q[:,::-1]*r)))<1e-12
    rng=np.random.default_rng(seed+198231)
    noise=rng.standard_normal((4,*q.shape))
    errors=np.concatenate([noise,-noise])
    def issue(signals,sd):
        Q=np.clip(signals[None,:,:]+errors*sd,0.,1.)
        return value(receipts((Q*r).reshape(-1,2)).reshape(len(Q),len(q),-1),w)
    for key,s in SIGMAS.items():
        lo,hi=old_oracle(dist,w,alt,s)
        upper=out['blind']+np.mean((best(w)-best(blind))*(2*ndtr(dist/(2*s))-1)[:,None])
        assert lo<=upper+1e-10 and lo>=out['blind']-1e-10
        vals=dict(upper=upper,lo=lo,hi=hi,late=delayed(b,w,s),
                  two=issue(tests['one'],4*s),four=issue(a,4*s/np.sqrt(2)),
                  packed=issue(a,4*s/np.sqrt(8)),ideal=issue(q,4*s/np.sqrt(8)),
                  guarantee=out['opt']-np.mean(((a-q)**2+2*s*s)*r*r)/(.4))
        for k,vv in vals.items():
            out[key+'_'+k]=vv
    return out


def report(folder):
    rows=[]
    for j in range(BEGIN,STOP):
        rows+=load(folder/f'quote{j}.csv')
    assert [v['seed'] for v in rows]==list(range(BEGIN,STOP))
    output(Path('tariffs.csv'),rows)
    x={k:np.array([r[k] for r in rows]) for k in rows[0] if k not in ('seed','arm')}
    for k,v in x.items():
        print(k,*np.round([v.mean(),v.min(),v.max()],8))
    tests=[
        ('old','main_packed','main_upper',.001),
        ('less','main_four','main_hi',.001),
        ('competitive','main_packed','main_late',-.001),
        ('exact','main_ideal','main_late',.0001),
        ('coarse','coarse_packed','coarse_upper',.002)]
    for name,a,b,cut in tests:
        v=x[a]-x[b]
        m,l,h=interval(v,len(tests))
        print(name,*np.round([m,l,h],8),sum(v>cut),'PASS' if l>cut else 'MISS')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=BEGIN)
    p.add_argument('--end',type=int,default=STOP)
    p.add_argument('--report',action='store_true')
    args=p.parse_args()
    args.folder.mkdir(exist_ok=True,parents=True)
    if args.report:
        report(args.folder)
    else:
        for j in range(args.start,args.end):
            f=args.folder/f'quote{j}.csv'
            if f.exists():
                continue
            data=quote(train(j,'wide',5200),j)
            output(f,[dict(seed=j,arm='wide',**data)])
            print('finished',j,flush=True)
