"""Which evidence survives? Usage python echo.py DEST [jobs]. See echo_plan.md."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t
import torch
from learner import X, N, trial


J = 512
GROUP = 8
WIDTHS = [6,32,64]
CLOCK = [0,1,4,16,32,64,128,256,512,1024,2048]
APPEAL = [32,512,2048]
AGAIN = [0,1,4,16]
MET = ('loss peer_loss cold_loss peer_diverge history_diverge cold_diverge '
       'surplus pay flee cheap first second signed_bid mean_abs_bid '
       'first_len second_len').split()
REV = 'old rival cold advantage interaction'.split()


def design(k):
    rng = np.random.default_rng([140103,k,0])
    perm = rng.permutation(N)
    a,b = perm[:2]
    success = np.zeros(N)
    success[perm[:128]] = 1
    return [a,b], success


def streams(k,part,steps,balanced):
    a,b = design(k)[0]
    rng = np.random.default_rng([140103,k,part])
    if balanced:
        x = rng.integers(0,N,(2,steps,32))
        x[:,:,:8] = a
        x[:,:,8:16] = b
    else:
        x = rng.integers(0,N,(2,steps,32))
    return x[[0,0,1,0]]  # A, mirrored B, peer A, no prior


def params(k,w):
    rng = np.random.default_rng([140103,k,10,w])
    arr = []
    for fan,out in [(8,w),(w,w),(w,1)]:
        r = fan**(-.5) if out!=1 else 0.
        arr += [rng.uniform(-r,r,(2,fan,out))[[0,0,1,0]],
                rng.uniform(-r,r,(2,1,out))[[0,0,1,0]]]
    return arr


def apply(net,x):
    a,b,c,d,e,f = net
    h = torch.relu(torch.bmm(x,a)+b)
    z = torch.relu(torch.bmm(h,c)+d)
    return (torch.bmm(z,e)+f).squeeze(2),h,z


def train(net,idx,val,snapshots,evaluate):
    # idx [group,branches,time,batch], val [group,branches,N]
    opt = torch.optim.Adam(net,lr=.01)
    size = len(idx)*idx.shape[1]
    y = np.take_along_axis(val[:,:,None,:],idx,axis=-1)
    yy = torch.tensor(y.reshape(size,-1,32),dtype=torch.float32)
    xx = X[torch.from_numpy(idx.reshape(size,-1,32))]
    got = []
    for i in range(idx.shape[2]+1):
        if i in snapshots:
            with torch.no_grad():
                got.append(evaluate(i,net))
        if i==idx.shape[2]:
            break
        opt.zero_grad(set_to_none=True)
        b = apply(net,xx[:,i])[0]
        (b-yy[:,i]).square().mean(1).sum().backward()
        opt.step()
    return got


def read(net,items):
    g = len(items)
    b,h,z = apply(net,X[None].expand(g*4,-1,-1))
    b = b.numpy().reshape(g,4,N).astype(float).clip(0.,1.)
    levels = []
    for m in h,z:
        lens = torch.linalg.vector_norm(m,dim=-1)
        levels.append(lens.numpy().reshape(g,4,N).astype(float))
    return b,*levels


def amount(x,items):
    # For histories A and B respectively report signed gaps in favor of prior item
    y = np.take_along_axis(x[:,:2],items[:,None,:],axis=-1)
    return (y[:,:,0]-y[:,:,1])*np.array([1.,-1.])


def guess(y):
    return ((np.sign(y)+1.)/2).mean(1)


def stats(net,items,law):
    b,l1,l2 = read(net,items)
    losses = (b-law).var(axis=-1,ddof=1)/2
    scale = (np.arange(N)*2-N+1)/(N*(N-1))
    div = np.sort(b[:,1:]-b[:,:1],axis=-1)@scale
    v = amount(b,items)
    h,z = amount(l1,items),amount(l2,items)
    pay = (v>.05).mean(1)
    flee = (v<-.05).mean(1)
    return np.stack([losses[:,:2].mean(1),losses[:,2],losses[:,3],
                    div[:,1],div[:,0],div[:,2],
                    pay-flee,pay,flee,guess(v),guess(h),guess(z),v.mean(1),
                    np.abs(v).mean(1),h.mean(1),z.mean(1)],axis=1)


def reversal(net,items,idx,early):
    # [A,B,A,B,cold,cold] on [A,B,B,A,A,B]
    g = len(items)
    def copy_layers(m):
        v = m.detach().reshape(g,4,*m.shape[1:])[:,[0,1,0,1,3,3]]
        return torch.nn.Parameter(v.clone().reshape(-1,*m.shape[1:]))
    m = [copy_layers(x) for x in net]
    sign = np.array([1,-1,-1,1,1,-1])
    def evaluate(i,m):
        x = X[torch.tensor(items)].repeat_interleave(6,dim=0)
        f = apply(m,x)[0].numpy().astype(float).clip(0.,1.).reshape(g,6,2)
        delta = (f[:,:,0]-f[:,:,1])*sign
        L = ((delta-1)**2)/4
        a,b = L[:,:2].mean(axis=1),L[:,2:4].mean(axis=1)
        c = L[:,4:].mean(axis=1)
        return np.stack([a,b,c,b-a],axis=1)
    # The cold control has the same initial state and stream, paired both ways.
    with torch.enable_grad():
        rows = train(m,idx[:,[0]*6],early[:,[0,1,1,0,0,1]],AGAIN,evaluate)
    y = np.stack(rows,axis=1)
    return np.concatenate((y,y[:,:,-1:]-y[:,:1,-1:]),axis=2)


def run(job):
    first,w = job
    keys = list(range(first,first+GROUP))
    items,success = map(np.stack,zip(*[design(i) for i in keys]))
    early = (np.arange(N)==items[:,[0,1,0,0],None]).astype(float)
    later = np.broadcast_to(success[:,None,:],early.shape)
    net = [torch.nn.Parameter(torch.tensor(np.concatenate(s),dtype=torch.float32))
           for s in zip(*(params(k,w) for k in keys))]
    untrained = [p.detach().clone() for p in net]
    draw = lambda *a:np.stack([streams(k,*a) for k in keys])
    train(net,draw(1,256,True),early,[],None)
    with torch.no_grad():
        for p,u in zip(net,untrained):
            p[3::4] = u[3::4]
    review = []
    def evaluate(i,net):
        if i in APPEAL:
            review.append(reversal(net,items,draw(20+i,16,True),early))
        return stats(net,items,later)
    y = train(net,draw(2,2048,False),later,CLOCK,evaluate)
    return np.stack(y,axis=1),np.stack(review,axis=1)


def tests(x,r):
    def g(time,metric,w=32):
        return x[:,WIDTHS.index(w),CLOCK.index(time),MET.index(metric)]
    d = lambda time,w=32: g(time,'peer_diverge',w)
    a = lambda metric:g(2048,metric)
    return [
        ('first',g(0,'surplus'),.90,None),
        ('learn',g(512,'loss',6)-g(512,'loss'),.025,None),
        ('separate',d(128)-d(0),.03,None),
        ('width 32',d(512)-d(512,6),.005,None),
        ('width 64',d(512)-d(512,64),.015,None),
        ('rejoin',d(128,64)-d(2048,64),.03,None),
        ('mastery',-g(2048,'loss',64),-.005,None),
        ('indifferent',a('surplus'),0.,.06),
        ('recall',a('second'),.60,None),
        ('beyond bid',a('second')-a('cheap'),.05,None),
        ('earlier',a('first'),.55,None),
        ('relearn',r[:,1,-1,2,REV.index('advantage')],.02,None)]


def save(dest,x,r):
    assert np.isfinite(x).all() and np.isfinite(r).all()
    dest.mkdir(exist_ok=True,parents=True)
    u = x.mean(axis=0)
    trial.write(dest/'period.csv',['width','step',*MET],
        [[w,k,*u[i,j]] for i,w in enumerate(WIDTHS) for j,k in enumerate(CLOCK)])
    h = r.mean(axis=0)
    trial.write(dest/'return.csv',['width','period','step',*REV],
        [[w,k,l,*h[i,j,m]] for i,w in enumerate(WIDTHS)
         for j,k in enumerate(APPEAL) for m,l in enumerate(AGAIN)])
    rows = []
    T = tests(x,r)
    for name,y,b,tol in T:
        mu = y.mean()
        span = t.isf(.025/len(T),J-1)*y.std(ddof=1)/np.sqrt(J)
        ok = mu-span>b if tol is None else abs(mu-b)+span<tol
        rows.append([name,mu,mu-span,mu+span,b,tol,int(ok)])
        print(name,*[round(v,5) for v in [mu,mu-span,mu+span]],int(ok))
    trial.write(dest/'tests.csv','name mean lower upper margin tolerance pass'.split(),rows)
    trial.write(dest/'units.csv',['history']+[name for name,*_ in T],
                [[i,*[a[i] for _,a,_,_ in T]] for i in range(J)])


def main(dest,jobs):
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        p = pool.map(run,[(i,w) for i in range(0,J,GROUP) for w in WIDTHS])
        allx,allr = zip(*p)
    def stack(rows):
        return np.concatenate([np.stack(rows[i:i+len(WIDTHS)],axis=1)
                for i in range(0,len(rows),len(WIDTHS))])
    save(dest,stack(allx),stack(allr))


if __name__=='__main__':
    main(Path(sys.argv[1]),int(sys.argv[2]))
