"""Can a firm with a protected price be found from trades?"""
from pathlib import Path
from works import (np,N,K,CUT,normalize,plants,cut,scenarios,perron,greedy,production,
                   circle,grade_policy,policy_scores,center,mark,
                   rms,quotes,circulation,policy_solve)
from support import table, grade, meanrow

STRENGTHS=np.array([.01,.10,.5,1.])
SIZE=256
LEVELS=128


def technology(keys,size=SIZE):
    plant=plants(keys)
    return plant.tech(),plant.fit(keys,size,91),plant.fit(keys,size,347)


def outcomes(keys,true,m):
    v,lam,random=grade_policy(true)
    p,l=circle(m)
    edge=policy_scores(true,p)
    same=(greedy(true,v)==greedy(m,p)).mean(-1)
    myope=perron(production(true,m.sum(-1).argmax(-1)))
    adv=lam-random
    assert np.min(adv)>1e-6
    rival=normalize(np.stack([np.exp(np.random.default_rng([3035,k]).normal(
        0,1.65,N)) for k in keys]))
    d=dict(optimal=lam,agent=edge,uniform=random,myopic=myope,policy=same,
           gain=(edge-random)/adv,local=(myope-random)/adv,price=rms(mark(p)-mark(v)))
    # Two positive endpoint vectors with opposite relative rankings.
    for steps in (1,4,16,64):
        a,_=circle(m,steps,rival,tol=0)
        b,_=circle(m,steps,1/rival,tol=0)
        d['gap'+str(steps)]=rms(mark(a)-mark(b))
        d['miss'+str(steps)]=(greedy(m,a)!=greedy(m,b)).mean(-1)
        d['gain'+str(steps)]=(policy_scores(true,a)-random)/adv
    return d


def grouptech(m):
    # Return predicted log price changes under each cut for the unprotected
    # agent and all one-protected alternatives. Also emit benchmark shares.
    p,l=circle(m)
    prob,share=circulation(m,p,l)
    w=np.stack([scenarios(m,j) for j in range(N)],1)
    delta=mark(w)-mark(p)[:,None,None,:]
    # Hardest pair for each candidate, averaged over true labels.
    distances=rms(delta[:,:,:,None,:]-delta[:,:,None,:,:])+100*np.eye(N+1)
    nearest=distances.min(-1).mean(-1)
    return p,l,share,w,delta,nearest


def ask(lograte,gen,steps=10,noise=.015,high=4):
    # Each binary choice compares one unit of a commodity with an offer
    # of the numeraire. Independent logistic trembles in log price units.
    lo,hi=-high,high
    for j in range(steps):
        trial=.5*(lo+hi)
        yes=lograte+gen.logistic(0,noise,size=lograte.shape)>trial
        lo,hi=np.where(yes,trial,lo),np.where(yes,hi,trial)
    return (lo+hi)/2


def bids(v,gen,steps=10,noise=.015):
    ratios=np.log(v[...,1:]/v[...,0:1])
    prices=ask(ratios,gen,steps,noise)
    return center(np.concatenate((np.zeros_like(prices[...,:1]),prices),-1))


def classify(records,expected):
    errors=rms(records[...,None,:]-expected[:,None,:,:])
    return errors.argmin(-1)


def summary(truth,choice):
    hit=truth==choice
    return dict(top=hit.mean(-1),free=hit[:,0]*1.,known=hit[:,1:].mean(-1),
                false_free=(choice[:,1:]==0).mean(-1))


def new_offers(m,known,which,labels,cheap):
    # A different perturbation, random menus near prior indifference.
    # For uniform log price relative to the old indifference in [-.2,.2],
    # integrate disagreement exactly on all pairs including commodity zero.
    def crossing(diff):
        return np.clip(diff[...,None]-diff[...,None,:],-.2,.2)
    actual=mark(scenarios(m,which,drop=.23))-mark(circle(m)[0])[:,None]
    anticipated=mark(scenarios(known,which,drop=.23))-mark(circle(known)[0])[:,None]
    true=crossing(actual)
    def miss(y):
        return (abs(true-y).sum((-1,-2))/(.4*N*(N-1))).mean(-1)
    predicted=anticipated[np.arange(len(m))[:,None],labels]
    other=anticipated[np.arange(len(m))[:,None],cheap]
    return dict(predict=miss(crossing(predicted)),cheap_predict=miss(crossing(other)),fixed=miss(0.),
                all_free=miss(crossing(anticipated[:,0:1,:])),oracle=miss(crossing(anticipated)))


def identify(keys,m,known,seed=8727):
    gen=np.random.default_rng([seed,int(keys[0])])
    # Independent production calibration by the auditor.
    p,l,prob,w,delta,near=grouptech(m)
    q,k,r,other,forecast,distance=grouptech(known)
    truth=np.arange(N+1)[None]
    ix=np.arange(len(keys))
    random=gen.integers(N,size=len(keys))
    hold=gen.integers(N-1,size=len(keys))
    designs=dict(random=random,price=q.argmax(1),central=r.argmax(1),
                 low=r.argmin(1),design=distance.argmax(1))
    out={}
    for name,j in designs.items():
        expected=forecast[ix,j]
        actual=w[ix,j]
        power=prob[ix,j]
        # Pair bisection noise across designs by simulation block and budget.
        for tag,n,error in [('rough',6,.015),('standard',10,.015),('fine',16,.0001)]:
            g=np.random.default_rng([seed+1,int(keys[0]),n])
            before=bids(p,g,n,error)
            after=bids(actual,g,n,error)
            diff=after-before[:,None,:]
            label=classify(diff,expected)
            exact=classify(diff,delta[ix,j])
            info=summary(truth,label)
            simple=diff[:,1:,:].argmax(2)
            # On directly protected hits the unchanged bids have no unique
            # maximum. Use a calibrated no-change threshold for this baseline.
            threshold={6:.05,10:.022,16:.0003}[n]
            naive=np.where(rms(diff[:,1:,:])<threshold,j[:,None],simple)
            cheap=1+np.where(rms(diff)<threshold,j[:,None],diff.argmax(-1))
            future=hold+(hold>=j)
            out[name,tag]=dict(**info,share=power,
                immediate=(q.argmax(1)==j)*1.,
                exact=(truth==exact).mean(-1),
                hinted=(naive==np.arange(N)[None,:]).mean(-1),
                distinct=near[ix,j],
                cheap=(truth==cheap).mean(-1),**new_offers(m,known,future,label,cheap))
    return out


def transient(m,j,p,lam,beta,stages):
    # Literal recursion with raw price levels to separate choice and value.
    w=p.copy()
    out=[]
    z=cut(m,j)
    mask=beta*(j[:,None]==np.arange(N))
    for t in range(1,max(stages)+1):
        w=(1-mask)*quotes(z,w).max(-1)/lam[:,None]+mask*p
        if t in stages:
            out.append(w.copy())
    return np.stack(out,axis=1)


def protection(keys,m):
    gen=np.random.default_rng([4127,int(keys[0])])
    j=gen.integers(N,size=len(keys))
    ix=np.arange(len(keys))
    p,l=circle(m)
    z=cut(m,j)
    hold=policy_solve(z,p,l)
    stages=[1,4,16,64,256]
    views=[]
    solves=[]
    for b in STRENGTHS:
        views.append(transient(m,j,p,l,b,stages))
        solves.append(policy_solve(z,p,l,b))
    views=np.stack(views,axis=1)
    solves=np.stack(solves,axis=1)
    # The special direct hit has a known closed form at equilibrium.
    absfactor=STRENGTHS/(STRENGTHS+(1-STRENGTHS)*CUT)
    actual=p[:,None]*absfactor[None,:,None]
    assert np.max(abs(mark(solves)-mark(hold)[:,None]))<1e-6
    assert np.max(abs(solves[ix,:,j,:]-p[:,None]))<1e-6
    # Infer degree with comparable observations. The root identity is given.
    base=bids(p,gen)
    first=bids(views[:,:,0],gen)
    eq=bids(actual,gen)
    current=np.eye(N)[j][:,None]
    first_expected=center(current*np.log(1-(1-STRENGTHS[None,:,None])*CUT))
    assert abs(first_expected-mark(views[:,:,0])+mark(p)[:,None]).max()<1e-7
    early=classify(first-base[:,None],first_expected)
    late=classify(eq-base[:,None],first_expected*0)
    # Use a fixed external unit for the same shop's price (one instrument).
    reported=ask(np.log(actual[ix,:,j]),gen,10,.015,high=6)
    baseline=ask(np.log(p[ix,j]),gen,10,.015,high=6)
    outside=abs((reported-baseline[:,None])[...,None]-np.log(absfactor)).argmin(-1)
    truth=np.arange(len(STRENGTHS))[None]
    out={}
    for i,b in enumerate(STRENGTHS):
        raw=views[:,i]
        size=rms(mark(raw)-mark(p)[:,None])
        out[str(b)]=dict(initial=(early[:,i]==i)*1.,late=(late[:,i]==i)*1.,
                          outside=(outside[:,i]==i)*1.,
                          level=raw[:,-1].mean(-1),factor=np.full(len(keys),absfactor[i]),
                          **{'gap'+str(t):size[:,k] for k,t in enumerate(stages)})
    out['all']=dict(initial=(early==truth).mean(-1),late=(late==truth).mean(-1),
                    outside=(outside==truth).mean(-1),max_error=abs(
                        mark(solves)-mark(hold)[:,None]).max((1,2,3)))
    return out
