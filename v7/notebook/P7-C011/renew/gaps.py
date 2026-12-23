"""Ten forecasts plus exploratory endpoint diagnostics in the new development experiment."""
from seniors import *
from hunt import examine,cross,B,mat,create_map,O


def distance(x):
    return pair(x,x).mean(axis=1)/(4*F)


def summary(keys,g):
    spec=roles()
    def work(x):
        return np.stack([scores(c,spec[t],x) for t,c in zip(LABELS,g)],axis=1)
    target=BINS[:,[0,2,1]].T
    p=prob(PROBS)
    v=work(BINS)
    z=v@p.T
    w=work(p@BINS)
    assert max(np.ptp(v,axis=2).max(),np.ptp(w,axis=2).max())<F
    J=cross(z,w)+K*np.eye(3)
    X=cross(w,w)+K*np.eye(3)
    delta=abs(np.linalg.det(B.T@(J-X)@B))
    assert delta.min()>1e-14
    pi,inside,repel,veto,noedge,eig,small,large=examine(J,X)
    skew=(B.T@J@B)
    df=pd.DataFrame(dict(key=keys,batch=(keys-START)//SIZE2,
                binary=distance(v-target),uncertain=distance(w-target@p.T),own=distance(w-z),
                faithful=distance(z-target@p.T),naive=distance(v-z),
                plan_weight=np.sum(g[:,:,5:]**2,axis=(0,2)),
                skew=abs(skew[:,0,1]-skew[:,1,0])/2.,
                interior=inside,repel=repel,boundary=~noedge,wander=repel&noedge,
                minmod=small,radius=pi.min(1)))
    step=create_map(J,X)
    a=np.broadcast_to(np.vstack([np.eye(3),O]),(len(keys),4,3)).copy()
    def diff(m):
        return np.ptp(m,axis=1).max(1)
    for i in range(256):
        a=step(a)
        if i==31:df['range32']=diff(a)
    assert a.min()>-1e-9 and np.max(abs(a.sum(2)-1.))<1e-10
    df['range256']=diff(a)
    df['still']=diff(np.stack([a[:,0],step(a)[:,0]],1))
    df['near']=diff(a)<.01
    df['apart']=diff(a)>.98
    # The normalized gain in decision quality from retaining rather than restoring
    # a judge on new perfect-information offers, evaluated under the current judge.
    pv=cross(v,v)
    delta=a[:,0]-[1,0,0]
    df['keep']=np.einsum('ij,ijk,ik->i',delta,pv,delta)/(4*F)
    assert df.keep.min()>-1e-10
    return df


def forecasts(t):
    r=t.loc[(0,16)]
    s=t.loc[(0,384)]
    u=t.loc[(1,384)]
    return intervals([
        ('binary',r.binary-s.binary,.0012),
        ('uncertain',r.uncertain-s.uncertain,.0004),
        ('own',s.own-r.own,.00003),
        ('near',r.near-s.near,.07),
        ('wide',s.apart-r.apart,.09),
        ('early',s.range32-r.range32,.05),
        ('repel',s.repel,.005),
        ('exposure',s.uncertain-u.uncertain,.00005),
        ('align',s.own-u.own,.00002),
        ('reconcile',s.apart-u.apart,.02)])


def run(src,out):
    out.mkdir(exist_ok=True,parents=True)
    all_tests=[]
    for mode in [0,1]:
        for age in STAGES:
            f=np.load(src/f'scores_{mode}_{age}.npz')
            keys=f['keys']
            assert np.array_equal(keys,START+np.arange(LENGTH*SIZE2))
            df=summary(keys,f['g'].astype(float))
            df['mode']=mode
            df['age']=age
            all_tests.append(df)
    data=pd.concat(all_tests,ignore_index=True)
    t=data.groupby(['mode','age','batch']).mean()
    res=forecasts(t)
    means=t.groupby(level=[0,1]).mean()
    print(res.round(8).to_string(index=False))
    print(means.T.round(8).to_string())
    for n,d in [('contrasts',res),('senior',means.reset_index()),('pairs',t.reset_index()),
                ('unstable',data.loc[data.wander])]:
        d.to_csv(out/(n+'.csv'),index=False,lineterminator='\n',float_format='%.12g')


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
