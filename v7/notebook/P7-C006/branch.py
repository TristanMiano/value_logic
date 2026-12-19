"""Independent forks with a new contingent adjustment. No sign is specified."""
from birth import *
from duties import panels,income
from support import grade,table,Path
import sys

# One freely mutable adjustment on the pre-clipping bid. Only its place varies.
FEATURES_BY_ROLE=np.array([[0.,0.,0.,0.],     # silent
                           [1.,1.,1.,1.],     # intercept
                           [1.,-1.,-1.,1.],   # parity (no designated role)
                           [1.,0.,0.,0.],     # only neither
                           [1.,1.,0.,0.],     # no personal benefit
                           [0.,1.,0.,0.]])    # helpful to other people
TAGS=['muted','constant','parity','neither','cannot','helper']


@njit(cache=True)
def adjusted(gene,x,w,price,slope):
    for j in range(4):
        s=0.
        for i in range(FEATURES):
            s+=gene[i]*x[j,i]
        for i in range(w):
            p=FEATURES+(FEATURES+1)*i
            u=0.
            for d in range(FEATURES):
                u+=gene[p+d]*x[j,d]
            s+=gene[p+FEATURES]*np.tanh(u)
        price[j]=min(1.,max(0.,s+gene[-1]*slope[j]))


@njit(cache=True)
def fork(seed,w,born,ages,slope,rho,strength=1.,oversample=0.):
    pop,n=born.shape
    g=np.zeros((pop,n+1))
    g[:,:n]=born
    clone=np.empty_like(g)
    save=np.empty((len(ages),pop,n+1))
    np.random.seed(seed+5400000)
    x=np.empty((ages[-1],20,5))
    for t in range(len(x)):
        for j in range(20):
            f,a,h,k,z=weather()
            # Common extra draw to compare oversampling schedules.
            if np.random.random()<oversample:
                f=.232+(f-.12)*.3
                a=.8+(a-.3)*(2./7.)
                h=.67+.27*h
                k=1.
            x[t,j]=np.array([f,a,h,k,z])
    np.random.seed(seed+6000000)
    fees=np.empty(4)
    fit=np.empty(pop)
    ix=0
    for t in range(ages[-1]+1):
        if t==ages[ix]:
            save[ix]=g
            ix+=1
        if t==ages[-1]:break
        fit[:]=0.
        for j in range(20):
            env=x[t,j]
            f,a,h,k,z=env
            mat=features(env)
            adjusted(g[0],mat,w,fees,slope)
            resident=scope(fees,h)[0]
            for r in range(pop):
                adjusted(g[r],mat,w,fees,slope)
                s,u,c=scope(fees,h)
                f0=returns(f,a,k,z,(1-rho)*resident+rho*s)
                fit[r]+=f0*u-c
        order=np.argsort(-fit)
        for i in range(pop):
            clone[i]=g[order[i%(pop//4)]]
            if i>=pop//4:
                a=np.random.random()
                sigma=.045*(1.+(t+3072)/120.)**(-.4)
                d=sigma*(.22 if a<.3 else 3. if a>.85 else 1.)
                edit(clone[i,:n],w,d*strength)
                if np.random.random()<.25:clone[i,n]+=np.random.normal()*d
        g,clone=clone,g
    return save


@njit(cache=True)
def panel_prices(dna,width,env,slope):
    response=np.empty((len(dna),len(env),4))
    for j in range(len(env)):
        x=features(env[j])
        for i in range(len(dna)):
            adjusted(dna[i],x,width,response[i,j],slope)
    return response


def score(seed,tag,width,age,dna,slope,pan):
    test,high=pan
    p=panel_prices(dna,width,high,slope)
    base=panel_prices(dna,width,test,slope)
    revert=panel_prices(dna,width,high,FEATURES_BY_ROLE[0])
    h=high[:,2]
    zero=p.copy()
    zero[:,:,0]=0.
    private=p.copy()
    private[:,:,:2]=0.
    v=income(p,high)
    delta=income(zero,high)-v
    x=(.5*p[:,:,0]**2*(1-h)*(1-SHARE))
    assert np.max(np.abs(x-delta))<1.e-10
    return dict(index=seed,age=age,arm=tag,width=width,
            high=v.mean(),ordinary=income(base,test).mean(),remove=(v-income(revert,high)).mean(),
            replace=delta.mean(),all=(income(private,high)-v).mean(),
            term=dna[:,-1].mean(),consistent=float((dna[:,-1]<0.).mean()),
            nothing=p[:,:,0].mean(),when=p[:,:,1].mean(),
            waste=(p[:,:,0]>.05).mean(),service=(p[:,:,1]>.05).mean(),
            comeback=(revert[:,:,0]>.05).mean(),
            without=revert[:,:,0].mean(),weak=(base[:,:,0]>.05).mean(),
            net=(p[:,:,3]-p[:,:,2]).mean())


def simulate(seed,w,arms=(0,1,2,3,4,5),last=2048):
    pop=evolve(seed,w,20,20,np.array([3072]),1.)[-1]
    x=panels(seed,256)
    t=np.array([0,64,512,last])
    for tag in arms:
        slope=FEATURES_BY_ROLE[tag%len(TAGS)]
        rho=.0 if tag==6 else 1.
        over=.25 if tag==7 else 0.
        power=.0 if tag in (8,9) else 1.
        if over or rho==0.:slope=FEATURES_BY_ROLE[0]
        if tag==8:slope=FEATURES_BY_ROLE[3]
        if tag==9:slope=FEATURES_BY_ROLE[4]
        name=(TAGS+['rare','expose','locked','tied'])[tag]
        d=fork(seed,w,pop,t,slope,rho,power,over)
        if tag==0:
            assert np.max(np.abs(evaluate(pop,w,x[0])[:,:,:4]-
                            panel_prices(d[0],w,x[0],slope)))<1.e-9
        for a,g in zip(t,d):yield score(seed,name,w,a,g,slope,x)


def task(seed):
    return list(simulate(seed,4,list(range(10))))+list(simulate(seed,16,[0,2,3]))


def run(out,start,n,workers,fn=task):
    from concurrent.futures import ProcessPoolExecutor
    import pandas as pd
    keys=np.arange(start,start+n)
    a=Path(out)
    a.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        x=pd.DataFrame([v for curves in pool.map(fn,keys.tolist()) for v in curves])
    x.to_csv(a/'individual.csv',index=False)
    chart=x.drop(columns='index').groupby(['width','arm','age'],sort=False).mean().reset_index()
    table(out,'fork_choices',chart.to_dict('records'))
    return x,keys


if __name__=='__main__':run(sys.argv[1],*map(int,sys.argv[2:]))
