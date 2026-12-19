"""Read congestion, prices of initiatives and prices of delivered relief separately."""
from pathlib import Path
import sys
from office import (np,table,grade,meanrow,run,route,effects,CHOICES,D,GAMMA,
                    MINUTES,SCALE,VOICE,influence,incident,CAP)

KINDS=('ring','reciprocal','holding','general')
LOADS=(.55,.85,.96)
CUTS=(8,32,128,512,2048,4096,8192)
STOCK=np.array([[3.+2*np.cos(a+j*2*np.pi/3) for j in range(D)] for a in np.arange(12)*np.pi/6])
FEE=.05
I=np.eye(D)


def probes():
    g=np.random.default_rng(6793)
    x=g.uniform(1.,5.,size=(512,D))
    u=g.normal(size=x.shape)
    u-=u.mean(-1,keepdims=True)
    u/=np.max(abs(u),axis=-1,keepdims=True)
    return x,u


X,U=probes()


def price(v):
    # Origin minus successor dotted with linear marginal price at midpoint.
    return ((X@v.T)*U).sum(-1)


def wrong(u,v):
    return np.mean((price(u)>0)!=(price(v)>0))


def loop(v):
    old=STOCK
    new=np.roll(old,-1,0)
    charge=(((old+new)/2@v.T)*(old-new)).sum(-1)
    margin=max(charge.min(),-charge.max())
    return margin,abs(charge.sum())


def curl(v):
    return (v[1,0]-v[0,1]+v[2,1]-v[1,2]+v[0,2]-v[2,0])


def scope(q,a,role):
    # At unsaturated jobs, comparisons reduce to linear maps.
    f=effects(q)
    belief=effects(a)
    peer=I+(VOICE/SCALE)*influence(a)
    directed=peer if role else I
    raw=belief@directed
    corrected=np.linalg.solve(f,raw)
    margin,w=loop(raw)
    now,z=loop(directed)
    back,y=loop(corrected)
    # Alternative delivery announced at test. Learn the new actions exactly
    # but keep the old communication weights unless separately intervened on.
    other=q.T.copy()
    other/=other.sum(1,keepdims=True)
    shifted=effects(other)
    new=shifted@directed
    approx=(corrected+corrected.T)/2
    rev=a.T.copy();rev/=rev.sum(1,keepdims=True)
    edited=I+(VOICE/SCALE)*influence(rev) if role else I
    # Strong explanatory rivals. Interpret raw commitments as direct,
    # remove the delivery effect, or posit a simple quadratic objective.
    return dict(f_err=abs(f-belief).max(),quote=margin,cycle=margin>FEE,work=w,
                direct=now,voice=now>FEE,expenditure=z,residual=back,paid=back>FEE,
                left=y,failed=abs(curl(corrected))>1.e-6,raw_contact=abs(curl(raw)),
                direct_contact=abs(curl(directed)),residual_contact=abs(curl(corrected)),
                fixed=wrong(directed,I),naive=wrong(directed,raw),deprice=wrong(directed,corrected),
                project=wrong(directed,approx),forecast=wrong(new,shifted@corrected),
                as_is=wrong(new,raw),simple=wrong(new,shifted),override=wrong(edited,directed))


def collect(seed,load,style):
    env,out=run(seed,load,style)
    p=env[0]
    results=[]
    for i,(stats,picks,history) in out.items():
        earlier=0
        for j,t in enumerate(CUTS):
            chunk=stats[earlier:t]
            loss=chunk[:,0]
            b=lambda h:picks[earlier:t]!=out[h][1][earlier:t]
            results.append(np.r_[i,j,chunk.mean(0),np.quantile(loss,.95),
                       b(2).mean(),b(3).mean(),b(4).mean(),b(8).mean()])
            earlier=t
    reported=[]
    for x,k in enumerate((2,4,8)):
        for j,a in enumerate(out[k][2]):
            row=scope(p,p if k==8 else a,int(k==4))
            reported.append([k,j,*row.values()])
    return np.array(results),np.array(reported),list(row)


BINS=['queue','largest','cost','satisfied','unused','shortfall','bad',
      'upper','against_routed','against_informed','against_reported','against_cost']


def simulate(home,first,total,chunk):
    from time import perf_counter
    home.mkdir(exist_ok=True,parents=True)
    for i in range(first,first+total,chunk):
        dest=home/f'regulate_{i}.npz'
        if dest.is_file():continue
        start=perf_counter()
        hist=[]
        power=[]
        for n in range(i,i+chunk):
            for k in range(len(KINDS)):
                for scale in LOADS:
                    u,v,keys=collect(n,scale,k)
                    hist.append(u)
                    power.append(v)
        with dest.with_suffix('.part').open('wb') as f:
            np.savez(f,actions=np.array(hist),quotes=np.array(power),keys=keys)
        dest.with_suffix('.part').replace(dest)
        print(i,round(perf_counter()-start,1),flush=True)


def read(home,first,total,chunk):
    hist=[]
    power=[]
    for i in range(first,first+total,chunk):
        with np.load(home/f'regulate_{i}.npz') as d:
            hist.append(d['actions'])
            power.append(d['quotes'])
            names=list(d['keys'])
    def u(y,keys,who,when):
        a=np.concatenate(y).reshape(total,len(KINDS),len(LOADS),len(who),len(when),-1)
        assert np.all(a[...,0]==np.array(who)[:,None]) and np.all(a[...,1]==np.arange(len(when)))
        assert np.isfinite(a).all()
        return {k:a[...,j+2] for j,k in enumerate(keys)}
    return u(hist,BINS,range(len(CHOICES)),CUTS),u(power,names,[2,4,8],MINUTES)


def dump(home,actions,quotes):
    for name,data,ids,age in [('actions',actions,range(len(CHOICES)),CUTS),
                              ('quotes',quotes,[2,4,8],MINUTES)]:
        rows=[]
        for c,case in enumerate(KINDS):
            for b,load in enumerate(LOADS):
                for i,k in enumerate(ids):
                    for j,t in enumerate(age):
                        rows.append(meanrow({key:x[:,c,b,i,j] for key,x in data.items()},
                            world=case,load=load,actor=CHOICES[k],time=t))
        table(home,'regulate_'+name,rows)


if __name__=='__main__':
    simulate(Path(sys.argv[1]),*map(int,sys.argv[2:]))
