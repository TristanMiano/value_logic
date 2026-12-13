"""Examples stressing T154–T158. No asymptotic conclusion is inferred from these runs."""
import numpy as np
from scipy.fft import dctn,idctn

rng=np.random.default_rng(814454)


def legal(d=2,n=120):
    return rng.dirichlet(np.full(d+2,.2),size=n)[:,:d+1]


def quote(P,z):
    X=np.asarray(z)
    return (P[:,0]+X@P[:,1:].T).max(-1)


def grid(M,P):
    # Entire Bellman table used only to audit constructed labels.
    g=np.arange(M+1)
    xy=np.stack(np.meshgrid(g,g,indexing="ij"),axis=-1)/M
    f=quote(P,xy)
    # Four-corner lottery by two rounds of resolution on each axis.
    a,b=xy[...,0],xy[...,1]
    A=(1-a)*f[0,0]+a*f[-1,0]
    B=(1-a)*f[0,-1]+a*f[-1,-1]
    v=(1-b)*(A-f[:,[0]])+b*(B-f[:,[-1]])+((1-b)*f[:,[0]]+b*f[:,[-1]]-f)
    assert np.max(abs(v-((1-b)*A+b*B-f)))<1e-13
    assert v.min()>-1e-13
    def slopes(values,labels):
        p=2/M
        s=np.arange(M)
        direction=1-2*(s>=M//2)
        i=s+(direction<0)
        j=i+direction
        k=i+direction*(M//2)
        assert np.max(abs(j-(1-p)*i-p*k))<1e-12
        info=(1-p)*values[i]+p*values[k]-values[j]
        assert info.min()>-1e-13 and info.max()<=2/M+1e-12
        return direction[:,None]*(p*(labels[k]-labels[i])+info)
    dx=slopes(f,v)
    dy=slopes(f.T,v.T).T
    exact=project(dx,dy,v.mean())
    assert np.max(abs(exact-v))<2e-11
    # Worst ratio of point error to gradient energy from the grid Green diagonal.
    D=np.eye(M+1)
    Q=dctn(D,axes=(0,),norm="ortho")**2
    inv=1/eigen(M)
    inv[0,0]=0.
    spike=np.sqrt(np.max(Q.T@inv@Q))
    nx=rng.normal(size=dx.shape)/M
    ny=rng.normal(size=dy.shape)/M
    err=project(dx+nx,dy+ny,v.mean())-v
    assert np.abs(err).max()<=spike*np.sqrt((nx*nx).sum()+(ny*ny).sum())+1e-10
    return spike


def eigen(M):
    a=2-2*np.cos(np.pi*np.arange(M+1)/(M+1))
    spec=np.add.outer(a,a)
    spec[0,0]=1
    return spec


def project(dx,dy,mean):
    M=len(dx)
    q=np.zeros((M+1,M+1))
    q[:-1]-=dx
    q[1:]+=dx
    q[:,:-1]-=dy
    q[:,1:]+=dy
    return mean+idctn(dctn(q,norm="ortho")/eigen(M),norm="ortho")


def extrapolate():
    # Verify exact representation and bounded overlap for every 1/512 target,
    # also for targets straddling a grid boundary by a tiny amount.
    # A large known slope jump plus smaller jumps at varied grid distances.
    knots=np.array([.07,.115,.25,.29,.49,.5,.56,.65,.88,.93])
    masses=np.array([.03,.04,.02,.025,.03,.15,.035,.045,.045,.055])
    P=np.column_stack((.45-np.r_[0,np.cumsum(knots*masses)],
                       .01+np.r_[0,np.cumsum(masses)]))
    assert P.min()>=0 and P.sum(1).max()<=1
    top=0
    for x0 in np.r_[np.arange(513)/512,rng.uniform(0,1,512),
                    np.arange(1,128)/128-1e-9]:
        flip=x0>.5
        x=1-x0 if flip else x0
        charges=0.
        for j in range(12):
            s=.125*(.5**j)
            i=int(x/s)
            fine=int(2*x/s)-2*i
            pts=(2*i+np.arange(2,7))*s/2
            use=(pts>=x+s/2-1e-14)&(pts<=x+3*s+1e-14)
            truth=quote(P,(1-pts if flip else pts)[:,None])
            def extrap(a,b):
                t=(x-pts[a])/(pts[b]-pts[a])
                w=np.zeros(5)
                w[[a,b]]=1-t,t
                return w
            old=extrap(2,4)
            new=extrap(fine,1+fine)
            w=new-old
            assert np.all(use[w!=0])
            # Second cumulative sum inverts consecutive second differences.
            coef=2*np.cumsum(np.cumsum(w))[:-2]
            prem=np.diff(truth,n=2)/2
            test=np.where(abs(coef)>1.e-9)[0]
            assert max(abs(coef))<=20
            assert all(use[q:q+3].all() for q in test)
            charges+=prem[test].sum()/(s/4)
            assert abs(coef@prem-w@truth)<1e-12
            if j==0:
                running=old@truth
            running+=coef@prem
            assert abs(running-new@truth)<1e-11
        assert abs(running-quote(P,np.array([x0])))<6*s
        top=max(top,charges)
    assert .25<top<2.
    return top


def price_scales():
    for _ in range(4096):
        J=rng.uniform(2,80)
        b=rng.uniform(.01,1)
        v,q=rng.uniform(0,b,2)
        e=abs(q-v)
        actual=((q-v)-(v+b/J)*np.log((q+b/J)/(v+b/J)))/np.log(1+J)
        lower=e*e/(2*(v+e+b/J)*np.log(1+J))
        assert actual>=lower-1e-13


def kernel(trials,prob,g):
    # Pairwise law decomposition coded via the mean absolute deviation.
    c=trials@prob
    left=trials<c
    u,p=trials[left],prob[left]
    v,q=trials[~left],prob[~left]
    money=(c-u)@p
    assert money>0
    def curve(y):
        return prob@np.maximum(trials[:,None]-np.clip(y,0,1),0)-np.maximum(c-np.clip(y,0,1),0)
    check=0.
    for a,w in zip(u,p):
        for b,z in zip(v,q):
            if a<c<b:
                check+=w*z/money*np.maximum(0,np.minimum((b-c)*(g-a),(c-a)*(b-g)))
    assert np.max(abs(check-curve(g)))<1e-12
    return curve


def energy(N):
    # Stress the estimate with an asymmetric tent and a cloud of scores.
    grid=(np.arange(2**15)+.5)/2**15
    U=.25+.5*grid
    scores=rng.uniform(0,1,15)
    cloud=kernel(scores,rng.dirichlet(np.ones(len(scores))),U[:64])
    curves=[lambda t: np.maximum(0,np.minimum((t-.375)*.99,(.875-t)*.01)),
            lambda t: np.maximum(0,np.minimum((t-.5)*.5,(.5+2.**-8-t)*.5)),cloud]
    results=[]
    for curve in curves:
        base=curve(U)
        D,G=[],[]
        for j in range(3,N+3):
            s=2.**-j
            d=(curve(U-s)+curve(U+s)-2*base)/s
            z=base.copy()
            for k in range(j+1):
                v=2.**-k
                z+=np.sqrt(s/v)*(curve(U-v)+curve(U+v))
            assert np.max(abs(d)*s-2*z)<1e-11
            D.append(d)
            G.append(z)
        val=0.
        for j in range(N):
            for k in range(N):
                y=np.maximum(G[j],G[k])
                val+=np.mean(abs(D[j]*D[k])/np.maximum(y,1.e-12))
        results.append(val)
    return np.round(results,5)


def extremal():
    l=(np.sqrt(41.)-5)/2
    a=(1-l)/2
    scores=np.array([0,a,1-a,1])
    h=np.array([-1.,-1.,1.,1.])
    N=U=1
    for i in range(3):
        for j in range(i+1,4):
            U=max(U,(h[i]-h[j])**2/(scores[j]-scores[i]))
            for m in range(i+1,j):
                x,y=scores[m]-scores[i],scores[j]-scores[m]
                g=(y*h[i]+x*h[j])/(x+y)-h[m]
                N=max(N,g*g*(x+y)/(x*y))
    assert abs(U/N-(5+l))<=1e-12
    print("upgrade conversion",U/N)


if __name__=="__main__":
    for M in [2,4,16,64,128]:
        P=np.array([[.7,.04,.04],[.42,.05,.5],[.45,.5,.02],[.08,.45,.45]])
        assert P.min()>=0 and P.sum(1).max()<=1
        grid(M,legal())
        print("grid",M,"Green diagonal root",round(grid(M,P),5))
    print("extrapolation overlap",extrapolate())
    price_scales()
    for N in (5,9,12):
        print("cross energy",N,energy(N))
    extremal()
