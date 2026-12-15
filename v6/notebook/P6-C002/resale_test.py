"""Value of retaining the naming convention in a new contract."""
from resale import *
from office_run import output
from pathlib import Path
from scipy.special import ndtr
import argparse

START,END=867610,867658
ARMS=['wide','wideswap','wideeven','widedirect','wideblend','narrow']
CAP=.10


def value(bid,w):
    # True inspection premium w is settled by a separate party.
    z=np.clip(bid/CAP,0.,1.)
    return (w*z-.5*CAP*z*z).mean()


def drawn(rng,n):
    a=np.stack([rng.uniform(.76,.99,n),rng.uniform(.01,.21,n)],1)
    b=rng.uniform(.83,.995,(n,2))
    return a,b


def exposures(rng,n):
    # Integrate both orientations of each exposure while holding branch
    # magnitudes fixed. A fair independent decision obscures the left names.
    x,y=drawn(rng,n)
    c,d=drawn(rng,n)
    both=lambda x:np.concatenate([x,x[:,::-1]])
    left=lambda x:np.concatenate([both(x),both(x)])
    right=lambda x:np.concatenate([x,x,x[:,::-1],x[:,::-1]])
    x,y,c,d=left(x),left(y),right(c),right(d)
    q=x*y
    r=c*d
    w=receipts(q*r)
    alt=receipts(q[:,::-1]*r)
    return x,y,c,d,q,r,w,.5*(w+alt)


@torch.no_grad()
def premiums(m,seed,n):
    x,y,c,d,q,r,w,blind=exposures(np.random.default_rng(seed+9827),n)
    out=dict(best=value(w,w),blind=value(blind,w),opportunity=value(w,w)-value(blind,w))
    if m is None:
        return out
    U=np.tile(TABLES['AND'],(len(x),1))
    both=lambda a,b:pair(m,a,b,U)
    start=lambda x,y:both(enter(m,x),enter(m,y))
    l=start(x,y)
    right=enter(m,r)
    rev=lambda a:a[:,::-1].copy()
    jobs=dict(mixed=both(l,right),equal=both(l,start(c,d)),
              replace=both(enter(m,q),right),switch=both(l,enter(m,rev(r))),
              lost=both(start(rev(x),rev(y)),right),
              rescue=both(start(rev(x),rev(y)),enter(m,rev(r))))
    # Give a competing reader all current prices on the left asset. It
    # knows both possible price vectors and all payoffs. One noisy panel.
    z=price(m,l)
    other=z.reshape(2,2,n,-1)[:,::-1].reshape(-1,len(TS))
    d=np.linalg.norm(z-other,axis=1)
    def optimal(x):
        a=np.minimum(x/CAP,1.)
        return x*a-.5*CAP*a*a
    weight=optimal(w)-optimal(blind)
    diff=np.mean((price(m,jobs['mixed'])-w)**2)
    out['rms']=np.sqrt(diff)
    out['panel_gap']=d.mean()
    out['ideal_panel']=out['blind']+np.mean(weight*(d>0)[:,None])
    out['label_floor']=.5+.5*max(0.,value(price(m,jobs['mixed']),w)-out['blind'])/out['opportunity']
    for k,s in [('fine',.002),('main',.01),('coarse',.02)]:
        tv=2*ndtr(d/(2*s))-1
        out[k+'_upper']=out['blind']+np.mean(weight*tv[:,None])
        out[k+'_lower']=out['best']-(diff+s*s)/(2*CAP)
        out[k+'_tv']=np.mean(tv)
    for name,state in jobs.items():
        bid=price(m,state)
        out['book_'+name]=value(bid,w)
        out['bid_'+name]=np.mean(abs(bid-w))
    return out


@torch.no_grad()
def other(m,seed,n):
    # Check predictions on fresh non-Boolean secondary transactions
    # without changing the target prices between training arms.
    x,y,U,b,V,p=lot(np.random.default_rng(seed+7371),n,'wide')
    u=m.joint(m.h(x),m.h(y),U)
    a,c=u.chunk(2)
    l,r=b.chunk(2)
    clients=dict(fresh=(a,m.h(r)),swap=(a,m.h(1-r.flip(1))),
                 even=(a,c),direct=(m.h(l),m.h(r)))
    return {'sale_'+k:np.mean(abs(price(m,m.joint(i,j,V))-p[-n:].numpy()/8))
            for k,(i,j) in clients.items()}


def run(folder,seed,steps,verbose):
    file=folder/f'resale{seed}.csv'
    if file.is_file():
        return
    t=time.monotonic()
    rows=[]
    for kind in ARMS:
        m=train(seed,kind,steps)
        r=assess(m,seed)
        r.update(premiums(m,seed,1024))
        r.update(other(m,seed,2048))
        rows.append(dict(seed=seed,arm=kind,**r))
        if verbose:
            print(kind,*(k+'='+str(round(r[k],6)) for k in
                  ('best','blind','book_mixed','book_equal','book_switch','book_replace',
                  'new_gain','new_price','raw3','sale_fresh','sale_even')),flush=True)
    output(file,rows)
    print('finished',seed,round(time.monotonic()-t,1),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=START)
    p.add_argument('--end',type=int,default=END)
    p.add_argument('--steps',type=int,default=5200)
    p.add_argument('--verbose',action='store_true')
    a=p.parse_args()
    a.folder.mkdir(exist_ok=True,parents=True)
    for seed in range(a.start,a.end):
        run(a.folder,seed,a.steps,a.verbose)
