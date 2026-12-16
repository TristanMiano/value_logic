"""A single testimony chosen by the evaluator. Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
import numpy as np
from passage_fit import IDS,load
from gardens import value,truth,random_menus
from garden_vote import assign,preview,TAKE,pairs
from measure import table,contrasts


def district(u,m,x):
    # Endpoints have one compiled rating and its reflection. Scores use
    # expectation over the original constituency, with fresh uniform prices.
    a=value(m,x).astype(float)*TAKE
    b=value(m,-x).astype(float)*TAKE
    y=truth(x,u).mean(2).astype(float)*TAKE
    return a,b,y


def setup(work,d):
    u,m=load(work,d)
    select,_,_=assign(*preview(u,m,0,seed=480915))
    w=m.w.detach().numpy().transpose(0,2,1)
    w=w-w.mean(1,keepdims=True)
    v=w/(np.linalg.norm(w,axis=2,keepdims=True).clip(1.e-9))
    rng=np.random.default_rng([d,7413551])
    q,diag=np.linalg.qr(rng.standard_normal((len(u),d,d),dtype=np.float32))
    rotated=v@(q*np.sign(np.diagonal(diag,axis1=1,axis2=2))[:,None,:])
    two=np.stack([v[:,0],-v[:,0]],axis=1)
    proposals={}
    for tag,x in [('own',v),('rotate',rotated),('pair',two)]:
        a,b,target=district(u,m,x[:,None])
        receipts=truth(x[:,None],u)[:,0]
        j=rng.integers(d+1,size=len(u))
        cash=receipts[np.arange(len(u)),j]
        for e in (0.,.10):
            test=(cash+e*rng.normal(size=len(u)))*TAKE
            proposals[tag,e]=(abs(test-b[:,0])+1.e-7<abs(test-a[:,0])).astype(float)
    sites={}
    for key,x in [('own',v),('rotate',rotated)]:
        sites[key]=district(u,m,np.stack([x,-x],axis=1))
    x,mask=random_menus(rng,len(u),384,d,1.)
    sites['tri']=district(u,m,x)
    return select,v,proposals,sites


def mix(a,b,s):
    return a+s[:,None]*(b-a)


def project(a,b,t):
    delta=b-a
    return ((((t-a)*delta).mean(1))/((delta**2).mean(1).clip(1.e-20))).clip(0.,1.)


def cost(r,t):
    return .5*((r-t)**2).mean(1)


def once(site,mission,lam):
    a,b,y=site
    size=cost(b,a)
    fit=project(a,b,y)
    wrong=cost(b,y)<cost(a,y)
    # All current holders start at a, which corresponds to weight 0 for b.
    t=(1.-lam)*a+lam*y
    prior=lam*.5*np.ones(len(a))
    post=lam*mission
    narrow=cost(a,t)-cost(mix(a,b,(post>.5).astype(float)),t)
    wide=cost(mix(a,b,prior),t)-cost(mix(a,b,post),t)
    # Drawing an endpoint at random from these weights in each review.
    lottery=(post-prior)*(cost(a,t)-cost(b,t))
    return dict(size=size,fit=fit,wrong=wrong,correct=(mission==wrong),
        signal=np.where(wrong,1.-fit,fit),narrow=narrow,wide=wide,
        lottery=lottery,wide_top=cost(mix(a,b,prior),t)-cost(mix(a,b,project(a,b,t)),t),
        pred_n=size*max(0.,lam-.5),pred_w=size*lam**2/4.)


def development(site,target,lam,sequence,fee=0.):
    a,b,y=site
    z=np.zeros(len(a))
    costs=z.copy()
    options=z.copy()
    before=[]
    for use in sequence:
        current=mix(a,b,z)
        t=(1.-lam)*current+lam*target
        e,f=cost(a,t),cost(b,t)
        stand=(f+1.e-13<e).astype(float)
        best=project(a,b,t)
        charges=cost(mix(a,b,best),t)
        pay=(charges+fee+1.e-13<np.minimum(e,f))&(use=='W')
        costs+=pay*fee
        options+=pay
        z=np.where(pay,best,stand)
        before.append(z)
    return z,costs,options,np.stack(before,axis=1)


def ratio(x,where):
    v=(x*where).mean()/where.mean()
    result=v+(pairs(x*where)-v*pairs(where))/where.mean()
    assert abs(result.mean()-v)<1.e-10
    return result


def cohort(work,d,rows,prices,seq,paths):
    select,v,proposals,sites=setup(work,d)
    a,b,y=site=sites['own']
    sig=proposals['own',0.]
    obs=once(site,sig,.4)
    wrong=obs['wrong']
    assert abs(pairs(obs['correct']).mean()-obs['correct'].mean())<1.e-10
    assert abs(pairs(select==4).mean()-(select==4).mean())<1.e-10
    tests=[('appointment',pairs(select==4),'>',.95),
         ('accuracy',pairs(obs['correct']),'>',.95),
         ('active',pairs(obs['correct'].astype(float)-once(
             site,proposals['rotate',0.],.4)['correct']),'>',.10),
         ('weak',pairs(obs['wide']),'>',.002)]
    high=once(site,sig,.9)
    tests.append(('strong',pairs(high['narrow']-high['wide']),'>',.008))
    bought=.5*((obs['pred_w']>.002)&(obs['pred_n']<=.002))+.5*(
        (high['pred_w']<=.025)&(high['pred_n']>.025))
    tests.append(('purchase',pairs(bought),'>',.80))
    for (probe,noise),votes in proposals.items():
        for task,items in sites.items():
            h=once(items,votes,.4)
            rows.append(dict(d=d,probe=probe,noise=noise,task=task,
               owners=len(v),appointed=(select==4).mean(),
               wrong=h['wrong'].mean(),correct=h['correct'].mean(),
               flip=votes.mean(),ideal=h['signal'].mean(),size=h['size'].mean()))
    for task,items in sites.items():
        for lam in (0.,.2,.4,.55,.60,.70,.90,1.):
            g=once(items,sig,lam)
            fee=.002 if lam<.5 else .025
            prices.append(dict(d=d,task=task,lam=lam,price=fee,
                **{k:g[k].mean() for k in ['pred_n','pred_w','narrow','wide','lottery','wide_top']},
                buy_n=(g['pred_n']>fee).mean(),buy_w=(g['pred_w']>fee).mean(),
                net_n=((g['narrow']-fee)*(g['pred_n']>fee)).mean(),
                net_w=((g['wide']-fee)*(g['pred_w']>fee)).mean()))
    for name,target in [('report',mix(a,b,sig)),('perfect',y)]:
        decisions={}
        for schedule in ['WWWN','WWNW','WNWW','NWWW','WN'*16,'W'*12]:
            for fee in [0.,.002,.005]:
                z,spent,num,progress=development(site,target,.2,schedule+'N',fee)
                decisions[schedule,fee]=z
                seq.append(dict(d=d,source=name,sequence=schedule,fee=fee,n=int(wrong.sum()),
                    switched=z[wrong].mean(),harm=z[~wrong].mean(),
                    outlay=spent.mean(),rent=num.mean(),distance=cost(mix(a,b,z),y).mean()))
                if schedule in ['W'*12,'WWNW','WWWN'] and d==2:
                    for k,note in enumerate(schedule+'N'):
                        j=progress[wrong,k]
                        paths.append(dict(source=name,sequence=schedule,fee=fee,date=k+1,
                               kind=note,mean=j.mean(),switched=(j>.5).mean(),done=(j==1.).mean()))
        if name=='report':
            tests.append(('cluster',ratio(decisions['WWWN',0.]-decisions['WWNW',0.],wrong),'>',.85))
            tests.append(('fee',ratio(decisions['W'*12,.002]-decisions['W'*12,.005],wrong),'>',.75))
    if d==2:
        contrasts(work,'passage_tests',tests)


if __name__=='__main__':
    work=Path(sys.argv[1])
    data=[[],[],[],[]]
    for dim in IDS:
        cohort(work,dim,*data)
    for stem,batch in zip(('choices','prices','sequence','paths'),data):
        table(work,'passage_'+stem,batch)
