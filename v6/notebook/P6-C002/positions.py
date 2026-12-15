"""Only change where the earlier judgment is used."""
from resale_test import *
from resale import train as left_train


class Symmetric(Memory):
    def joint(self,u,v,U):
        a=super().joint(u,v,U)
        b=super().joint(v,u,U[:,[0,2,1,3]])
        return (a+b)*.5


def train_role(seed,arm,steps=5200,batch=160):
    if arm=='left':
        return left_train(seed,'wide',steps,batch)
    torch.manual_seed(seed+7301)
    rng=np.random.default_rng(seed)
    m=(Symmetric if 'sym' in arm else Memory)(12,'free_lin')
    opt=torch.optim.AdamW(m.parameters(),lr=.003,weight_decay=.0002)
    for t in range(steps):
        if t==int(.67*steps) or t==int(.92*steps):
            for pg in opt.param_groups:
                pg['lr']*=.3
        x,y,U,b,V,p=lot(rng,batch,'wide')
        a,c=m.h(torch.cat([x[:batch],y[:batch]],0)).chunk(2,dim=0)
        l=m.joint(a,c,U[:batch])
        w=m.h(b[batch:])
        VT=V[:,[0,2,1,3]]
        if 'sym' in arm:
            z=m.joint(l,w,V)
        elif arm=='right':
            z=m.joint(w,l,VT)
        elif arm=='alternate':
            z=m.joint(w,l,VT) if t%2 else m.joint(l,w,V)
        elif arm=='half':
            j=batch//2
            z=m.joint(torch.cat([w[:j],l[j:]]),torch.cat([l[:j],w[j:]]),
                      torch.cat([VT[:j],V[j:]]))
        elif arm=='double':
            # Twice the secondary loss inputs, same rewards.
            x1=m.joint(l,w,V)
            x2=m.joint(w,l,VT)
            z=torch.cat([x1,x2])
            p=torch.cat([p,p[-batch:]])
        elif arm=='late':
            z=m.joint(l,w,V) if t<steps//2 else m.joint(w,l,VT)
        else:
            raise ValueError(arm)
        out=m.read(torch.cat([a,l,z]))
        err=(out-p).square().mean(1)
        e=err.reshape(-1,batch).mean(1)
        risk=e[0]+e[1]+2*e[2:].mean()
        opt.zero_grad(set_to_none=True)
        risk.backward()
        opt.step()
    return m.eval()


@torch.no_grad()
def assess_role(m,seed,n=1024):
    x,y,c,d,q,r,w,blind=exposures(np.random.default_rng(seed+9827),n)
    U=np.tile(TABLES['AND'],(len(x),1))
    l=pair(m,enter(m,x),enter(m,y),U)
    right=pair(m,enter(m,c),enter(m,d),U)
    def cash(a,b):
        return value(price(m,pair(m,a,b,U)),w)
    fresh=enter(m,r)
    new=premiums(m,seed,n)
    new['left']=cash(l,fresh)
    new['right']=cash(fresh,l)
    new['equal']=cash(l,right)
    new['first_repair']=cash(l,enter(m,r[:,::-1].copy()))
    new['second_repair']=cash(enter(m,r[:,::-1].copy()),l)
    new.update(assess(m,seed,2*n))
    return new


if __name__=='__main__':
    import sys
    seed=int(sys.argv[1])
    for k in sys.argv[2:]:
        m=train_role(seed,k)
        out=assess_role(m,seed,320)
        print(k,' '.join(a+' '+str(round(out[a],5)) for a in
            ('left','right','equal','misses','new_gain','raw1','raw2','raw3','new_drift')),flush=True)


@torch.no_grad()
def calibrate(m):
    e=enter(m,np.array([[1.,0.]]))
    sure=enter(m,np.array([[1.,1.]]))
    U=TABLES['AND'][None,:]
    g=pair(m,e,sure,U)
    return np.array([price(m,pair(m,u,v,U))[0,MID] for u,v in [(g,e),(e,g)]])


@torch.no_grad()
def compensate(m,seed,n=1024):
    bids=calibrate(m)
    x,y,c,d,q,r,w,blind=exposures(np.random.default_rng(seed+9827),n)
    U=np.tile(TABLES['AND'],(len(x),1))
    def apply(a,b):
        return pair(m,a,b,U)
    def joined(a,b,rev=False):
        return apply(enter(m,a[:,::-1] if rev else a),enter(m,b[:,::-1] if rev else b))
    def cash(a,b):
        return value(price(m,apply(a,b)),w)
    left,right=bids<.125
    l=joined(x,y,left)
    t=joined(x,y,right)
    out=dict(price_l=bids[0],price_r=bids[1],reverse_l=int(left),reverse_r=int(right),
        fix_l=cash(l,enter(m,r)),fix_r=cash(enter(m,r),t),fix_both=cash(l,joined(c,d,right)))
    # Compare the same new eight-leaf jobs under four conventions.
    rng=np.random.default_rng(seed+25371)
    n=2*n
    start=rng.beta(.61,.61,(n*8,2))
    fees=[np.array([TABLES[g] for g in rng.choice(GATES,n*i)]) for i in (4,2,1)]
    target=start.copy()
    for v in fees:
        target=expected(target[::2],target[1::2],v)
    rows=[]
    for i,j in product([0,1],repeat=2):
        # Root read as left input, then two decisions to reach one of
        # the four nontrivial bottom subtrees. Final inputs are primitives.
        flip=np.array([i^x^y for x in (i,j) for y in (i,j) for _ in range(2)],bool)
        a=start.copy()
        b=a.reshape(n,8,2)
        b[:,flip,:]=b[:,flip,::-1]
        z=enter(m,a)
        for v in fees:
            z=pair(m,z[::2],z[1::2],v)
        err=abs(estimate(m,z)-target).mean()
        out[f'tree{i}{j}']=err
        rows.append(err)
    out['tree_cal']=rows[int(left)*2+int(right)]
    out['tree_best']=min(rows)
    out['tree_other']=rows[3-int(left)*2-int(right)]
    return out
