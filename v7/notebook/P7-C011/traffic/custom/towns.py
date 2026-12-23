"""Population recovery tests given a measured random-matching game."""
from tests import *
N=192
REPS=512


def data(src=PARENT):
    z=np.load(src/'policies.npz')
    gain=z['corr']
    k=z['previous'].mean((1,2)).sum(-1)
    r,c=response(key=745911)
    curve=(gain.mean(-1)[:,:,None]*r-c).mean(axis=1)
    m=curve[:,[13,20,27]]
    record=(z['bit'].mean(-1)*r[:,-1]-c[:,-1]).mean(axis=1)
    return k-k[1],np.column_stack((m,record-90.))


def switch(rng,count,value,rate=.1,mutation=.002,limit=3):
    """Same owners. Reconsider independently with the stated probability."""
    n,p=count.shape
    actual=value[:,:limit]
    best=actual.argmax(1)
    winners=actual==actual.max(1)[:,None]
    returns=count.copy()
    moving=rng.binomial(count[:,:limit],rate)
    # Experimenters ignore the incumbent, accept a fresh uniform choice
    # with the stated chance conditional on reconsideration.
    test=rng.binomial(moving,mutation)
    shifts=np.where(winners,0,moving-test)
    returns[:,:limit]-=test+shifts
    returns[np.arange(n),best]+=shifts.sum(1)
    returns[:,:limit]+=rng.multinomial(test.sum(1),np.full(limit,1./limit))
    return returns


def children(rng,count,value,rate=None,mutation=.005,limit=3):
    """New cohorts. No parent elects to change type."""
    v=count[:,:limit]*np.exp(value[:,:limit]/12.)
    prob=v*(1.-mutation)/v.sum(1)[:,None]+mutation/limit
    x=np.zeros_like(count)
    x[:,:limit]=rng.multinomial(N,prob)
    return x


def trial(k,h,mode,seed,side,rho,shock,period=0,rates=(.1,.1),steps=120,reps=REPS):
    rng=np.random.default_rng([seed,28073])
    x=np.zeros((reps,3),int)
    y=np.zeros((reps,4),int)
    x[:,side]=N
    y[:,side]=N
    if shock=='writers':x=x[:,[1,0,2]] if side==0 else x[:,[0,2,1]]
    if shock=='readers':y=y[:,[1,0,2,3]] if side==0 else y[:,[0,2,1,3]]
    if shock=='mix':
        x[:]=rng.multinomial(N,[1./3]*3,size=reps)
        y[:,:3]=rng.multinomial(N,[1./3]*3,size=reps)
    if mode=='descent' and period>0:
        y[:,3]=rng.binomial(N,.05,size=reps)
        y[:,side]-=y[:,3]
    transition=switch if mode=='revise' else children
    history=[]
    def log(t):
        history.append((t,*(x.mean(0)/N),*(y.mean(0)/N)))
    for t in range(steps+period):
        if t==period and period>0:
            if mode=='descent':
                y[:,1]+=y[:,3]
                y[:,3]=0
            else:
                y[:,1]+=y[:,3]
                y[:,3]=0
                y=switch(rng,y,(x/N)@h,1.,0.)
        if t in [0,1,2,5,10,15,20,30,40,60,80,100,119,period-1,period,period+10,period+60]:
            log(t)
        U=-k+rho*(y/N)@h.T
        V=(x/N)@h
        x=transition(rng,x,U,rates[0],limit=3)
        y=transition(rng,y,V,rates[1],limit=4 if t<period else 3)
    log(steps+period)
    assert np.all(x>=0) and np.all(x.sum(1)==N)
    assert np.all(y>=0) and np.all(y.sum(1)==N)
    landed=((x>.85*N)&(y[:,:3]>.85*N)).mean(axis=0)
    out=dict(minus=landed[0],center=landed[1],plus=landed[2],remain=landed[side],
        mixed=1.-sum(landed),occupancy=x[:,side].mean()/N,trust=y[:,side].mean()/N)
    return out,history


def call(args):
    k,h,mode,side,rho,shock,period,rate,rates=args
    result,path=trial(k,h,mode,322101,side,rho,shock,period,rates)
    out=dict(mode=mode,a=CODES[side],rho=rho,shock=shock,steps=period,revision=rate)
    return dict(**out,**result),[dict(**out,time=t,xm=x,x0=g,xp=u,ym=y,y0=f,yp=v,rec=w) for t,x,g,u,y,f,v,w in path]


def simulate(k,h,out):
    rows=[]
    for side in (0,2):
        for rho in (.44,1.):
            for mode in ('revise','descent'):
                for shock in ('none','writers','readers','mix','record'):
                    for length in ([2,10,30,60] if shock=='record' else [0]):
                        rates=[('both',(.1,.1))]
                        if mode=='revise' and shock in ('writers','readers'):
                            rates+=[('quick_writer',(.3,.03)),('quick_reader',(.03,.3))]
                        for rate,p in rates:
                            rows.append((k,h,mode,side,rho,shock,length,rate,p))
    with ProcessPoolExecutor(8) as workers:
        results=list(workers.map(call,rows))
    d=pd.DataFrame([r for r,_ in results])
    df=pd.DataFrame([s for r,q in results for s in q])
    d.to_csv(out/'ends.csv',index=False,lineterminator='\n',float_format='%.10g')
    df.to_csv(out/'paths.csv',index=False,lineterminator='\n',float_format='%.10g')
    trialtable=pd.DataFrame([dict(a=CODES[i],K=k[i],G=h[i,i],L=-h[1,i],
                        x=-h[1,i]/(h[i,i]-h[1,i]),critical=k[i]/(h[i,i]-h[1,i]),
                        joint=k[i]/h[i,i]) for i in (0,2)])
    trialtable.to_csv(out/'thresholds.csv',index=False,lineterminator='\n',float_format='%.10g')
    print(trialtable.to_string(index=False))
    print(d[d.revision=='both'].pivot(index=['mode','shock','steps'],columns=['a','rho'],values='remain').to_string())


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    simulate(*data(Path(sys.argv[2]) if len(sys.argv)>2 else PARENT),out)
