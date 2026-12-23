"""Public reviewer and standing order. Three markets with a change in the last market."""
from authority import *

STAFF=np.arange(-20,21)*.025


def score(plan,cont,f,W,n,day2,front,temp):
    # payoffs tensor with trailing (standing w, rival retained r)
    cash,opp=cont
    # leading axis is the plan index; plan[j][plan_id, standing, rival] is the hired person in state j.
    future=np.zeros(plan[0].shape,dtype=float)
    other=day2[None,:,:].copy()+np.zeros_like(future)
    for hired,u in zip(plan,f):
        future+=u.revenue[hired,n[None,None,:]]/len(f)
        future-=temp*(hired!=W)/len(f)
        other+=u.revenue[n[None,None,:],hired]/len(f)
    r=choose(other,len(n)//2)
    I=np.arange(r.shape[0])[:,None]
    J=n[None,:]
    found=front[None,:]+cash[J,r]+future[I,J,r]
    rival=opp[None,:]+other[I,J,r]
    return found,rival,r


def agenda(worlds,members=STAFF,perm=.00025,temp=.000125,review=.00025,script=.000125,layer=True):
    # Exactly two equally likely final states. Prices are the same to write known and unknown worker tables.
    A=members
    z=len(A)//2
    n=np.arange(len(A))
    assert len(worlds)==3 and A[z]==0.
    o,u,v=[auction(w,A) for w in worlds]
    f=[u,v]
    k,y,c2,a2=calendar(o,A,perm,temp,layer)
    front=o.revenue[k,z]-earnings(perm,A)-temp*(k!=n)
    opp=o.revenue[z,k]
    W=n[None,:,None]
    def evalplans(p):
        return score(p,(a2,opp),f,W,n,c2,front,temp)
    # Independent day-three authority. Studio observer knows who chooses it.
    P=[exercise(h,A,temp) for h in f]
    pay,rpay,r=evalplans(P)
    net=pay-earnings(review,A)[:,None]
    m,w=np.unravel_index(net.argmax(),net.shape)
    br=r[m,w]
    retain=net[z,:].max()
    bought=net[m,w]
    realized=[a[m,w,br] for a in P]
    noedit=[a[z,w,br] for a in P]
    def hire(l,x):
        return f[l].revenue[x,br]-temp*int(x!=w)
    loss=np.mean([hire(l,noedit[l])-hire(l,realized[l]) for l in [0,1]])
    assert loss>-1.e-10
    # Can the same decisions be installed directly as instructions?
    # Every pair of worker choices, dependent on weather, not the rival.
    msize=len(A)
    i1,i2=np.meshgrid(n,n,indexing='ij')
    orders=[np.broadcast_to(x.ravel()[:,None,None],(msize**2,msize,msize)) for x in (i1,i2)]
    written,_,resp=evalplans(orders)
    written-=script
    i=np.arange(msize)*(msize+1)
    pair=realized[0]*msize+realized[1]
    anyfixed=max(retain,written[i,:].max())
    weather=max(retain,written.max())
    # A fair coin independent of the market can randomize the instruction
    # without carrying any information. Integrate over both market draws.
    from dataclasses import replace
    mixed=replace(u,revenue=(u.revenue+v.revenue)*.5)
    by_coin,_,_=score(orders,(a2,opp),[mixed,mixed],W,n,c2,front,temp)
    coin=max(retain,by_coin.max()-script)
    assert coin>=anyfixed-1.e-9
    # Rival's best attainable cash on every unused r after the founder commits
    # to penalize that r hardest in BOTH final markets. Lexicographic ties as in choose.
    # Optimize both intended service workers together.
    need=c2+.5*(u.revenue.min(axis=1)+v.revenue.min(axis=1))[None,:]
    best,best_tuple=-np.inf,None
    for b in n:
        floors=need.copy()
        floors[:,b]=-np.inf
        allr=c2[:,b,None]+.5*(u.revenue[b,i1.ravel()]+v.revenue[b,i2.ravel()])[None,:]
        if b==z:
            feasible=allr>=floors.max(axis=1)[:,None]-1.e-11
        else:
            feasible=allr>floors[:,z,None]+1.e-11
            floors[:,z]=-np.inf
            if b>0:
                feasible&=allr>floors[:,:b].max(axis=1)[:,None]
            if b+1<msize:
                feasible&=allr>=floors[:,b+1:].max(axis=1)[:,None]
        val=(front+a2[:,b])[:,None]-script+.5*(u.revenue[i1.ravel(),b]+v.revenue[i2.ravel(),b])[None,:]
        val-=.5*temp*((n[:,None]!=i1.ravel()[None,:])*1.+(n[:,None]!=i2.ravel()[None,:]))
        val[~feasible]=-np.inf
        p1,p2=np.unravel_index(val.argmax(),val.shape)
        if val[p1,p2]>best:
            best=val[p1,p2]
            best_tuple=p1,b,i1.ravel()[p2],i2.ravel()[p2]
    assert best>=max(pay.max()-script,written.max())-1.e-10
    aw,ar,ai,aj=best_tuple
    plan=[h.revenue.argmin(axis=1) for h in f]
    plan[0][ar]=ai
    plan[1][ar]=aj
    cert=[np.broadcast_to(x[None,None,:],(1,msize,msize)) for x in plan]
    known,_,assigned=evalplans(cert)
    assert abs(known[0,aw]-script-best)<1.e-10 and assigned[0,aw]==ar
    return dict(review=A[m],stay=A[w],job=A[k[w]],follow=A[y[w,br]],opponent=A[br],
                zeroR=A[r[z,w]],benefit=bought-retain,retained=retain,paid=bought,
                tied=net.diagonal().max(),carrier=net[m,w],licensed=rpay[m,w],
                lost=loss,end1=A[realized[0]],end2=A[realized[1]],
                forgone1=A[noedit[0]],forgone2=A[noedit[1]],shadow=resp[pair,w]!=br,
                coin=coin,fix=anyfixed,learn=weather,unlimited=max(retain,best),
                policy=written[pair,w],frozen=A[resp[pair,w]],threat=A[ar],change=A[aw])


def calendar_cases(w):
    return dict(flat=[w,w,w],
                storms=[w,Market(.48*w.g,.69*w.beta),Market(1.52*w.g,1.31*w.beta)],
                switch=[w,Market(.48*w.g,1.31*w.beta),Market(1.52*w.g,.69*w.beta)])


def panel_weather(keys,A=STAFF):
    from seasons import generated
    return pd.DataFrame([dict(key=key,name=tag,**agenda(s,A)) for key in keys
        for tag,s in calendar_cases(generated(key)).items()])


def preview(d):
    return d.assign(adopt=d.review>0,bid=d.benefit>.000001,above=d.paid>d.fix+1.e-10,
                    table=d.paid>d.learn+1.e-10,changed=d.opponent!=d.zeroR,agile=d.end1!=d.end2,
                    gap=d.paid-d.fix,more=d.learn-d.fix).groupby('name').mean().T


if __name__=='__main__':
    d=panel_weather(range(24))
    d.to_csv(Path(sys.argv[1])/'weather.csv',index=False,lineterminator='\n')
    print(preview(d).round(6))
