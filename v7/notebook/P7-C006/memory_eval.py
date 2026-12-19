"""Learn which price to revise in two populations with identical opening bids."""
from memory import (np, fit, draw, forward, rescale, apportion, advantage, step, delta,
                    linear, develop)
from support import cka, Path, table
import sys
import csv
from concurrent.futures import ProcessPoolExecutor

RULE=np.array([[1.,-1.],[-1.,1.]])   # +1 = the old valuation will remain correct
ANN=np.array([[1.,1.],[1.,-1.],[-1.,1.],[-1.,-1.]])
RATE=np.float64(.6)


def held(rng,rot,k=256,m=12,n=48):
    announce=np.repeat(ANN,m,axis=0)
    x,p,eps,u,q=apportion(rng,rot,k,n,len(announce))
    y=(p*announce[:,None]).sum(-1)+eps
    target=(q*np.where(RULE[:,None]>0,1.,announce)[...,None,:]).sum(-1)
    return x,y,u,q,target


def select_rate(rng,rot,base,k):
    x,y,u,q,t=held(rng,rot,k=k,m=24)
    bank=np.r_[0,np.geomspace(.025,4,51),RATE]
    v=forward(u,step(base,delta(x,y,base),bank[:,None]))[0]
    return bank[np.argmax(advantage(v[:,None],t,True),axis=0)]


def gauges(rng,rot,base,scales):
    u,q=draw(rng,(512,),rot)
    f,z=forward(u,base)
    assert np.max(np.abs(forward(u,rescale(base,scales))[0]-f))<1.e-10
    h=z[:128]*scales[:,None,:]
    res=dict(birth_rmse=np.sqrt(((f-q.sum(-1))**2).mean()),
             birth_action=np.mean((f>0)==(q.sum(-1)>0)),geometry=cka(h[0],h[1]))
    # Derivative of the association with each good's value difference.
    H=[]
    for d in q.T:
        g,b=delta(u,f+d,rescale(base,scales))
        H.append((g*g).sum((-1,-2))+(b*b).sum(-1))
    z=np.array(H)
    ratio=np.log(np.diag(z)/np.diag(z[::-1]))
    return dict(**res,ordering=(ratio<0).mean(),log_ratio=ratio.mean())


def test(rng,rot,base,allscale,k=256,m=12):
    # axis 0 runs over conditions. 1 over roles. 2 over lessons. 3 over new offers.
    x,y,u,q,t=held(rng,rot,k=k,m=m)
    groups=['base','rate','moved','permuted','one','eight','thirtytwo','selected']
    last=allscale[:,-1]
    plain=np.ones_like(last)
    permutation=rng.permutation(plain.shape[1])
    shape=np.stack([plain,plain,last,last[:,permutation],*allscale.transpose(1,0,2)])
    rates=np.full(shape.shape[:2],RATE)
    rates[1]=select_rate(rng,rot,base,k)
    opt=np.ones_like(shape)
    opt[2]=last
    ad=rescale(base,shape[:,:,None])
    # Apply the inverse learning multipliers in the transported condition only.
    dg,dh=delta(x,y,base)
    w=(shape/opt)**2
    change=(dg/w[:,:,None,:,None],dh*w[:,:,None])
    adj=step(base,change,rates[...,None])
    f=forward(u,adj)[0]
    assert np.allclose(f[2],f[0])
    # Check directly in physical coordinates, including transport.
    for i in [2,-1]:
        r=[z[i] for z in ad]
        d,b=delta(x,y,r)
        actual=step(r,(d*opt[i,:,None,:,None]**2,b/opt[i,:,None]**2),RATE)
        assert np.max(np.abs(forward(u,actual)[0]-f[i]))<1.e-9
    # Blind oracle uses both possible policies but cannot tell which assignment.
    def tariff(a):return np.clip(a,-4,4)
    def loss(a,b):return np.mean(np.abs(tariff(a)-tariff(b)))/8
    def score(a,b=t):return 1.-np.mean((tariff(a)-b)**2)*.75
    both=slice(-m,None)
    z=q[both]
    gx,gy=draw(rng,(2,64),rot,rigged=True)
    # Repeat the two types of controlled comparison for every post-revision rule.
    quotes=forward(gx[:,None,None,None,:,:],[a[:,:,both] for a in adj])[0]
    out=[]
    bc=forward(u,base)[0]
    for j,g in enumerate(groups):
        a=f[j]
        after=a[:,both]
        coeff=1.5*(after[...,None]*z).mean((-2,-3))
        test=quotes[:,j]>.4
        best=linear(u,base,(change[0][j],change[1][j]),rates[j,:,None])
        out.append(dict(method=g,k=k,rate=rates[j].mean(),
            gain=score(a),blind=score(t.mean(0)),aware=score(t),
            old=score(bc),backwards=score(a[::-1]),doubled=score(after,-z.sum(-1)),
            strict_gain=score(after,t[:,both]),agree=np.mean((a>0)==(t>0)),
            keep=np.trace(coeff)/2,change=np.trace(coeff[::-1])/2,
            pay=test[[0,1],[0,1]].mean(),other=test[[1,0],[0,1]].mean(),
            direction=((after[0]-after[1])*(z[...,0]-z[...,1])).mean(),
            bought_either=np.mean(test[:,0]!=test[:,1])*.5,
            blind_error=loss(a[0],a[1])/2,blind_both=loss(after[0],after[1])/2,
            static_error=loss(a,bc),generic_error=loss(a,f[0]),kernel_error=loss(a,best),
            kernel_both=loss(after,best[:,both]),
            **gauges(rng,rot,base,shape[j])))
    return out


def one(args):
    seed,wd=args
    rng=np.random.default_rng(seed)
    rot=np.linalg.qr(rng.normal(size=(4,4)))[0]
    base=fit(rng,wd,600,rot)
    scales=develop(rng,rot,base,RULE,np.full(2,RATE),k=256,priced=True,pressure=True)
    return [dict(index=seed,width=wd,**row) for k in (256,32,1024)
            for row in test(rng,rot,base,scales,k=k,m=12 if k!=1024 else 6)]


def main(out,start,n,workers):
    dest=Path(out)/'neutral'
    dest.mkdir(parents=True,exist_ok=True)
    jobs=[(i,d) for i in range(start,start+n) for d in (16,48)]
    def name(job):return dest/('%d_%d.csv'%job)
    missing=[j for j in jobs if not name(j).is_file()]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for job,rows in zip(missing,pool.map(one,missing)):
            tmp=name(job).with_suffix('.tmp')
            with tmp.open('w',newline='') as file:
                wr=csv.DictWriter(file,list(rows[0]))
                wr.writeheader()
                wr.writerows(rows)
            tmp.replace(name(job))
    import pandas as pd
    frame=pd.concat([pd.read_csv(name(j)) for j in jobs])
    avg=frame.drop(columns='index').groupby(['width','method','k'],sort=False).mean().reset_index()
    table(out,'plastic_runs',avg.to_dict('records'))


if __name__=='__main__':main(sys.argv[1],*map(int,sys.argv[2:]))
