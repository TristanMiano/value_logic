"""Targeted search for a unique, repelling fixed point of unaided review."""
from rings import *


def examine(J,X):
    R=J-X
    # Solve a RB = 0, a 1 = 1
    H=R@B
    v=np.linalg.solve(mat(B.T@H),-(O@H)[:,:,None])[:,:,0]
    pi=O+v@B.T
    assert np.max(abs(pi[:,None,:]@H))<1e-10
    M=(B.T@J@B)@np.linalg.inv(B.T@X@B)
    eig=np.linalg.eigvals(M)
    low=abs(eig).min(axis=1)
    high=abs(eig).max(axis=1)
    middle=(pi.min(1)>1e-4)
    unstable=middle&(low>1.00001)
    # At a boundary fixed point, a's current positive components tie
    # and no omitted component beats them.
    points=~np.any((R.max(2)-np.diagonal(R,axis1=1,axis2=2))<1e-8,axis=1)
    edge=points.copy()
    for i,j,t in [(0,1,2),(1,2,0),(2,0,1)]:
        d=R[:,:,i]-R[:,:,j]
        y=-d[:,j]/(d[:,i]-d[:,j])
        f=R[:,:,t]-R[:,:,j]
        diff=y*f[:,i]+(1-y)*f[:,j]
        edge &= ~((y>=0.)&(y<=1.)&(diff<1e-8))
    return pi,middle,unstable,points,edge,eig,low,high


def form(rng,g,n,orders,probs=PROBS):
    p=prob(probs)
    spec=roles()
    # Use independently drawn keys for three different jobs.
    ids=rng.integers(0,BLOCK*QSIZE,(n,3))
    def tbl(input):
        return np.stack([scores(g[k],spec[k],input)[ids[:,j]] for j,k in enumerate(orders)],1)
    z=tbl(BINS)@p.T
    w=tbl(p@BINS)
    return ids,z,w


def draws(keys,g):
    rng=np.random.default_rng(123806)
    for which in ['clear','past']:
        for other in ['told','held','task']:
            panel=(which,'duty',other)
            for e in [PROBS,np.full(5,.25),np.full(5,.4)]:
                ids,z,w=form(rng,g,10000,panel,e)
                yield panel,e,keys[ids],z,w


def scout(out):
    store=[]
    for panel,e,ids,z,w in draws(*collection(BASE/'tables'/'offices.npz')):
        J=cross(z,w)+K*np.eye(3)
        X=cross(w,w)+K*np.eye(3)
        pi,middle,unstable,nop,nob,eig,low,high=examine(J,X)
        measure=unstable&nob
        nums=[int(x.sum()) for x in (middle,unstable,nop&unstable,measure)]
        print('.'.join(panel),e[0],nums,flush=True)
        for i in np.where(measure)[0]:
            store.append(dict(panel='.'.join(panel),noise=e[0],key0=ids[i,0],key1=ids[i,1],key2=ids[i,2],
                        modulus=low[i],radius=pi[i].min(),angle=np.angle(eig[i,0]),index=i))
    if store:
        df=pd.DataFrame(store)
        df.to_csv(out/'hunt.csv',index=False,lineterminator='\n',float_format='%.12g')
        print(df.nlargest(4,'modulus').to_string(index=False))


if __name__=='__main__':
    scout(Path(sys.argv[1]))
