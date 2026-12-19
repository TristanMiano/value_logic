"""No proper autonomous coordinate? Sensitivity and competence checks, P7-C006."""
from support import np, Path, table, grade
from numba import njit
import sys

SCALES=[1.,.05]
FACTORS=[0.,.5,.9,.999,1.]
D=3
WIDTH=4
A=1./np.sqrt(2.)
B=1./np.sqrt(6.)
AXES=np.array([[A,B],[-A,B],[0.,-2*B]])
# The first log contrast is the pair subject to protection.
RADIUS=1.5


def forge(seed,trials=128,all_ratios=False):
    rng=np.random.default_rng(seed)
    # Material recipes. Own output versus support for others.
    own=np.linspace(.05,.95,WIDTH)[None,:]
    phase=rng.uniform(-.12,.12,(D,WIDTH))
    own=np.clip(own+phase,.015,.985)
    r=.74*(1-own[:,:,None])+rng.uniform(-.21,.50,(D,WIDTH,D))
    r=np.clip(r,.015,.985)
    r[np.arange(D),:,np.arange(D)]=own
    draws=rng.binomial(trials,r)
    prior=rng.integers(250,751,r.shape)
    unit=np.eye(D,dtype=np.int64)[:,None,:]
    bot=10+48*unit
    span=10+14*unit
    den=1000*(trials+1)
    measured=bot*den+span*(draws*1000+prior)
    peaks=np.argmax(measured[:,:,0],axis=1)
    test=measured[np.arange(3),peaks]
    # Integer test of Prop 41. Retain worlds even if it fails.
    bold=bool(np.all((measured[:,:,0]==test[:,0,None]).sum(axis=1)==1))
    for i in range(3):
        for j in range(i):
            bold&=bool(np.all(test[i,1:]*test[j,0]!=test[j,1:]*test[i,0]))
    weak=measured*(1+19*unit)
    test=weak[np.arange(3),peaks]
    for i in range(3):
        for j in range(i):
            bold&=bool(np.all(test[i,1:]*test[j,0]!=test[j,1:]*test[i,0]))
    if all_ratios:
        bold=True
        for i in range(3):
            for j in range(i):
                for a in range(3):
                    for b in range(a):
                        left=measured[i,:,a,None]*measured[None,j,:,b]
                        right=measured[i,:,b,None]*measured[None,j,:,a]
                        bold&=bool(np.all(left!=right))
    return (bot+span*r)/100,measured/(den*100),bold


@njit(cache=True)
def model(m,x,y):
    u=np.exp(A*x+B*y)
    v=np.exp(-A*x+B*y)
    w=np.exp(-2*B*y)
    z=np.empty(3)
    i0=i1=i2=0
    for i in range(3):
        value=-1.
        choice=0
        for k in range(WIDTH):
            item=m[i,k,0]*u+m[i,k,1]*v+m[i,k,2]*w
            if item>value:
                value=item
                choice=k
        if i==0:i0=choice
        if i==1:i1=choice
        if i==2:i2=choice
        z[i]=np.log(value)
    return A*(z[0]-z[1]),B*(z[0]+z[1]-2*z[2]),i0,i1,i2


@njit(cache=True)
def scan(m,radius,w,d,alpha):
    # One common set of counterfactual pairs for each angle.
    turns=len(alpha)
    result=np.zeros((turns,w,4))
    a=np.cos((np.arange(d)+.5)*np.pi/d)*radius
    b=np.sin((np.arange(d)+.5)*np.pi/d)*radius
    for k in range(w):
        c,s=np.cos(k*np.pi/w),np.sin(k*np.pi/w)
        for j in range(d):
            # At fixed contrast a, independent sign of perpendicular displacement.
            x1,y1=c*a[j]-s*b[j],s*a[j]+c*b[j]
            x2,y2=c*a[j]+s*b[j],s*a[j]-c*b[j]
            u1,v1,i1,o1,l1=model(m,x1,y1)
            u2,v2,i2,o2,l2=model(m,x2,y2)
            for i in range(turns):
                error=.5*abs(c*((1.-alpha[i])*(u1-u2)+alpha[i]*(x1-x2))+s*(v1-v2))
                result[i,k,0]+=error*error/d
                result[i,k,1]+=.5*min(error/.1,1.)/d
                result[i,k,2]+=error/d
                result[i,k,3]=max(result[i,k,3],error)
    result[:,:,0]=np.sqrt(result[:,:,0])
    return result


@njit(cache=True)
def walk(m,age,radius,start,factors):
    # Track time after an exogenous price perturbation. No subsequent perturbation.
    z=np.zeros((len(factors),len(age),start,5))
    for t,f in enumerate(factors):
        for k in range(start):
            x=radius*np.cos(2*np.pi*k/start)
            y=radius*np.sin(2*np.pi*k/start)
            i=0
            for j in range(age[-1]+1):
                a,b,c,e,h=model(m,x,y)
                if j==age[i]:
                    z[t,i,k,0]=x
                    z[t,i,k,1]=y
                    z[t,i,k,2]=c
                    z[t,i,k,3]=e
                    z[t,i,k,4]=h
                    i+=1
                x,y=(1-f)*a+f*x,b
    return z


def rates(m):
    combos=np.stack(np.meshgrid(*[np.arange(WIDTH)]*3,indexing='ij'),-1).reshape(-1,3)
    mats=m[np.arange(3),combos,:]
    return np.abs(np.linalg.eigvals(mats)).max(-1)


def labels(v):
    return v[...,2:].astype(int)@np.array([16,4,1])


def tryout(seed,angles=12288,d=41,start=16):
    raw,m,cert=forge(seed)
    alpha=np.array(FACTORS)
    ages=np.array([0,1,4,16,64,256,1024,4096,16384,65536])
    byangle=[]
    byage=[]
    for sc in SCALES:
        h=np.where(np.eye(D,dtype=bool)[:,None,:],1.,sc)
        v=m*h
        z=scan(v,RADIUS,angles,d,alpha)
        for j,t in enumerate(alpha):
            k=np.argmin(z[j,:,0])
            lower=max(0.,z[j,k,0]-(np.sqrt(3.)+t)*RADIUS*np.pi/angles)
            dev=np.minimum(k,angles-k)*180/angles
            byangle.append(dict(index=seed,mix=sc,alpha=t,certificate=int(cert),
                 best=z[j,k,0],lower=lower,average=z[j,:,0].mean(),worst=z[j,:,0].max(),
                 known=z[j,0,0],known_act=z[j,0,1],max_known=z[j,0,3],
                 all_act=z[j,:,1].min(),dev=dev,selected_act=z[j,k,1],
                 under=(z[j,:,0]<.005).mean(),far=z[j,angles//2,0]))
        if sc!=1:continue
        course=walk(v,ages,RADIUS,start,alpha)
        real=rates(raw*h)
        av=rates(v)
        ref=course[0,-1]
        assert np.max(np.ptp(ref[:,:2],axis=0))<1.e-9
        assert np.max(abs(av[labels(ref)]-av.max()))<1.e-10
        verdict=np.stack([np.cos(np.arange(12)*np.pi/12),np.sin(np.arange(12)*np.pi/12)])
        for i,f in enumerate(alpha):
            for j,t in enumerate(ages):
                now=course[i,j]
                held=course[-1,j]
                rv=real[labels(now)]
                miss=(now[:,:2]-ref[:,:2])@AXES.T
                byage.append(dict(index=seed,alpha=f,age=t,rms=np.sqrt((miss*miss).mean()),
                           source=np.ptp(now[:,0])/2/RADIUS,
                           disagree=np.mean(now[:,2:]!=ref[:,2:]),
                           differs=np.mean(labels(now)!=labels(ref)),
                           unlike=np.mean(labels(now)!=labels(held)),
                           choice_gap=np.abs(now[:,0]-held[:,0]).mean(),
                           act=np.minimum(1.,np.abs((now[:,:2]-ref[:,:2])@verdict)/2).mean(),
                           percent=(rv.mean()-real.mean())/(real.max()-real.mean()),
                           loss=1-rv.mean()/real.max(),log_rate=np.log(rv).mean(),
                           oracle=real.max(),naive=real.mean()))
    return byangle,byage


def metrics(out,a,b,keys):
    def axis(f,key="best",sc=1.):
        return a[(a.alpha==f)&(a.mix==sc)].set_index('index').loc[keys,key].values

    def hist(f,t,key):
        return b[(b.alpha==f)&(b.age==t)].set_index('index').loc[keys,key].values

    t=65536
    specs=[
        ('certified',axis(0,'certificate'),'>',.94,True),
        ('inseparable',axis(0,'lower'),'>',.004),
        ('across_circle',axis(0,'all_act'),'>',.014),
        ('improve',axis(0,'known')-axis(0),'>',.06),
        ('weak_mix',axis(0,'best',.05),'<',.0012),
        ('abundant',axis(0,'under',.05)-axis(0,'under'),'>',.18),
        ('impose',axis(.5,'lower')-axis(0),'>',.001),
        ('protect',axis(0,'known')-axis(.5,'known'),'>',.035),
        ('other_axis',axis(.5,'dev'),'>',65.),
        ('recognize',axis(.999,'dev'),'<',2.),
        ('predict',axis(.999,'known_act'),'<',.001),
        ('vanish',hist(.999,16,'unlike'),'<',.04),
        ('survives',hist(.999,16,'source'),'>',.98),
        ('eventual',hist(.999,t,'unlike'),'>',.6),
        ('sacrifice',hist(.999,t,'percent')-hist(1,t,'percent'),'>',.25),
        ('cost',hist(1,t,'loss')-hist(.999,t,'loss'),'>',.01),
        ('works',hist(0,t,'percent'),'>',.90),
        ('forget',hist(.999,t,'source'),'<',.001),
        ('late_exact',1.*(hist(.999,t,'differs')==0),'>',.94,True),
        ('decisive',hist(.999,16,'act')-hist(.999,t,'act'),'>',.25),
    ]
    grade(out,'workshop_criteria',specs,keys)


def main(out,start,n,workers=1):
    import pandas as pd
    target=Path(out)
    target.mkdir(parents=True,exist_ok=True)
    from concurrent.futures import ProcessPoolExecutor
    keys=np.arange(start,start+n)
    if workers==1:
        groups=[tryout(i) for i in keys]
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            groups=list(pool.map(tryout,keys,chunksize=2))
    frames=[]
    for j,(tag,columns) in enumerate([('axis',['mix','alpha']),('history',['age','alpha'])]):
        x=pd.DataFrame([line for z in groups for line in z[j]])
        x.to_csv(target/(tag+'.csv'),index=False)
        frames.append(x)
        avg=x.drop(columns='index').groupby(columns,sort=False).mean().reset_index()
        table(out,'workshop_'+tag,avg.to_dict('records'))
    metrics(out,*frames,keys)


if __name__=='__main__':main(sys.argv[1],*map(int,sys.argv[2:]))
