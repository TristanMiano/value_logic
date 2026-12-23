"""Exploratory diagnosis of polarization, one-step prices and ways of recalibrating a vote."""
from gaps import *


def tasks(src,mode,age):
    f=np.load(src/f'scores_{mode}_{age}.npz')
    def work(x):
        return np.stack([scores(c,roles()[t],x) for c,t in zip(f['g'].astype(float),LABELS)],axis=1)
    p=prob(PROBS)
    v=work(BINS)
    z=v@p.T
    w=work(p@BINS)
    C=cross(z,w)
    Q=cross(w,w)
    L=C@np.linalg.inv(Q)
    s=np.diagonal(C,axis1=1,axis2=2)/np.diagonal(Q,axis1=1,axis2=2)
    assert s.min()>0.
    h=L@w
    assert abs(cross(z-h,w)).max()<1e-10
    return f['keys'],z,w,s[:,:,None]*w,h


def define(z,w):
    assert np.ptp(w,axis=-1).max()<F
    J=cross(z,w)+K*np.eye(3)
    X=cross(w,w)+K*np.eye(3)
    D=J-X
    E=np.eye(3)
    alt=E[[1,2,0]]
    third=E[[2,0,1]]
    # Negative directional gains in both directions at a vertex
    margin=np.minimum((E@D*(E-alt)).sum(2),(E@D*(E-third)).sum(2))
    vertex=margin>1e-10
    count=vertex.sum(1)
    aa=np.broadcast_to(E,(len(w),3,3)).copy()
    step=create_map(J,X)
    bb=step(aa)
    assert np.array_equal(vertex,np.max(abs(bb-aa),axis=2)<1e-10) or np.max(abs(D))<1e-10
    def loss(b):
        return (pair(b@w-z,b@w-z)+K*np.sum((b-aa)**2,axis=2))/(4*F)
    base=loss(aa)
    edition=loss(bb)
    assert np.max(edition-base)<1e-10
    return vertex,count,base,edition,step


def process(src,mode,age):
    keys,z,w,s,h=tasks(src,mode,age)
    extras=pd.DataFrame(dict(key=keys,mode=mode,age=age,batch=(keys-START)//SIZE2))
    true=BINS[:,[0,2,1]].T@prob(PROBS).T
    def act(name,w1,trace=False):
        v,n,base,loss,step=define(z,w1)
        rates=dict(multi=n>=2,three=n==3,fixed=v.mean(1),cost=base.mean(1),after=loss.mean(1),
                  target=distance(w1-true),move=((base-loss)>1e-10).mean(1),
                  over1=((base-loss)>1e-6).mean(1),over10=((base-loss)>1e-5).mean(1))
        if trace:
            # Use the same four starts as gaps.py and record dominance of exact fixed vertices.
            a=np.broadcast_to(np.vstack([np.eye(3),O]),(len(z),4,3)).copy()
            for i in range(256):a=step(a)
            away=np.ptp(a,axis=1).max(1)>.98
            rates.update(away=away,extra=away&(n<2))
            assert ((n<2)|away).all()
        return {name+'_'+key:val for key,val in rates.items()},loss
    r0,loss=act('ordinary',w,True)
    r1,scalar=act('scalar',s,True)
    r2,perfect=act('matrix',h)
    assert r2['matrix_move'].max()==0
    benefit=loss-perfect
    assert benefit.min()>-1e-10
    # Asymptotic vertex test in the interpolation from the exact estimates.
    D=cross(z-w,z)
    rank=np.diagonal(D,axis1=1,axis2=2)
    E=np.eye(3)
    strict=(np.max(D-E*100,axis=2)<rank-1e-10)
    sm,_,_,_,_=define(z,z+.25*(w-z))
    full,_,_,_,_=define(z,w)
    # affine in the residual scale. Check newly gained and lost vertex optima.
    extra=dict(private=benefit.mean(1), cents10=(benefit>1e-5).mean(1),
         cents100=(benefit>1e-4).mean(1), cents1000=(benefit>1e-3).mean(1),
         fixed_matrix=perfect.mean(1), cheaper=(benefit>1e-10).mean(1),
         fixed_quarter=sm.mean(1), multi_quarter=sm.sum(1)>=2,
         fixed_limit=strict.mean(1),multi_limit=strict.sum(1)>=2,
         lost=(full&~sm).mean(1),added=(sm&~full).mean(1))
    return pd.concat([extras,pd.DataFrame(r0|r1|r2|extra)],axis=1)


def study(src,out):
    frame=pd.concat([process(src,m,a) for m in [0,1] for a in STAGES])
    b=frame.groupby(['mode','age','batch']).mean()
    means=b.groupby(level=[0,1]).mean()
    print(means.T.to_string())
    b.to_csv(out/'repair.csv',lineterminator='\n',float_format='%.12g')
    means.to_csv(out/'routes.csv',lineterminator='\n',float_format='%.12g')


if __name__=='__main__':
    study(Path(sys.argv[1]),Path(sys.argv[2]))
