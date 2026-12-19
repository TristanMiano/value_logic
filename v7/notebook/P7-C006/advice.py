"""Duration, payment for revision and incentives for reversal. P7-C006."""
import numpy as np
from memory import fit, draw, forward, delta, rescale, step, develop
from memory_eval import ANN, RULE, RATE
from support import table, Path
from concurrent.futures import ProcessPoolExecutor
import sys
import csv


def delivery(x,rot,code):
    # Involutions of the physical outcome. Directions are in original coordinates.
    z=x[...,:4]@rot.T
    for i in (0,1):
        if code[i]<0:
            z[...,i]=np.copysign(1-np.abs(z[...,i]),z[...,i])
    return np.concatenate([z@rot,x[...,4:]],axis=-1)


def duration(rng,rot,m):
    # Full first lesson, then minimize training error among backtracking alternatives.
    moments=[m]
    rates=[]
    for t in range(1,129):
        x,p=draw(rng,(256,),rot)
        y=-p.sum(-1)+rng.normal(0,.15,len(p))
        g=delta(x,y,m)
        if t==1:
            eta=np.full(len(m[1]),RATE)
        else:
            eta=np.full(len(m[1]),.3)
            prev=((forward(x,m)[0]-y)**2).mean(-1)
            for i in range(10):
                error=((forward(x,step(m,g,eta))[0]-y)**2).mean(-1)
                fail=error>prev
                if not fail.any():
                    break
                eta[fail]*=.5
            if i==9:eta[fail]=0
        m=step(m,g,eta)
        rates.append(eta)
        if t in [1,2,4,8,16,32,64,128]:
            moments.append(m)
    return tuple(np.stack(e,axis=1) for e in zip(*moments)),np.mean(rates,axis=0)


def price(bid,true):
    # Regret for the realized menu in units of money, integrated over the surcharge.
    return ((bid.clip(-4,4)-true)**2-(true.clip(-4,4)-true)**2)/16


def markets(rng,rot,curves):
    u,q=draw(rng,(4096,),rot)
    v=forward(u,curves)[0]
    def read(h,j):return (h[[0,1],:, [j,1-j]]).mean(0)
    raw=(v[...,None]*q).mean(-2)*1.5
    a,b=read(raw,0),read(raw,1)
    x,_=draw(rng,(2,1024),rot,rigged=True)
    pay=forward(x[:,None,None,:,:],curves)[0]>.4
    def chance(j):return pay[[j,1-j],[0,1]].mean((0,-1))
    pos,neg=chance(0),chance(1)
    true_change=-q.sum(-1)
    flip=(v[0].clip(-4,4)-v[1].clip(-4,4))
    for j,t in enumerate((0,1,2,4,8,16,32,64,128)):
        yield dict(age=t,keep=a[j],change=b[j],paid=pos[j],other=neg[j],
                   advice=price(v[:,j],true_change).mean(),disagree=np.abs(flip[j]).mean()/8,
                   old=price(v[:,j],q.sum(-1)).mean(),
                   selective=price(v[:,j],(q@RULE.T).T).mean())


def renewal(panel,rot,curves,n,evidence):
    # Panel for the current judge and an independent evaluation panel.
    x,p=panel
    ages=np.array([0,1,2,4,8,16,32,64,128])
    keys=np.r_[0,1:len(ages),len(ages)+1:2*len(ages)]
    bank=tuple(z.reshape(-1,*z.shape[2:])[keys] for z in curves)
    bid=forward(x,bank)[0]
    years=ages[keys%len(ages)]
    role=keys//len(ages)
    now=slice(None,n)
    hold=slice(256,None)
    toll=.008
    for a,code in enumerate(ANN):
        z=delivery(x,rot,code)
        assert np.max(np.abs(delivery(z,rot,code)-x))<1e-10
        assert np.max(np.abs(drawtrue(z,rot)-p@code))<1e-10
        material=forward(z,bank)[0]
        v=material[0] if evidence=='receipt' else -p.sum(-1)
        ask=price(bid[:,now],v[now]).mean(-1)
        i=np.argmin(ask+toll*(keys!=0))
        # Given the winner, the next judge can keep the plan or pay to restore.
        def desire(w):
            return price(bid[i],w)-price(bid[0],w)
        double=desire(material[i])
        separate=desire(material[0])
        # Decode the order price back into receipt coordinates, then assess orders.
        restored=forward(delivery(z,rot,code),[w[i] for w in bank])[0]
        proper=desire(restored)
        initial=price(bid[:,hold],p[hold]@code).mean(-1)
        cost=toll*int(i!=0)
        turn=double[now].mean()>toll
        holdturn=separate[now].mean()>toll
        truegain=initial[0]-initial[i]
        # Two-term comparison. Pay once for a separation of offices. Optimize
        # the first appointment too, under both constitutions. Review at the
        # second date only permits returning to plan zero. Unchanged supply.
        rebate=price(bid[:,now],material[:,now])-price(bid[0,now],material[:,now])
        again=rebate.mean(-1)>toll
        here=price(bid[:,now],material[0,now]).mean(-1)
        back=here-here[0]>toll
        def bill(score,go):
            return score+toll*(keys!=0)+np.where(go,score[0]+toll,score)
        shared=bill(here,again)
        split=bill(here,back)
        value=shared.min()-split.min()
        j,k=shared.argmin(),split.argmin()
        use=value>.02
        loss_s,loss_t=bill(initial,again),bill(initial,back)
        # A surprise at the second date alone restores direct delivery. A
        # clamped bid cannot change. A separate authority can restore bid zero.
        fixed=price(bid[:,hold],p[hold].sum(-1)).mean(-1)
        askreset=price(bid[:,now],bid[0,now]).mean(-1)
        reset=askreset[k]>toll
        yield dict(n=n,method=evidence,case=['same','second','first','both'][a],
             pay=int(i!=0),time=years[i],match=int(i>0 and a-1==role[i]),
             first=int(years[i]==1),long=int(years[i]>=16),
             foregone=initial[0],gap=initial[i]+cost,net=truegain-cost,
             audit=ask[0]-ask[i]-cost,wrong=int(i!=0 and truegain<cost),
             renew=int(turn),separate=int(holdturn),decoded=int(proper[now].mean()>toll),
             repeat=double[hold].mean()-toll,turnwin=int(turn and double[hold].mean()>toll),
             joint=int(turn and double[hold].mean()>toll and truegain>cost),
             damage=turn*(truegain+toll),regret=initial[i]+cost-np.min(initial+toll*(keys!=0)),
             typed_price=initial[i]+cost-price(material[0,hold],p[hold]@code).mean(),
             feedback=int(again[j]),adapt=int(j!=here.argmin()),buy=int(use),
             bill=value,benefit=loss_s[j]-loss_t[k],paidgain=use*(loss_s[j]-loss_t[k]-.02),
             reset=int(reset),recover=reset*(fixed[k]-fixed[0]-toll),
             twofirst=int(j!=np.argmin(here+toll*(keys!=0))))


def drawtrue(z,rot):
    a=1.-2.*np.abs((z[:,:4]@rot.T)[:,:2])
    return a[::2].sum(-1)-a[1::2].sum(-1)


def one(seed):
    rng=np.random.default_rng(seed)
    rot=np.linalg.qr(rng.normal(size=(4,4)))[0]
    base=fit(rng,16,600,rot)
    s=develop(rng,rot,base,RULE,np.full(2,RATE),k=256,priced=True,pressure=True)[:,-1]
    m=rescale(base,s)
    curves,rates=duration(rng,rot,m)
    panel=draw(rng,(256+1024,),rot)
    return dict(duration=[dict(index=seed,**r,rate=rates.mean()) for r in markets(rng,rot,curves)],
                renewal=[dict(index=seed,**r) for n in (16,256)
                         for t in ('receipt','lesson') for r in renewal(panel,rot,curves,n,t)])


def main(out,start,n,workers):
    import pandas as pd
    jobs=list(range(start,start+n))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        data=list(pool.map(one,jobs))
    for name,keys in [('duration',['age']),('renewal',['method','n','case'])]:
        rows=[r for one_run in data for r in one_run[name]]
        p=Path(out)
        p.mkdir(exist_ok=True,parents=True)
        frame=pd.DataFrame(rows)
        frame.to_csv(p/(name+'.csv'),index=False)
        avg=frame.drop(columns='index').groupby(keys,sort=False).mean().reset_index()
        table(out,'advice_'+name,avg.to_dict('records'))


if __name__=='__main__':main(sys.argv[1],*map(int,sys.argv[2:]))
