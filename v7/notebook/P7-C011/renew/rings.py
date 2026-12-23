"""Sensitivity of finite office menus to shared rents. Exploratory, reusing archived judges."""
from score import collection
from houses import *

# Euclidean coordinates in the plane of the three voting shares
B=np.array([[1.,1.],[-1.,1.],[0.,-2.]])/np.sqrt([2.,6.])
O=np.full(3,1/3)
assert np.allclose(B.T@B,np.eye(2)) and np.allclose(O@B,0.)


def mat(q):
    return np.swapaxes(q,-1,-2)


def cross(x,y):
    return 2*(x-x.mean(axis=2,keepdims=True))@mat(y)/32.


def find(z,w,k=K):
    assert np.max(np.ptp(w,axis=2))<F
    J=cross(z,w)+k*np.eye(3)
    T=B.T@J@B
    eig,V=np.linalg.eigh((T+mat(T))*.5)
    assert eig.min()>0.
    U=B@(V/np.sqrt(eig)[:,None,:])
    s=(mat(U)@J@U)[:,0,1]
    U[:,:,1]*=np.where(s<0,-1.,1.)[:,None]
    s=abs(s)
    theta=np.arctan(s)
    # The shortest positive loop and one near the optimal angular increment.
    safe=np.maximum(theta,1e-12)
    n=np.floor(np.pi/safe)+1.
    n0=np.floor(2*np.pi/safe)
    n1=n0+1
    p=np.where(abs(2*np.pi/n0-theta)<abs(2*np.pi/n1-theta),n0,n1)
    R=.95/3/np.linalg.norm(U,axis=2).max(1)
    def margin(angle):
        return R*R/(2*F)*(s*np.sin(angle)-2*np.sin(angle/2)**2)
    unit=U*R[:,None,None]
    assert (np.abs((mat(U)@J@U)[:,0,1]-s)<1e-11).all()
    good=theta>1e-10
    X=cross(w,w)+k*np.eye(3)
    # Compute the rent on any list of points on each ellipse, relative to its center.
    def rent(d):
        return -(np.sum(d*(X@d),axis=1)+2*((O@(X-J))[:,None,:]@d)[:,0])/(4*F)
    ring=np.arange(96)*2*np.pi/96
    samples=rent(unit@np.stack([np.cos(ring),np.sin(ring)]))
    # Check direct appointment gains, for initial angle zero, around all rings.
    angle=2*np.pi/p
    d=unit[:,:,:1]
    f=(unit@np.stack([np.cos(angle),np.sin(angle)],1)[:,:,None])
    a=O+d[:,:,0]
    b=O+f[:,:,0]
    diff=b-a
    current=(a[:,None,:]@z)[:,0]
    def loss(m):
        error=current-(m[:,None,:]@w)[:,0]
        return (pair(error,error)+k*((a-m)**2).sum(1))/(4*F)
    gain=loss(a)-loss(b)+(rent(d)-rent(f))[:,0]
    assert np.max(abs(gain-margin(angle)))<1e-12
    assert (margin(2*np.pi/n)[good]>-1e-14).all()
    assert (margin(2*np.pi/(n-1))[good]<1e-14).all()
    result=pd.DataFrame(dict(eig=eig[:,0],skew=s,shortest=np.where(good,n,0),period=np.where(good,p,0),
                      surplus=np.where(good,margin(angle),0.),rent=np.ptp(samples,axis=1)))
    return result,J,X,unit


def create_map(J,X):
    # No extra rents. Exact one-step maximization on continuous simplex.
    inv=np.linalg.inv(B.T@X@B)
    intercept=(O@(J-X))[:,None,:]@B@inv
    matrix=B.T@J@B@inv
    e=np.eye(3)
    u=e[[1,2,0]]
    d=e-u
    den=np.sum((d@X)*d,axis=2)
    base=np.sum((u@X)*d,axis=2)
    def step(a):
        pred=O+(((a@B)@matrix+intercept)@B.T)
        bad=np.any(pred<0,axis=2)
        if bad.any():
            i,j=np.where(bad)
            x=pred[bad] # find the X-nearest boundary point
            t=np.clip(((x[:,None,:]@X[i]@d.T)[:,0]-base[i])/den[i],0.,1.)
            q=u+t[:,:,None]*d
            err=q-x[:,None,:]
            loss=((err@X[i])*err).sum(2)
            pred[bad]=q[np.arange(len(i)),loss.argmin(1)]
        return pred
    return step


def stress(z,w,key,k=K):
    df,J,X,U=find(z,w,k)
    step=create_map(J,X)
    a=np.broadcast_to(np.vstack([np.eye(3),O]),(len(df),4,3)).copy()
    for i in range(256):
        a=step(a)
        if i==31:
            df['spread32']=np.ptp(a,axis=1).max(axis=1)
    assert a.min()>-1e-10 and np.max(abs(a.sum(2)-1))<1e-10
    df['spread']=np.ptp(a,axis=1).max(axis=1)
    df['still']=abs(step(a)-a).max(axis=(1,2))
    df['key']=key
    return df


def supply(g,ids):
    spec=roles()
    P=prob(PROBS)
    def table(x):
        return np.stack([scores(g[i],spec[i],x) for i in ids],1)
    v=table(BINS)
    z=v@P.T
    plugin=table(P@BINS)
    return z,dict(judge=z,seen=v,facts=plugin,over=1.35*z,
                  leak=z+.05*z[:,[1,2,0]])


def panel(keys,g):
    for ids in [('clear','duty','told'),('clear','past','told'),('clear','duty','held')]:
        z,rules=supply(g,ids)
        for rule,w in rules.items():
            d=stress(z,w,keys)
            if rule in ('judge','over','seen'):
                assert d['skew'].max()<1e-10
            d['rule']=rule
            d['panel']='.'.join(ids)
            yield d


if __name__=='__main__':
    df=pd.concat(panel(*collection(BASE/'tables'/'offices.npz')),ignore_index=True)
    out=Path(sys.argv[1])
    out.mkdir(parents=True,exist_ok=True)
    df.to_csv(out/'rings.csv',index=False,lineterminator='\n',float_format='%.10g')
    d=df.groupby(['panel','rule'])
    print(d[['skew','shortest','period','surplus','rent','spread','still']].median().to_string())
    print(d[['surplus','still']].max().to_string())
