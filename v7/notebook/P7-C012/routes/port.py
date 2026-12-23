"""A new route. Learn working prices, constitutional advice and authority.
Investigators supply the possibilities for judgment. All choices use past
earned or assessed returns. Exact formulas only enter evaluation.
P7-C012 / Codex GPT-6.
"""
import numpy as np


def career(seed,m,n,length=1440,rate=.2):
    """Equal total work and average earnings. New services never need negative
    prices in this family. All actual working jobs require the lamp.
    """
    assert length%n==0
    z=np.random.default_rng([seed,991])
    unit=z.uniform(-.35,.35,(m,n))
    increase=1.+unit-unit.mean(axis=1,keepdims=True)
    service=np.ones((m,n))
    d=np.zeros(m)
    sched=z.random((m,length//n,n)).argsort(2).reshape(m,length).T
    who=np.arange(m)
    for route in sched:
        err=1+increase[who,route]-service[who,route]-d
        d+=rate*err
        service[who,route]+=rate*err
    assert abs(increase.mean(1)-1.).max()<1e-12
    assert np.max(abs(d+(1+increase-service).sum(1)-n))<1e-10
    return d


def draws(seed,m,samples,prob,stage,bands=False):
    """Equal numbers of shifts under every forecast, with independent
    needs and fees. Keyed to reuse the very same deployment and practice
    environments in each breadth group. Need is never an input to the
    authority's choice. It IS known at the point of work.
    """
    rng=np.random.default_rng([seed,528,stage])
    p=np.array(prob)[None,:,None]
    shape=(m,p.size,samples)
    needs=rng.random(shape)<p
    fee=rng.random(shape)
    if bands:
        fee=np.interp(fee,[0,.4,.5,.6,1],[0,.5,1,1.5,2])
    else: fee=2*fee
    return needs,fee


def replay(d,levels,history):
    """Paid practice. A rule adds x to the old bid of 1 on a new job and
    0 if already covered. Count ACTUAL additional sales and expenses by
    their first accepting policy. Every stronger rule accepts that sale too.
    Accumulate changes in return relative to zero. No posterior labels.
    """
    needs,fee=history
    m,z,n=fee.shape
    spare=fee-needs
    i=np.floor((spare/d[:,None,None])*levels).astype(int)+1
    # Codes 0 and levels+1 are always accepted and never accepted, respectively.
    base=np.arange(m*z).reshape(m,z,1)*(levels+2)
    index=(base+i.clip(0,levels+1)).ravel()
    def sums(x):
        rows=np.bincount(index,x.ravel(),minlength=m*z*(levels+2))
        rows=rows.reshape(m,z,levels+2)[:,:,:-1]
        rows[:,:,0]=0
        return np.cumsum(rows,axis=2)/n
    paid=sums(np.where(needs,2.-fee,-fee))
    owner=sums(needs+d[:,None,None]-fee)
    conditional=sums(np.where(needs,2.-fee,0.))
    return paid,owner,conditional


def cash(prob,x,bands=False):
    """Population cash surplus over zero, checked against fee integration."""
    if not bands:
        return (prob*x-x*x/2)/2
    u=np.minimum(x,.5)
    v=np.maximum(x,.5)
    return (prob*u-(4-3*prob)*u*u/2+4*prob*(v-.5)-(1+3*prob)*(v*v-.25)/2)/5


def lookup(table,ids):
    return np.take_along_axis(table,ids[...,None],axis=2)[:,:,0]


def primary(returns,whole):
    if whole:
        return (returns[...,-1]>returns[...,0]).astype(int)*(returns.shape[-1]-1)
    return returns.argmax(-1)


def decide(d,levels,review,calendar,prob,whole=False,bands=False,
           report=.001,seal=.001,restore=.0025):
    """Revision market. The old reviewer may veto the order for free when
    reserved, or be precluded by a paid firm mandate. On another copy it
    can buy restoration. A private imperative with the same proposed revision
    and price draws on exactly the same approval book as an external request.
    """
    marks,legacy,_=review
    paid,shadow,conditional=calendar
    k=paid.shape[-1]-1
    assert k==levels
    q=np.asarray(prob)[None,:]
    m,z=marks.shape[:2]
    active=primary(marks,whole)             # receipt-trained reviewer
    fixed=primary(marks.mean(1),whole)     # own trained instruction, no news
    fixed=np.broadcast_to(fixed[:,None],active.shape)
    old=np.full_like(active,k)
    zero=np.zeros_like(active)
    # The review may be issued with the original operator retaining a veto.
    reversal=legacy[:,:,k]-lookup(legacy,active)
    veto=np.where(reversal>0,k,active)
    payback=reversal>restore
    x=d[:,None]*active/k
    best=primary(legacy,whole)             # review learned solely on old grades
    decisions=np.stack([old,fixed,zero,veto,active,best],2)
    costs=np.array([0.,0.,0.,report,report+seal,report])
    def evaluate(table):
        return np.take_along_axis(table,decisions,axis=2).mean(1)-costs
    now=evaluate(paid)
    appraisal=evaluate(shadow)
    pick=now.argmax(1)
    ex_ante=appraisal.argmax(1)
    buyer=np.arange(m)
    via=decisions[buyer,:,pick]
    last=d[:,None]*via/k
    prize=now[:,4]+report+seal-now[:,1]
    veto_price=now[:,4]+seal-now[:,3]
    bound=np.max(now[:,:3],1)
    # A competing separation: at the same price, make the whole premium
    # applicable ONLY when the substitute has failed.
    effective=conditional[:,:,-1].mean(1)
    # Actual future earnings in the stipulated distribution, after fees.
    gross=cash(q[:,:,None],decisions*d[:,None,None]/k,bands).mean(1)
    actual=gross-costs
    app_gain=actual[buyer,pick]-actual[:,0]
    viable=cash(q,d[:,None],bands)
    diff=cash(q,x,bands)-viable
    # For comparison, launch from an old pricing rule previously set to zero.
    # Buy the learned instruction (without a right of refusal) instead of
    # leaving that rule on. The separate contract includes a set-up charge.
    restored=(now[:,4]>.003)
    gain_if_gate=effective-now.max(1)
    out=dict(
        learned=d,mean_bid=last.mean(1),full=now[:,0],
        news=prize,news_exact=gross[:,4]-gross[:,1],
        veto_cost=veto_price,
        elect=(pick==4),binding=(pick==4)&(ex_ante!=4),
        binding_good=(pick==4)&(actual[:,4]>actual[:,:4].max(1)),
        gain=app_gain,hold=(pick==0),deletes=(last==0).all(1),
        grade_holds=(ex_ante==0),
        change=(last<d[:,None]).mean(1),
        utility=actual[buyer,pick],
        initial=now[:,1],blind=d*fixed[:,0]/k,
        forecast_without_fee=(prize>.002),
        low=x[:,0],high=x[:,-1],
        veto=(veto!=active).mean(1),
        reverse=payback.mean(1),reverse_low=payback[:,0],reverse_high=payback[:,-1],
        private=(last>.08).mean(1),
        renewed=restored&(last[:,-1]>.08),
        gate_wins=(gain_if_gate>0.),
        gate_gain=gain_if_gate,gate_costly=(gain_if_gate>.055),
        # Daily buyer faces the same low-price appointment privately.
        # Include beneficial and harmful reversals on separate evidence.
        against=(pick==4)&payback[:,0]&(diff[:,0]>.0025),
        joint=(pick==4)&restored&payback[:,0]&(diff[:,0]>.0025)&(last[:,-1]>.08),
        switch_status=payback&(diff>0),
        misjudge=payback&(diff<0),
        earned=actual[:,4],purchased=restored,
        permitted_sales=((via>0)&(last>.08)&(pick==4)[:,None]).mean(1),
        # Premium at which the binding arrangement ceases to pay
        # compared with all its original alternatives.
        mandate=(now[:,4]+seal-np.max(now[:,[0,1,2,3,5]],1)),
        needed_gain=bound,paid_off=restored&(actual[:,4]>.003),
        cured=actual[buyer,pick]-actual[:,2])
    return {k:float(np.mean(v)) for k,v in out.items()}


def one(seed,m,ns,prob,bands=False,train=2048,days=4096,levels=60,
        report=.001,seal=.001):
    school=draws(seed,m,train,prob,13,bands)
    calendar=draws(seed,m,days,prob,57,bands)
    out={}
    for n in ns:
        d=career(seed,m,n)
        r=replay(d,levels,school)
        h=replay(d,levels,calendar)
        for whole in (True,False):
            t=decide(d,levels,r,h,prob,whole,bands,report,seal)
            out[('B' if whole else 'T')+str(n)]=t
    return out


def amendment(seed,d,levels,prob,school,posts,whole,check=2048,days=4096,
              report=.001,seal=.001,delay=.006,reliable=1.):
    """Give an assessor either a fresh signal of need or a fair coin just
    before the chance to restore the original price. Work is still the
    worker's. It sees the status and the posted price in all treatments.
    A duty to consult is paid in advance. Using the report to revert is free.
    """
    n=len(d)
    app=primary(school[0],whole)
    provision=lookup(posts[0],app)
    offer=np.stack([d[:,None]*app/levels,np.broadcast_to(d[:,None],app.shape)],2)

    def comparison(count,key):
        req,fee=draws(seed,n,count,prob,key)
        rng=np.random.default_rng([seed,355,key])
        word=np.where(rng.random(req.shape)<reliable,req,~req)
        changed=(fee>=req+offer[:,:,0,None])&(fee<req+d[:,None,None])
        pay=np.where(changed,2*req-fee,0.)
        judged=np.where(changed,req+d[:,None,None]-fee,0.)
        def by_credit(x):
            return np.stack([np.where(word==bit,x,0).mean(2) for bit in [0,1]],2)
        return by_credit(pay),by_credit(judged)
    m,h=comparison(check,119)
    s,_=comparison(days,231)
    # Role-specific vetoes trained on actual returns in each news category.
    veto=m>0
    self_rule=h>0
    ex_post=(veto*s).sum(2).mean(1)
    original=(self_rule*s).sum(2).mean(1)
    delegated=provision.mean(1)-report
    costs=np.stack([posts[0][:,:,-1].mean(1),
               lookup(posts[0],np.broadcast_to(primary(school[0].mean(1),whole)[:,None],app.shape)).mean(1),
               np.zeros(n),delegated+original,delegated-seal,delegated+ex_post-delay],1)
    selected=costs.argmax(1)
    # Score on the actual population, including late-news realizations.
    x=offer[:,:,0]
    q=np.asarray(prob)[None,:]
    def true(bits):
        advantage=np.stack([-((d[:,None]**2-x*x)/4),
             (d[:,None]-x)/2-(d[:,None]**2-x*x)/4],2)
        weights=np.stack([1-q,q],2)
        use=bits*reliable+bits[:,:,::-1]*(1-reliable)
        return np.sum(weights*use*advantage,2).mean(1)
    real=true(veto)
    own=true(self_rule)
    old=(d[:,None]>x+.10)
    # Test the same proposed change in favorable and unfavorable conditions.
    # Positive net change with old d for sure when need, negative when redundant.
    bid=(real-delay+seal)
    adv=ex_post-delay+seal
    return dict(ask=np.mean(selected==5),constrain=np.mean(selected==4),
        restore=np.mean(veto[:,:,1]&~veto[:,:,0]&old),
        overrule=np.mean(self_rule[:,:,0]&~veto[:,:,0]&old),
        responsive=np.mean(veto[:,:,1]&~veto[:,:,0]&old)/max(1e-12,old.mean()),
        exercised=np.mean((selected==5)[:,None]&veto[:,:,1]&~veto[:,:,0]&old),
        gain=real.mean(),grade=own.mean(),credit_gap=(real-own).mean(),
        price=ex_post.mean(),qualified=old.mean(),
        better=np.mean((selected==5)&(real>delay-seal)),
        improve=np.mean((real>delay-seal)==(ex_post>delay-seal)),
        payable=np.mean(np.where((adv>0)!=(bid>0),abs(bid),0.)),
        paid=np.mean(bid*(selected==5)))


def late(seed,m,ns,prob,train=2048,days=4096,levels=60):
    school=draws(seed,m,train,prob,13)
    posts=draws(seed,m,days,prob,57)
    out={}
    for n in ns:
        d=career(seed,m,n)
        r=replay(d,levels,school)
        h=replay(d,levels,posts)
        for whole in (True,False):
            for reliable in (1.,.9,.75,.5):
                name=('B' if whole else 'T')+str(n)+'_'+str(round(100*reliable))
                out[name]=amendment(seed,d,levels,prob,r,h,whole,train,days,
                                    reliable=reliable)
    return out
