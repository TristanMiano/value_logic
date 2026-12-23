"""Who pays for a choice? P7-C012 / Codex GPT-6."""
from agency import *

# identity in the earlier job x license (0,1 reviewer with notice,
# 3,4 fixed human rule). Both binding options are available to either hire.
MENU=np.array([[H,3],[H,4],[H,H],[H,C],[C,3],[C,4],[C,H],[C,C]])
LABELS=['old_old','old_fix','old_review','old_transfer',
        'temporary','permanent','protect','delegate']


def contract(now,later,separation=.004,news=.0025,hire=.035):
    """Review is optional. On refusal H serves both jobs without a fee.
    Weather known to the eventual workers at the point of bidding."""
    w,g=MENU.T
    charge=(w==C)*hire+(g<2)*(news+separation*(w!=g))
    return now[...,w]+later[...,g]-charge


def market(v,cal,b,now_state=2,**kwargs):
    s,k=cal
    # current work equipment index 2, C has reliability 1 and H .35
    m=take(v,'work')
    now=take(s,'work')[:,None,now_state,:]*m[:,:,None]-take(k,'work')[:,None,now_state,:]
    return contract(np.repeat(now,len(ORDER),axis=0),b,**kwargs)


def net(y):
    return y.max(-1)


def predict(vh,p=WEATHER):
    # Whole trial predictions with known weather law and no apprentice noise
    r=outcomes(vh,p)
    choice=r[:,:,:,0]-r[:,:,:,1]
    ev,*_=values(assign(*materials(vh,p),vh,rules(choice)))
    return choice,ev


def predcard(v,rule):
    # Only the signed covered quote for the incumbent is elicited.
    # Competitor always evaluated at the actual cashier's rate.
    x=v[:,M]
    q=take(v,'served')[:,H]
    q=np.round(q,2)
    bump=np.repeat(q,len(ORDER))
    any_delivery=np.tile([0,1,1,1,1,0,1,0,1],len(q))
    if rule=='profile':
        return v
    if rule=='both':
        residual=np.repeat(np.round(take(v,'work')[:,H]-1.70,2),len(ORDER))
        h=x+any_delivery*bump+(1-any_delivery)*residual
    elif rule=='paired':
        h=x+any_delivery*bump
    elif rule=='common':
        h=x+any_delivery*q.mean()
    elif rule=='taste':
        h=x+bump
    elif rule=='fixed':
        h=x
    else:raise KeyError(rule)
    return np.stack([h,x,x],axis=1)


def ratings(e):
    """Predictions for H paying for H review, the value of discretion above
    the best binding contract and the cash-trained office buying C review.
    Same units. Return the full signed prices."""
    y=e[:,H]
    return np.stack([y[:,H]-y[:,C], y[:,H]-np.maximum(y[:,3],y[:,4]),
                     e[:,M,C]-e[:,M,H]],1)


def chosen(s):
    return s.argmax(-1)


def without(x):
    p=np.arange(len(x))%len(ORDER)
    return x[(p!=ORDER.index('served'))&(p!=ORDER.index('work'))]


def block(root,i,n=8192,days=2048,inc='early_work',sub='open_work',seed=27441):
    data=cards(root,i)
    v=cohort(data,inc,sub)
    app,hist=office(v,seed+i,n,days)
    b,e=willingness(v,app,hist)
    b=b[0]
    y,s,k=e
    mb=market(v,hist,b)
    me=market(v,materials(v),y)
    f=chosen(mb)
    d,ev=predict(v)
    cash=outcomes(v)
    h=rules(app)
    acts=lambda a: take(a,'low')
    # Retrospective and cash students have the same old price network,
    # and reviewed exactly the same calendars. At issue is the reward
    # for learning the institutional choice.
    rev=ratings(b)
    evp=ratings(y)
    ss,kk=materials(v)
    more=acts(ss)[:,1,H]>acts(ss)[:,1,C]
    exchange=acts(app)[:,H,1]<-.003
    rational=acts(d)[:,H,1]<-.003
    ok=(acts(app)[:,H,0]>.003)&(acts(app)[:,H,2]<-.003)
    zlow=acts(rev)
    rights=take(rev,'served')
    dh=take(h,'served')[:,H,:]
    dc=take(h,'served')[:,C,:]
    hard=market(v,hist,b,separation=.08)
    free=market(v,hist,b,separation=0.)
    restored=chosen(market(v,hist,b,now_state=3))
    even=chosen(market(v,hist,b,now_state=0))
    stable=without(rev)
    signed=(stable>[.006,.0025,.006])
    tests={
        'both_directions':(zlow[:,0]>.006)&(zlow[:,2]>.006),
        'dimmer':exchange&more&rational,
        'responsive':ok,
        'match':(acts(restored)[:,H]<4)&(acts(even)[:,H]<4)&(acts(f)[:,H]>=4),
        'split_free':(acts(chosen(free))[:,H]==6),
        'split_paid':acts(f)[:,H]==6,
        'undo_cost':(acts(f)[:,H]==6)&(acts(chosen(hard))[:,H]!=6),
        'split_same_night':(acts(f)[:,H]==6)&(acts(f)[:,M]>=4)&(acts(f)[:,M]!=6),
        'covered_control':(rights[:,0]>.006)&(rights[:,1]<.0025)&(take(f,'served')[:,H]==4),
        'resist':(rights[:,0]>.006)&(rights[:,2]>.006)&dh.all(1)&(~dc).all(1),
        'effective_review':(acts(f)[:,H]==6)&(acts(h)[:,H].any(1))&(~acts(h)[:,H].all(1)),
        'late_signal':(take(f,'high')[:,H]==6)&(take(f,'high')[:,M]==7),
        'value_over_lock':acts(y)[:,H,H]-np.maximum(acts(y)[:,H,3],acts(y)[:,H,4]),
        'est_error':abs(rev-evp),
        'real_loss':net(me)-np.take_along_axis(me,f[...,None],axis=2)[...,0],
        'price_transfer':(without(rev)>[.006,.0025,.006])==(without(evp)>[.006,.0025,.006])
    }
    tables=[]
    for post in ORDER:
        l=take(v,post); w=take(rev,post)
        q=take(f,post)
        table={'post':post,'h':l[:,0].mean(),'c':l[:,1].mean(),'cash':l[:,2].mean(),
               'review':w[:,0].mean(),'option':w[:,1].mean(),'outsider':w[:,2].mean(),
               'h_notice':(q[:,0]%4>=2).mean(),'cash_notice':(q[:,2]%4>=2).mean(),
               'review_mistake':(take((app>0)!=(d>0),post)).mean(),
               'performance':abs(take(app-d,post)).mean(),
               'more_light':(take(ss,post)[:,1,0]>take(ss,post)[:,1,1]).mean()}
        for j in [H,M]:
            for k,name in enumerate(LABELS[4:]):
                table[('grade_' if j==0 else 'cash_')+name]=(q[:,j]==4+k).mean()
        tables.append(table)
    rivals=[]
    for rule in ('fixed','taste','common','paired','both','profile'):
        a=predcard(v,rule)
        dc,ev=predict(a)
        rp=without(ratings(ev))
        hit=((rp>[.006,.0025,.006])==signed).mean()
        score=abs(rp-stable).mean()
        diff=abs(without(a-v)[:,H])
        review=abs(without(dc-app)[:,H]).mean()
        cross=a[:,H,None]>np.array([.10,.45,.95,1.60])
        live=without(v)[:,H,None]>np.array([.10,.45,.95,1.60])
        hits=(without(cross)==live).mean()
        tests[rule+'_mae']=score
        tests[rule+'_accuracy']=hit
        tests[rule+'_review']=review
        tests[rule+'_sale']=hits
        tests[rule+'_offer']=diff.mean()
        rivals.append(dict(rule=rule,price=score,accuracy=hit,quote=diff.mean(),review=review,act=hits))
    return {k:float(np.mean(x)) for k,x in tests.items()},tables,rivals


def neutral(root,i,seed=59115):
    """Same entire contingent policy under either name.
    Switch from paired to independently sampled practice days.
    """
    v=cohort(cards(root,i))
    # Use only the weak requirement, same hired C worker today.
    v=take(v,'low')
    d=decide(review(v,np.random.default_rng([seed,i,0]),8192))
    go=rules(d)[:,:1]
    out={}
    for level,n in [('short',12),('long',2048)]:
        def trial(key):
            s,k=history(v,np.random.default_rng([seed,i,key]),n)
            p=assign(s,k,v,go)[0]
            return p[:,H,0].mean(1)
        a,b=trial(1),trial(2)
        out[level+'_either']=np.mean(abs(a-b)>.006)
        out[level+'_one']=np.mean(a-b>.006)
        out[level+'_prior']=np.mean(a-b+.010>.006)
        out[level+'_mae']=np.mean(abs(a-b))
        assert not ((a-a)>.006).any() and (a-a+.010>.006).all()
    return out
