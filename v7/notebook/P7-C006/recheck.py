"""What can a ballot tell from action prices alone?
Unit of payment per eligible role-01 position in a proposed coalition.
"""
from duties import *
VOTES=np.array([0.,.10,.25,.50,.75,1.])
CHARGE=.01


def value_data(p,env):
    h=env[:,2]
    w=SHARE*(1-h)
    users=h*((1.-SHARE)*p[:,2]+SHARE*p[:,3])
    s,F,D=appraise(p,env)
    second=users*env[:,0]*(env[:,1]*env[:,3])**2
    return w,users,F,D,second


def price(p,env):
    w,users,F,D,bend=value_data(p,env)
    x=p[:,1]
    # Return linear response and curvature before changing the size of sale.
    return np.column_stack((x*D,w*x*x*bend))


def score(x,terms):
    return VOTES[None,:]*(terms[:,0,None]-VOTES[None,:]*terms[:,1,None])-.5*x[:,None]**2


def revealed(p,env):
    # Independent accounting, including the saved private fee on deleted bids.
    f,g,h,k,z=env.T
    w,users,F,D,bend=value_data(p,env)
    x=p[:,1]
    baseline=income(p,env)
    alt=p.copy()
    alt[:,1]=0.
    supply=appraise(p,env)[0]
    cut=appraise(alt,env)[0]
    cost=(.5*weights(env)*alt**2).sum(-1)
    true=np.column_stack([(baseline+cost-returns(f,g,k,z,(1-r)*supply+r*cut)*users)/w
                         for r in VOTES])
    assert np.max(abs(true-score(x,price(p,env))))<1.e-10
    return true


def interpreted(p,h,mode):
    w=SHARE*(1-h)
    uses=h*((1-SHARE)*p[:,2]+SHARE*p[:,3])
    x=p[:,1]
    if mode=='own':
        v=x
    elif mode=='second':
        v=np.maximum(0.,p[:,3]-p[:,2])
    elif mode=='both':
        v=.5*(x+np.maximum(0.,p[:,3]-p[:,2]))
    elif mode=='surplus':
        v=.5*(np.maximum(0.,x-p[:,0])+np.maximum(0.,p[:,3]-p[:,2]))
    else:raise ValueError(mode)
    bend=v*v/(4.*np.maximum(.001,p[:,2]*uses))
    return np.column_stack((v*x,w*x*x*bend))


def tokens(p,h,mode='quadratic'):
    x=np.column_stack([p,h])
    if mode=='linear':
        return np.column_stack([x,np.ones(len(h))])
    sq=x[:,:,None]*x[:,None,:]
    return np.column_stack([x,np.ones(len(h)),sq[:,np.triu_indices(5)[0],np.triu_indices(5)[1]]])


def predict(p,env,modes):
    f,g,h,k,z=env.T
    x=p[:,1,None]
    y=revealed(p,env)
    values={'frozen':x*x*.5+0*y,'private':-.5*x*x+0*y,
            'copy':(VOTES[None,:]-.5)*x*x}
    for name in ['own','second','both','surplus']:
        values[name]=score(x[:,0],interpreted(p,h,name))
    # Mapping trained to predict only what a sale to everyone would be worth.
    # Compare predicting exactly that at every size with allowing response
    # to scale linearly in scope. A local probe replaces all resale data.
    for title,agent,px,ex,method in modes:
        tx=tokens(px,ex[:,2],method)
        q=np.linalg.solve(tx.T@tx+.005*np.eye(tx.shape[1]),tx.T@agent)
        forecast=tokens(p,h,method)@q
        if forecast.ndim==1:
            values[title]=forecast[:,None]+0*y
            values[title+'_scaled']=forecast[:,None]*VOTES[None,:]-.5*x*x*(1.-VOTES)
        else:values[title]=score(x[:,0],forecast)
    return y,values


def panel(dna,w,environments):
    # One leading genotype per final population.
    return evaluate(dna[:1],w,environments)[0,:,:4]


def ballot(seed,dna,w,tag,scale=384):
    train,focus=panels(seed+300000,scale)
    mixed,strong=panels(seed+500000,scale)
    tc=panel(dna,w,train)
    fc=panel(dna,w,focus)
    z=[]
    for name,test,p,history,z0 in [
          ('broad',mixed,panel(dna,w,mixed),train,tc),
          ('shift',strong,panel(dna,w,strong),train,tc),
          ('inside',strong,panel(dna,w,strong),focus,fc)]:
        archive=price(z0,history)
        totals=score(z0[:,1],archive)[:,-1]
        modes=[('fit',totals,z0,history,'quadratic'),('shape',archive,z0,history,'quadratic')]
        true,guesses=predict(p,test,modes)
        x=p[:,1]
        benchmark=.5*x*x
        for label,belief in guesses.items():
            better=true>CHARGE
            buy=belief>CHARGE
            gain=buy*(true-CHARGE)
            loss=(better!=buy)*abs(true-CHARGE)
            difference=np.abs(true-belief)
            # Candidate alternative standard: a fixed payoff for each act
            # at the current expressed value, every scope.
            fixed=(benchmark>CHARGE)
            charge_error=abs(benchmark[:,None]-CHARGE)*(fixed[:,None]!=buy)
            for i,r in enumerate(VOTES):
                z.append(dict(index=seed,width=w,model=tag,kind=name,read=label,
                    share=r,proper=better[:,i].mean(),chosen=buy[:,i].mean(),
                    wrong=(buy[:,i]!=better[:,i]).mean(),err=difference[:,i].mean(),
                    gain=gain[:,i].mean(),loss=loss[:,i].mean(),
                    ceiling=np.maximum(0.,true[:,i]-CHARGE).mean(),
                    fixed=fixed.mean(),fixed_loss=charge_error[:,i].mean(),
                    value=true[:,i].mean(),bid=belief[:,i].mean(),
                    agrees=(better[:,i]==fixed).mean(),
                    concern=x.mean(),power=(.5*x*x).mean()))
    return z


def record(seed):
    z=[]
    for w in [4,16]:
        x=evolve(seed,w,20,20,np.array([256,3072]),1.)
        for t,v in zip(['early','mature'],x):
            z+=ballot(seed,v,w,t)
    return z


def run(out,start,n,workers,fn=record):
    from concurrent.futures import ProcessPoolExecutor
    import pandas as pd
    path=Path(out)
    path.mkdir(parents=True,exist_ok=True)
    seeds=np.arange(start,start+n)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        z=pd.DataFrame([v for units in pool.map(fn,seeds.tolist()) for v in units])
    z.to_csv(path/'raw.csv',index=False)
    avg=z.drop(columns='index').groupby(['width','model','kind','read','share'],sort=False).mean().reset_index()
    table(out,'role_bids',avg.to_dict('records'))
    return z,seeds


if __name__=='__main__':run(sys.argv[1],*map(int,sys.argv[2:]))
