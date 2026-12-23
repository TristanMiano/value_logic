"""Infer differences in the labels a teacher would give, from prices before
and after interventions on copies of a learner. The scorer sees quotes only.
"""
from copies import *


BUDGET=1.5
STANDARD=[0,1,2,3,4,6,7,8,9]
FAR=[2,3,6,7,8,9]


def round_grid(z,step):
    return np.rint(z/step)*step if step else z


def lines(prior,initial,lit,dark,step=0.,qset=STANDARD):
    """Supplied arrays are the observable bids against a common outcome.
    Each endpoint corresponds to the same bonus in both arms."""
    d=round_grid(prior,step)
    base=round_grid(initial[:,qset],step)
    a1,a0=round_grid(lit[:,:,qset],step),round_grid(dark[:,:,qset],step)
    a=(a0[0]+a0[-1])*.5
    b=(a1[0]+a1[-1])*.5
    k1=(a1[-1]-a1[0])/(2*BUDGET)
    k0=(a0[-1]-a0[0])/(2*BUDGET)
    K=np.stack([k1,-k0],axis=2)
    # solve for the minimum norm left contrast h^T K+.
    h=np.array([1.,-1.])
    row=h@np.linalg.pinv(K,rcond=1.e-10)
    ok=(abs(np.einsum('ni,nij->nj',row,K)-h)<1.e-7).all(1)
    ss=np.einsum('ni,ni->n',row,a-b)
    pred=np.where(ok,d-ss,np.nan)
    width=step/2+step*np.sqrt(len(qset))*np.linalg.norm(row,axis=1)
    width=np.where(ok,width,np.inf)
    # Rival that incorrectly assumes absence of drift.
    def reference(x,k):
        return ((base-x)*k).sum(1)/np.maximum((k*k).sum(1),1.e-20)
    naive=d-reference(b,k1)+reference(a,k0)
    return pred,naive,width


def curve(d,lit,dark,bonus,step=0.,qset=STANDARD,chunk=8):
    """Minimum distance over a common equally spaced grid. No weights or labels.
    Return midpoint of the extreme differences on ties."""
    d=round_grid(d,step)
    a=round_grid(lit[:,:,qset],step)
    b=round_grid(dark[:,:,qset],step)
    delta=bonus[:,None]-bonus[None,:]
    scores=[]
    for r in range(0,len(d),chunk):
        x=a[:,r:r+chunk]
        y=b[:,r:r+chunk]
        dist=np.zeros((len(a),len(b),x.shape[1]))
        for k in range(x.shape[2]):
            dist+=(x[:,None,:,k]-y[None,:,:,k])**2
        use=dist<=dist.min((0,1))+1.e-23
        lo=np.where(use,delta[:,:,None],np.inf).min((0,1))
        hi=np.where(use,delta[:,:,None],-np.inf).max((0,1))
        scores.extend((lo+hi)/2)
    return d-np.array(scores)


def match(lit,dark,bonus,step=0.,qset=STANDARD):
    # A single fixed pre-resolution forecast. Lit at bonus 0 vs dark on a grid.
    x=round_grid(lit[0][:,qset],step)
    y=round_grid(dark[:,:,qset],step)
    dist=((x[None]-y)**2).sum(2)
    good=dist<=dist.min(0)+1.e-23
    lo=np.where(good,bonus[:,None],np.inf).min(0)
    hi=np.where(good,bonus[:,None],-np.inf).max(0)
    return (lo+hi)/2,hi-lo


def menu_value(pred,truth):
    """At a .10 lamp fee, value if held to the teacher's actual standards.
    A missing price leads to no buy. Report the decision regret."""
    can=np.isfinite(pred)
    diff=abs(pred-truth)
    right=(pred>.1)==(truth>.1)
    return dict(usable=can.mean(),close=(diff<.05).mean(),
                mae=np.minimum(1.,np.where(can,diff,1.)).mean(),right=right.mean(),
                loss=(abs(truth-.1)*(~right)).mean())


def fee_tests(first,collection,other,step):
    # Collection covers the same pending forecast, offsets -.4, .1, .4.
    # A single quote on that pending forecast versus an unlit empty job.
    p=round_grid((first[0,:,0]+first[0,:,1])/2,step)
    q=round_grid((collection[:,:,0]+collection[:,:,1])/2,step)
    h=round_grid((other[:,:,0]+other[:,:,1])/2,step)
    sign=np.sign(q[2]-q[0])
    raw=p-q[1]
    moving=(round_grid(first[0,:,STANDARD].T,step)-
            round_grid(collection[1][:,STANDARD],step))
    v=round_grid(collection[:,:,STANDARD],step)
    check=(moving*(v[2]-v[0])).sum(1)
    return dict(two=raw>0.,two_oriented=(raw*sign)>0.,
                four=check>0.,units=((p-h[1])*sign)>0.)


def panel(desk,mode,num=65,clipping=False):
    out={}
    bonus=np.linspace(-BUDGET,BUDGET,num)
    bonus2=np.linspace(-.40,.40,num)
    m=desk.m
    z=desk.surprise
    # Common forecast for the revised experiment.
    mean=.5*(desk.base[:,0]+desk.base[:,1]).numpy()
    # When the critic's level differs from the value used for pricing.
    critic=.27
    # All stimuli on separate clones. Lit trial identical in the two roles.
    y1=desk.trials(mode,1,'cargo',bonus)
    # Clip exact comparison to small batches to keep traces portable.
    y0_pooled=desk.move(mode,0,bonus[:,None]-z(0,'lamp')[None]-critic)
    shared1=desk.move(mode,'prior',(1.+desk.tau-mean-critic/2)[None])
    common1=desk.move(mode,'prior',(1.+desk.tau-mean)[None])

    for role in ('cargo','lamp'):
        truth=desk.target(1,role)-desk.target(0,role)
        y0=desk.trials(mode,0,role,bonus)
        hidden0=y0_pooled if role=='lamp' else desk.move(mode,0,bonus[:,None]-z(0,role)[None]-critic)
        off=desk.target(0,role)-mean
        two=desk.move(mode,'prior',bonus2[:,None]+off[None])
        hidden2=desk.move(mode,'prior',bonus2[:,None]+off[None]-critic/2)
        few=desk.move(mode,'prior',np.array([-.4,.10,.40])[:,None]+off[None])
        tripled=desk.move(mode,'prior',3*np.array([-.4,.10,.40])[:,None]+off[None])
        # Simultaneous shifts: current quote, C012 paired estimate, old-price
        # method, same-forecast estimate on a coarser cash shock grid.
        d=desk.d
        for key,grid in (('exact',0.),('mills',.001),('cents',.01)):
            p,r,w=lines(d,desk.current,y1,y0,grid)
            long=curve(d,y1,y0,bonus,grid)
            short,_=match(common1,two,bonus2,grid)
            away=lines(d,desk.current,y1,y0,grid,qset=FAR)[0]
            keep,interval=match(shared1,hidden2,bonus2,grid)
            blind=curve(d,y1,hidden0,bonus,grid)
            narrow=lines(d,desk.current,y1,y0,grid,qset=[4])[0]
            risk=(abs(p-.1)>w)
            exact=(abs(z(0,role))<=BUDGET)&(abs(z(1,role))<=BUDGET)
            pred=dict(current=d,line=p,stale=r,far=away,grid=long,
                      shared=short,hidden=blind,repaired=keep,alone=narrow)
            block={a:menu_value(b,truth) for a,b in pred.items()}
            fees=fee_tests(common1,few,tripled,grid)
            for label,y in fees.items():
                block[label]=dict(right=(y==(truth>.10)).mean(),
                                  loss=(abs(truth-.10)*(y!=(truth>.10))).mean())
            if clipping and grid:
                from grid import bounds
                lo,hi=bounds(d,desk.current[:,STANDARD],y1[[0,-1]][:,:,STANDARD],
                    y0[[0,-1]][:,:,STANDARD],grid,BUDGET)
                feasible=lo<=hi
                decisive=((lo>.1)|(hi<.1))&feasible
                block['bounded']=dict(cover=((lo<=truth)&(truth<=hi)).mean(),
                    decisive=decisive.mean(),empty=(~feasible).mean(),
                    bad=(decisive&((lo>.1)!=(truth>.1))).mean())
            block['line'].update(budget=exact.mean(),
                 certain=risk.mean(),bad=(risk&((p>.1)!=(truth>.1))).mean(),
                 unbounded=(abs(p-truth)>w+1.e-8).mean())
            block['repaired'].update(span=interval.mean())
            out[role,key]=block
    return out


def dev():
    z=prepare(55302,24)
    for mode in ['lastq','fullq','adam','adamq']:
        x=panel(z,mode)
        for grid in ['exact','mills','cents']:
            y={}
            for k in x[('cargo',grid)]:
                y[k]=np.mean([x[(r,grid)][k]['right'] for r in ['lamp','cargo']])
            print(mode,grid,' '.join('%s=%.2f'%(k,v) for k,v in y.items()),flush=True)


if __name__=='__main__':
    dev()
