"""Independent decision, projection, reversal and optimal-control checks."""
from mandate import *
from itertools import product


def grid():
    g=np.random.default_rng(8414)
    for v in range(12):
        s,p = g.normal(size=2)
        e=g.uniform(-1,1)
        x=-64+128*(np.arange(1000000)+.5)/1000000
        pay = s+x+e
        want = pay>0
        for err,do in [((s-p)**2,x+e+p>0),(e**2,x+s>0)]:
            loss = np.mean(abs(pay)*(want^do))
            assert abs(256*loss-err)<.001


def plan():
    g=np.random.default_rng(25)
    for _ in range(8):
        t=6
        x=np.linalg.qr(g.normal(size=(t+1,8,4)))[0]
        gram=np.einsum('ibj,kbc->ikjc',x,x)
        a=g.normal(size=(4,1))
        a/=np.linalg.norm(a)
        origin=(x[0]@a).ravel()
        s,r=offers(a,gram)
        news,bill=g.uniform(.05,1.5),g.uniform(.02,.2)
        def loss(u,v):
            return np.sum((u-v)**2)
        def charge(u,k,tag):
            commit=[u,x[k]@(x[k].T@u),np.zeros_like(u)]
            price=[news,bill,0.]
            a=np.array([loss(z,u)+p for z,p in zip(commit,price)])
            b=[loss(z,origin)+p for z,p in zip(commit,price)]
            return commit[tag],b[tag],a[tag]-min(a),a,b
        measured=[]
        for choices in product(range(3),repeat=t):
            u=origin
            gross=toll=0.
            for k,tag in enumerate(choices):
                u,v,c,_,_=charge(u,k+1,tag)
                gross+=v
                toll+=c
                if tag==2:
                    gross+=t-k-1
                    break
            measured.append([gross/t,(gross+toll)/t])
        low=np.min(measured,0)
        seq=[]
        for rival in range(2):
            u=origin
            total=0.
            for k in range(1,t+1):
                loc,pre=charge(u,k,0)[-2:]
                i=np.argmin(loc if rival==0 else pre)
                u,v,_,_,_=charge(u,k,i)
                total+=v
                if i==2:
                    total+=t-k
                    break
            seq.append(total/t)
        v,choose=exact(s,r,news,bill)
        np.testing.assert_allclose([*low,*seq],v[:,0],atol=1.e-9)
        # forced trajectory retained within one space
        r0=np.broadcast_to(gram[0,0],gram.shape)
        power,err=offers(a,r0)
        assert abs(power-1.).max()<1.e-12 and abs(err).max()<1.e-12


def turn():
    t=64
    theta=np.linspace(0,np.pi,t+1)
    x=np.column_stack((np.ones(2),[1.,-1.]))/2**.5
    bases=(x@np.stack((np.cos(theta),np.sin(theta)))).T
    u=bases[0]
    for v in bases[1:]:
        a=(v@u)*v
        assert np.sum((a-u)**2)+.01<min(.1,u@u)
        u=a
    assert (u<0).all()
    np.testing.assert_allclose(-u,bases[0]*np.cos(np.pi/t)**t)


def actual(work):
    for n in (8,12):
        base=work/'chain'/str(n)/'1'
        y=panels(base)
        basis,_=coordinates(base,0,np.float64)
        next,_=coordinates(base,1,np.float64)
        for a,b in zip(basis,next):
            w=np.linalg.lstsq(a[:TAUGHT],y[:TAUGHT,:2],rcond=1.e-6)[0]
            fit=a@w
            res=np.linalg.lstsq(b[:SEEN],fit[:SEEN],rcond=1.e-6)[0]
            np.testing.assert_allclose(res,b[:SEEN].T@fit[:SEEN],atol=1.e-8)
    print('Uniform thresholds, exhaustive schedules, archive projections, fixed copies and reversal pass')


if __name__=='__main__':
    grid()
    plan()
    turn()
    actual(Path(sys.argv[1]))
