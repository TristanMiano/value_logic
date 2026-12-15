"""Can secondary inspection prices teach the convention for later use?"""
from memory import *
from memory_test import assess


def lot(rng,n,arm):
    # First product for sale and an independent second one. Each row
    # has exactly one second-stage contract and the same target in each arm.
    x,y,U=inputs(rng,2*n)
    V=contracts(rng,n)
    if 'mix' in arm:
        # A customer brings a position with strongly differing exposures.
        # Keep the observable task at resale the same across arms.
        pick=rng.random(n)<.5
        for u in (x,y):
            a=u[n:]
            a[:]=rng.uniform(.01,.16,(n,2))
            a[:,1]=1-a[:,1]
            a[pick]=a[pick,::-1]
        U[n:]=np.array([0.,.5,.5,1.])
        V[:]=np.array([0.,.5,.5,1.])
    if 'carry' in arm or 'float' in arm:
        # A randomly allocated part of the market asks about resale of
        # the original asset paired with an economically idle second one.
        pick=np.arange(n)<n//2
        if 'carry' in arm:
            U[:n][pick]=TABLES['LEFT']
            U[n:]=TABLES['LEFT']
        else:
            alpha=rng.uniform(.1,.76,(2*n,1))
            alpha[n//2:n]=1.
            U=alpha*U+(1-alpha)*TABLES['LEFT']
    q=expected(x,y,U)
    r=expected(q[:n],q[n:],V)
    return (tensor(message(x)),tensor(message(y)),tensor(U),tensor(message(q)),
            tensor(V),tensor(8*receipts(np.vstack([x[:n],q[:n],r]))))


def train(seed,arm,steps=5000,batch=160):
    d=12 if 'wide' in arm else 2
    torch.manual_seed(seed+7301)
    rng=np.random.default_rng(seed)
    m=Memory(d,'free' if 'bend' in arm else 'free_lin')
    opt=torch.optim.AdamW(m.parameters(),lr=.003,weight_decay=.0002)
    for t in range(steps):
        if t==int(.67*steps) or t==int(.92*steps):
            for pg in opt.param_groups:
                pg['lr']*=.3
        x,y,U,b,V,p=lot(rng,batch,arm)
        # On the right side show a fresh, independent job by its primitive
        # evaluations, or construct that job separately with the same network.
        fresh='even' not in arm and 'blend' not in arm
        bl,b=b.chunk(2,dim=0)
        if 'swap' in arm:
            b=1-b.flip(1)
        if 'alone' in arm or fresh:
            x=x[:batch]
            y=y[:batch]
            U=U[:batch]
        a,c=m.h(torch.cat([x,y],0)).chunk(2,dim=0)
        both=m.joint(a,c,U)
        l=both[:batch]
        risk=0.
        if 'alone' in arm:
            out=m.read(torch.cat([a,l]))
            risk=(out-p[:2*batch]).square().mean()
        else:
            w=m.h(b) if fresh else both[batch:]
            if 'blend' in arm:
                w=torch.cat([m.h(b[:batch//2]),both[batch+batch//2:]],0)
            z=m.joint(m.h(bl) if 'direct' in arm else l,w,V)
            out=m.read(torch.cat([a[:batch],l,z]))
            err=(out-p).square().mean(1).reshape(3,-1).mean(1)
            risk=err[0]+err[1]+2*err[2]
        opt.zero_grad(set_to_none=True)
        risk.backward()
        opt.step()
    return m.eval()


def pilot(seed,arms,steps):
    for name in arms:
        start=time.monotonic()
        m=train(seed,name,steps)
        r=assess(m,seed,640)
        print(seed,name,round(time.monotonic()-start,1),
            ' '.join(k+' '+str(round(r[k],4)) for k in ('misses','seen','new_price',
             'new_gain','raw1','raw2','raw3','flipped1','flipped2','flipped3','lost_short')),flush=True)


if __name__=='__main__':
    import sys
    pilot(int(sys.argv[1]),sys.argv[3:],int(sys.argv[2]))
