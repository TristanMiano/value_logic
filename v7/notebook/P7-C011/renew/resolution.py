"""How much of the single-job quote does an observer actually need?"""
from ballot_price import *


def price(b,c,omit):
    # normalized loss=(x-b-lambda*a)^2, use b as the observed continuous quote
    u=np.arange(17)
    if omit:u=u[u!=10]
    paths=np.empty((len(b),len(u),0),int)
    for i in range(12):
        paths=np.concatenate([np.broadcast_to(u[None,:,None],(len(b),len(u),1)),paths],2)
        sums=paths.sum(2)/16
        sq=(paths**2).sum(2)/256
        rows=sq[:,None]-2*sums[:,None]*(b[:,None,None]+(20/27)*u[None,:,None]/16)
        best=rows.argmin(2)
        paths=paths[np.arange(len(b))[:,None],best]
    seq=paths[:,0]
    return np.mean((seq/16-b[:,None])**2,axis=1)*c,(seq==10).any(1)


def check(b,g):
    # g is the observed one-job surplus from using b instead of zero.
    c=g/(b*b)
    x,used=price(b,c,False)
    y,_=price(b,c,True)
    return np.where(used,0,np.where(x-y>1e-5,1,np.where(x-y< -1e-5,-1,0))),x-y


def run_table(src,out):
    g,u,_=np.load(src/'families.npz')['g'].astype(float)
    v,z,m=levels(g,roles()['clear'],u,roles()['duty'],prob(PROBS))
    w=1.35*z
    b,_,t=law(z,w,0.)
    assert b.min()>.005 and b.max()<1
    gain=t*b*b/(4*F)
    truth,fee=check(b,gain)
    for drop in [False,True]:
        grid=np.arange(17)
        if drop:grid=grid[grid!=10]
        delta,mask=list(trajectory(z,w,grid,16))[-1]
        if not drop:
            base=delta
            used=(mask&(1<<10))!=0
        else:
            assert abs(delta-base-fee).max()<1e-11
            assert np.array_equal(truth,np.where(used,0,np.where(delta-base>1e-5,1,np.where(delta-base< -1e-5,-1,0))))
    table=[]
    for digits in [2,3,4,5]:
        x,p=check(b.round(digits),gain)
        table.append(dict(digits=digits,right=(x==truth).mean(),opposed=(x*truth<0).mean(),
                        mean_abs=abs(p-fee).mean(),worst=abs(p-fee).max()))
    d=pd.DataFrame(table)
    print(d.to_string(index=False))
    d.to_csv(out/'precision.csv',index=False,lineterminator='\n',float_format='%.12g')


if __name__=='__main__':
    run_table(Path(sys.argv[1]),Path(sys.argv[2]))
