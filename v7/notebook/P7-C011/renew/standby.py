"""Remove only a share not used anywhere on the original path, a single deletion at a time."""
from constitution import *


def trajectory(z,w,bins,N):
    a=bins/N
    L=w[:,1]-w[:,0]
    u=pair(L,L)[:,None]
    v=pair(L,z[:,0]-w[:,0])[:,None]
    j=pair(L,z[:,1]-z[:,0])[:,None]
    c0=(u*a*a-2*v*a)/(4*F)
    d0=-2*j*a/(4*F)
    C=np.zeros_like(c0)
    D=C.copy()
    mask=np.zeros_like(c0,dtype=np.int64)
    for h in range(1,13):
        cost=(c0+C)[:,None,:]+(d0+D)[:,None,:]*a[:,None]
        opt=cost.argmin(2)
        def update(x):return np.take_along_axis(x,opt,axis=1)
        C=update(c0+C)
        D=update(d0+D)
        mask=update(mask|(1<<bins))
        if h in (1,2,3,4,8,12):
            yield -C[:,0]/h,mask[:,0]


def run(z,w,N):
    full=np.arange(N+1)
    values,used=map(np.stack,zip(*trajectory(z,w,full,N)))
    gains=[]
    for i in range(1,N):
        now,_=map(np.stack,zip(*trajectory(z,w,full[full!=i],N)))
        gains.append(np.where((used&(1<<i))==0,now-values,0))
    effects=np.stack(gains)
    assert abs(effects[:,0]).max()<1e-12 and effects[:,1].min()>-1e-12
    return effects


def test(src):
    x=np.load(src/'families.npz')
    g,u,_=x['g'].astype(float)
    v,z,m=levels(g,roles()['clear'],u,roles()['duty'],prob(PROBS))
    for tag,w in [('seen',v),('over',1.35*z),('facts',m)]:
        for N in (8,16):
            d=np.concatenate([run(z[i:i+256],w[i:i+256],N) for i in range(0,len(g),256)],2)
            for j,h in enumerate([1,2,3,4,8,12]):
                p=d[:,j]
                yield dict(rule=tag,n=N,jobs=h,gain=(p.max(0)>1e-5).mean(),harm=(p.min(0)< -1e-5).mean(),
                       both=((p.max(0)>1e-5)&(p.min(0)< -1e-5)).sum(),
                       best=p.max(),worst=p.min(),best_key=x['keys'][p.max(0).argmax()],
                       worst_key=x['keys'][p.min(0).argmin()],deleted=p.min(1).argmin()+1)


if __name__=='__main__':
    src,out=map(Path,sys.argv[1:])
    d=pd.DataFrame(test(src))
    print(d[(d.jobs.isin([2,3,12]))].round(7).to_string(index=False))
    d.to_csv(out/'unspent.csv',index=False,lineterminator='\n',float_format='%.12g')
