"""The same nights, different order of judgment. P7-C012 / Codex GPT-6."""
import numpy as np
from harbor import Routes,Buyer,train


def minimum(pi,h,s):
    c=1-len(pi)*s
    assert s <= min(h/(4+len(pi)*h),min(pi))+1.e-10
    b=.5*c*(1-np.sqrt(max(0.,1.-4*s/(h*c))))
    return b*(pi-s)/c


def matrix(pi,h,p):
    v=np.diag(np.r_[p.sum()*h,pi])
    v[0,1:]=v[1:,0]=-np.sqrt(h)*p
    return v


def one_step():
    rng=np.random.default_rng(8366016)
    max_error=0.
    count=0
    for n in (1,2,3,4,7,10,12,20):
        for h in (.1,.2,1.,3.,7.):
            for k in range(24):
                pi=rng.random(n)**(k%4)
                pi=pi/pi.sum()
                for frac in (.1,.75,1.):
                    s=min(h/(4+n*h),min(pi))*frac
                    p=minimum(pi,h,s)
                    assert np.all(p>=0) and np.all(p<=pi)
                    Q=matrix(pi,h,p)
                    max_error=max(max_error,abs(np.linalg.eigvalsh(Q)[0]-s))
                    # An equal-budget distinct assignment may not improve this.
                    alt=pi*p.sum()
                    assert np.linalg.eigvalsh(matrix(pi,h,alt))[0]<=s+1.e-9
                    count+=1
    assert max_error<1.e-9
    return dict(settings=count,worst=max_error)


def errors(b):
    return np.vstack((b.D/np.sqrt(b.scale),(b.world.earn-b.W).T))


def stat(b,base,port,lights,fee=.10):
    w=b.world
    for j,l in zip(port,lights):
        b.update(j,l,1.,w.earn[w.house,j])
    e=errors(b)
    alone=b.D>fee
    dr=np.linalg.norm(e.mean(1))
    return dict(price=b.D.mean(),rmse=np.sqrt(np.mean(np.sum(e*e,axis=0))),
                at10=alone.mean(),at05=(b.D>.05).mean(),at20=(b.D>.20).mean(),
                service=np.abs(e[1:]).mean(),lamp=lights.mean(),norm=dr,
                costly=(alone*.1+lights.sum(0)*.02).mean())


def compare(b,T,p,pi,salt):
    # Independent prescriptions. Preserve exactly the same assigned pairs in replay.
    w=b.world
    rng=np.random.default_rng([w.seed,salt])
    route=rng.choice(w.n,size=(T,w.m),p=pi)
    u=rng.random(route.shape)
    q=p[route]/pi[route]
    arm=(u<q)
    I=np.eye(w.n+1)
    e0=errors(b).mean(1)
    expected=np.linalg.matrix_power(I-b.lr*matrix(pi,b.scale,p),T)@e0
    vals={}
    def add(code,g,l):
        vals[code]=stat(b.clone(),b,g,l)
    add('both',route,arm)
    vals['both']['expected_d']=expected[0]*np.sqrt(b.scale)
    vals['both']['expected_norm']=np.linalg.norm(expected)
    add('half',route,u<.5)
    add('dark',route,arm & False)
    add('lit',route,arm | True)
    add('rare',route,u<.025)
    # Cheapest simple price intervention for a new night tomorrow?
    later=np.zeros_like(arm)
    later[-1]=(route[:-1]==route[-1]).any(0)
    add('last',route,later)
    for label,key in [('front',~arm),('back',arm)]:
        order=np.argsort(key,axis=0,kind='stable')
        g=np.take_along_axis(route,order,axis=0)
        l=np.take_along_axis(arm,order,axis=0)
        add(label,g,l)
    assert np.array_equal(errors(b),errors(b.clone()))
    return vals


def dev():
    print(one_step())
    for n in (4,12):
        w=Routes(88501,n,1024)
        b,_=train(w)
        pi=np.ones(n)/n
        p=minimum(pi,1.,1/(4+n))
        for T in (8,24,48,96,192,384):
            rows=compare(b,T,p,pi,99376)
            print(n,T,*(('%s %.3f/%.3f'%(k,v['price'],v['at10'])) for k,v in rows.items()
                           if k not in ('dark','lit')))


if __name__=='__main__':
    dev()
