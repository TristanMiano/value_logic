"""P7-C009. Can two kinds of equally accurate feedback repair both errors?"""
from credit import (np,sys,Path,table,grade,check_finite,frozen,prepare,table_of_offers,
                    deck,initial,follow,predict,valuation,radius,WIDTHS)

MIX=(0,1024,2048,3072,3584,4096)


def one(seed,out,width):
    render=prepare(frozen(out,seed,width),seed,('panel',))
    p=table_of_offers(seed)
    h=render(p)
    hi,lo=deck(seed,h,p,'complete')
    start=initial(seed,render,2,'complete',0.)
    w=np.stack([follow(seed,r,start,h,p,hi,lo,mixes=MIX) for r in range(2)],3)
    full=h[:,:,[1]]
    pred,old=predict(full,w,0.)
    q=pred[...,1]
    centers=np.stack([q[...,0],q[...,1:].mean(-1)],-1)
    prices=np.concatenate([.8*old[...,:2,:2],centers[...,None]],-1)
    rho=radius(prices)
    data=dict(tolerance=rho,gap=abs(prices[...,0,:]-prices[...,1,:]).max(-1)*.5,
              personal=radius(prices[...,:1,:]),fit=rho<=.05,weight=old[...,:2,3].mean(-1),
              both=(q[...,:2]>.02).all(-1),loss=.145*(q[...,:2]>.02).mean(-1))
    for d in (.125,.25,.375):
        values=[]
        for j in (0,1):
            v=w[:,:,:,j]
            a=valuation(full,v,.5,.5,.5,.75,j,False)
            b=valuation(full,v,d,.5,0.,.75+.5*d,-j,False)
            values.append(a-b)
        x=np.stack(values,-1)
        if d==.25:
            np.testing.assert_allclose(x,q[...,:2],atol=1e-11,rtol=0.)
        tag=str(int(1000*d))
        data['fee'+tag]=(x>.02).mean(-1)
        data['regret'+tag]=.5*((x.clip(-.5,.5)+.5*d)**2).mean(-1)
    # Post-test. Average regret for every ordered pair of quarter grids.
    # Include two opposite orientations of the appointing bid.
    stamps=np.stack([np.zeros_like(old[...,0,2]),old[...,1,2],-old[...,1,2]],-1)
    def response(d,b,c):
        f=.5+.5*(d+b-c)
        vals=[valuation(full,w[:,:,:,j],d,b,c,f,0,False) for j in (0,1)]
        return np.stack([vals[0],vals[1],vals[1]],-1),f
    def pairs(tag,prices):
        a,y=map(np.stack,zip(*(response(*p) for p in prices)))
        x=a[:,None]-a[None,:]+stamps
        correct=(y[:,None]-y[None,:])[:,:,None,None,None,None]
        cost=.5*(x.clip(-.5,.5)-correct)**2
        role=cost.mean((0,1))
        data[tag+'buyer']=role[...,0]
        data[tag+'hire']=role[...,1:].mean(-1)
        data[tag+'mean']=.5*(data[tag+'buyer']+data[tag+'hire'])
    ds=np.arange(5)*.25
    pairs('ind',[(d,b,d*b) for d in ds for b in ds])
    pairs('any',[(d,b,c) for d in ds for b in ds for c in ds if max(0,d+b-1)<=c<=min(d,b)])
    # Further exploratory check. Best individual affine fit over ALL pairs.
    axes=[(0,0,0),(1,0,0),(0,1,0),(1,1,1)]
    points=axes+[(.5,.5,.5),(.5,.5,0.)]
    values=np.stack([response(*x)[0][...,:2] for x in points],-1)
    J=old[...,:2,1]-old[...,:2,0]+.5*old[...,:2,3]
    bridge=values[...,:4]-.125*J[...,None]*np.array([1,-1,-1,1])
    a0,a1,b0,b1=np.moveaxis(values[...,:4],-1,0)
    np.testing.assert_allclose(.5*(a0+b1)-values[...,4],J*.25,atol=1.e-10)
    np.testing.assert_allclose(.5*(a1+b0)-values[...,5],-J*.25,atol=1.e-10)
    least=abs(J)*.25
    difference=.5*np.ptp(values[...,0,:]-values[...,1,:],axis=-1)
    lower=np.maximum(rho,np.maximum(least.max(-1),difference))
    upper=least.max(-1)+.5*np.ptp(bridge[...,0,:]-bridge[...,1,:],axis=-1)
    assert np.all(upper+1e-11>=lower)
    data.update(widebuyer=least[...,0],widehire=least[...,1],
                widelower=lower,wideupper=upper,widepossible=lower<=.05,
                widesure=upper<=.05,widepersonal=least[...,0]<=.05)
    return {k:a.mean((1,2)) for k,a in data.items()}


def run(out):
    keys=np.arange(452000,452192)
    grid=[one(key,out,w) for key in keys for w in WIDTHS]
    d={k:np.stack([z[k] for z in grid]).reshape(len(keys),2,len(MIX)) for k in grid[0]}
    check_finite(*d.values())
    rows=[]
    for i,j in np.ndindex(2,len(MIX)):
        rows.append(dict(width=WIDTHS[i],overlap=MIX[j],**{k:x[:,i,j].mean() for k,x in d.items()}))
    table(out,'mix_wide',[{k:v for k,v in r.items() if k.startswith('wide') or k in ('overlap','width')} for r in rows])
    rows=[{k:v for k,v in r.items() if not k.startswith('wide')} for r in rows]
    grid_rows=[{k:v for k,v in r.items() if k.startswith(('ind','any')) or k in ('overlap','width')} for r in rows]
    table(out,'mix_grid',grid_rows)
    table(out,'mix',[{k:v for k,v in r.items() if not k.startswith(('ind','any'))} for r in rows])
    checks=[]
    for j,width in enumerate(WIDTHS):
        def v(k,n=3072):
            return d[k][:,j,MIX.index(n)]
        def ask(k,z,t):
            checks.append((k+str(width),z,'>',t))
        ask('vs_overlap',v('tolerance',4096)-v('tolerance'),.012)
        ask('vs_independent',v('tolerance',0)-v('tolerance'),.020)
        ask('gap',v('gap',4096)-v('gap'),.020)
        ask('personal',v('personal',0)-v('personal'),.025)
        ask('fit',v('fit'),.90)
        ask('gain',v('loss',0)-v('loss'),.10)
    grade(out,'mix_tests',checks,keys)


if __name__=='__main__':
    run(Path(sys.argv[1]))
