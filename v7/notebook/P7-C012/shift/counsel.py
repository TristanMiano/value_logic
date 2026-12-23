"""P7-C012, Codex (GPT-6). Shop for a successor, advice, or a census."""
from mixed import cash, performance
from paid import *
from copy import deepcopy

HOME=16384
SMALL=192
MANY=8192
TRIAL=16384
HIRE=.00030
ADVICE=.00045


def mass(rng,u,g,h,n):
    # A single batch of n visits. A site's additional practice or weight
    # in the objective is a power of that site's empirical frequency.
    return g*norm(counts(rng,u,n))**h


def ratios(o,d,tick=.002):
    # Send only prices. The translator is told neither the relative
    # money values, actual frequencies, nor powers of the two offices.
    base,turn=[read(x,tick)[0] for x in o]
    old,rotate,now=[read(x,tick)[0] for x in d]
    dx=rotate-old
    dy=turn-base
    slope=((dx*dy).sum(1)/np.maximum(1.e-10,(dx*dx).sum(1))).clip(.25,2.)
    change=now-old
    def rule(h):return pairbid(norm(spread(base+h*change)))
    return slope,rule


def trial(seed,m=32,review=TRIAL):
    r=np.random.default_rng(seed)
    draw=lambda:np.exp(r.uniform(-.85,.85,(m,N)))
    p=norm(draw())
    q=norm(draw()) # new unannounced traffic
    g=draw()
    b=draw()
    h=r.uniform(1.,2.,(m,1))
    cols=[]
    for traffic in [p,p@TURN]:
        cols.append(mass(r,traffic,g,h,HOME))
    local=counts(r,q,SMALL)
    best=counts(r,q,MANY)
    cols.extend([g*norm(local)**h,g*norm(best)**h])
    # Each teacher saw exactly the same foreign records. Even the drift
    # comparison is matched on visit counts. The fits have independent starts.
    ref,rot=[norm(counts(r,u,HOME)) for u in (p,p@TURN)]
    high,low=norm(best),norm(local)
    # Unrelated priorities, same priorities but extra practice, and
    # an identical mandate. A fourth office changes priorities across time.
    for k in [b,g]:
        cols.extend([k*ref**2,k*rot**2,k*high**2,k*low**2])
    cols.append(draw()*high**2)
    y,_=learn(seed+1321000,np.concatenate(cols))
    base,rotated,keep,aligned,d0,d1,d2,d3,c0,c1,c2,c3,drift=np.split(y,len(cols))
    o=(base,rotated)
    s,f=ratios(o,(d0,d1,d2))
    _,weak=ratios(o,(d0,d1,d3))
    _,similar=ratios(o,(c0,c1,c2))
    _,changed=ratios(o,(d0,d1,drift))
    ams=lambda v:read(v)[0]
    r1=pairbid(norm(spread(ams(base)+(ams(d2)-ams(d0))*(h/2.))))
    # Matched raw records and known current mission, strongest benchmark.
    raw=pairbid(g*high**h)
    # Offer the office (on copies) its own current worker, the outside
    # worker, a calibrated advice service or alternate menus.
    # A stronger right to query the panel. At unchanged pay conversion,
    # one unit conditional on site i reveals that site's effective mass.
    # Replicate precisely the same calendar of site visits as cash().
    check=deepcopy(r)
    census=np.stack([np.bincount(check.choice(N,review,p=a),minlength=N) for a in q])
    probe=pairbid(census*g*q**(h-1))
    menus=[keep,d2,f(s[:,None]),f(1.),f(.75),r1,raw,aligned,weak(s[:,None]),
           drift,changed(s[:,None]),c2,similar(ratios(o,(c0,c1,c2))[0][:,None]),
           probe,pairbid(g*q**h)]
    menu=np.stack(menus,1)
    value=performance(menu,norm(g*q**h))
    observed,_=cash(r,q,g*q**(h-1),np.ones_like(q),menu,n=review)
    assert abs((performance(menu,norm(g*q**h))[:,-1]-value.max(1))).max()<1.e-12
    # One shared validation panel judges all bids, including the incumbent.
    # Training records and individual payment data are unavailable to the
    # purchaser. Compare offers using the observed mean scores only.
    exact=value-value[:,0:1]
    actual=observed-observed[:,0:1]
    row=np.arange(m)
    stats={'slope':s,'err':abs(s-h[:,0]/2.),'latent':h[:,0]/2.}
    for j,k in enumerate(['local','other','adapt','copy','center','oracle','raw',
                          'peer','weak','drift','move','family','read_family','probe','ideal']):
        stats['loss_'+k]=exact[:,-1]-exact[:,j]
        stats['gain_'+k]=exact[:,j]
        stats['sample_'+k]=actual[:,j]
        stats['price_'+k]=mae(menu[:,j],menu[:,-1])
    def vote(label,picks,fees):
        costs=np.asarray(fees)
        x=exact[:,picks]-costs
        z=actual[:,picks]-costs
        i=z.argmax(1)
        a=x.argmax(1)
        for j,k in enumerate(picks):
            stats[f'{label}_{j}']=i==j
            stats[f'{label}_ideal{j}']=a==j
        gain=x[row,i]
        stats[label+'_net']=gain
        stats[label+'_ceiling']=x.max(1)
        stats[label+'_match']=a==i
        stats[label+'_loss']=gain<0
        stats[label+'_selected']=np.array(picks)[i]
    vote('other',[0,1],[0,HIRE])
    vote('learn',[0,1,2],[0,HIRE,ADVICE])
    vote('same',[0,11,12],[0,HIRE,ADVICE])
    vote('close',[0,11],[0,HIRE])
    vote('aligned',[0,7,2],[0,HIRE,ADVICE])
    vote('change',[0,9,10],[0,HIRE,ADVICE])
    vote('evidence',[0,1,2,6],[0,HIRE,ADVICE,HIRE])
    vote('tickets',[0,1,2,13],[0,HIRE,ADVICE,ADVICE])
    vote('small',[0,8],[0,ADVICE])
    vote('naive',[0,1,3],[0,HIRE,ADVICE])
    vote('constant',[0,1,4],[0,HIRE,ADVICE])
    vote('bind',[0,1,1],[0,HIRE,ADVICE])
    vote('translate',[0,2],[0,ADVICE])
    stats['switch']=(stats['close_1']&stats['same_2'])
    stats['separate']=(stats['other_0']&stats['learn_2'])
    stats['cash_loss']=(stats['change_2']&(exact[:,10]<ADVICE))
    stats['seek']=stats['learn_2']&stats['change_0']
    stats['same_or_better']=(exact[:,13]>=exact[:,2])
    stats['earnings_only']=exact[:,13]-ADVICE
    stats['raw_only']=exact[:,6]-HIRE
    stats['counsel_only']=exact[:,2]-ADVICE
    return stats


if __name__=='__main__':
    d=trial(358744,128)
    for k,x in d.items():
        if any(k.startswith(s) for s in ['gain_','loss_','price_','sample_']):
            if k.startswith('loss_'):print(k,round(x.mean(),7))
        elif not any(v in k for v in ['ideal','selected','ceiling','match','_loss']):
            print(k,round(x.mean(),7))
