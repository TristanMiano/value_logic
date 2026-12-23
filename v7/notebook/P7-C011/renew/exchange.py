"""Matched receipt sharing. Primary buyers can also change which scores govern review."""
from receipts import *


def sample(n,rng,N):
    p=prob(PROBS)
    if not n:return np.broadcast_to(p,(N,32,32))
    return rng.multinomial(n,np.broadcast_to(p,(N,32,32)))/n


def signs(t,opp):
    x=t.copy()
    if opp=='opposite':x[:,0]*=-1
    if opp=='other':x=x[:,[1,0,2]].copy()
    return x


def test(v,z,w,own,side,c,d,n):
    def policy(a):
        # Staying, or the optimal one-step revision, on truth versus the quoted fees
        a=a/np.maximum(np.ptp(a,axis=2,keepdims=True)/3.95,1.)
        x,y,static,active,m=define(z,a)
        return static[:,0],active[:,0]
    old,revise=policy(w)
    def training(core,buy):
        alpha=core*n/32/(core*n/32+32) if n else (core>0).astype(float)
        table=w+alpha[:,None]*(buy-w)
        linear=fit(w,buy,core*(32/core.sum(axis=1,keepdims=True)),n//2 if core.sum(1).min()==16 else n)
        a,b=policy(table)
        f,g=policy(linear)
        return a,b,f,g
    mass=own+side
    selfdata=v@mat(c)
    jointly=(v@mat((own[:,:,None]*c+side[:,:,None]*d)/np.maximum(mass,1)[:,:,None]))
    m1,m2,l1,l2=training(own,selfdata)
    j1,j2,k1,k2=training(mass,jointly)
    alone=np.minimum(np.minimum(m2,l2),revise)
    shared=np.minimum(j1,k1)
    anyuse=np.minimum(j2,k2)
    return dict(original=old,revise=revise,alone=alone,keep=shared,change=anyuse,
            worth=alone-shared,better=alone-anyuse,table=j1,linear=k1,coverage=(mass>0).sum(1))


def cycle(src,k1,k2,seed):
    keys,v,z,w=source(src,k1)
    _,u,y,r=source(src,k2)
    rng=np.random.default_rng(seed)
    first=half(w[:,0])
    for n in RECORDS:
        c,d=[sample(n//32,rng,len(v)) for j in range(2)]
        for kind in ['same','other','opposite']:
            vu,zu,wu=[signs(t,kind) for t in (u,y,r)]
            second=half(wu[:,0])
            a=test(v,z,w,first,second,c,d,n)
            b=test(vu,zu,wu,second,first,d,c,n)
            frame=pd.DataFrame({k:(a[k]+b[k])*.5 for k in a})
            for key in ('worth','better'):
                frame[key+'_joint']=(a[key]>1.e-5)&(b[key]>1.e-5)
                frame[key+'_trade']=(a[key]+b[key])>2.e-5
                frame[key+'_price']=np.minimum(a[key],b[key])
            frame['key']=keys
            frame['batch']=(keys-START)//SIZE2
            frame['kind']=kind
            frame['n']=n
            yield frame


def summarize(x):
    g=x.groupby(['n','kind','batch']).mean(numeric_only=True)
    return g,g.groupby(level=[0,1]).mean()


if __name__=='__main__':
    data=pd.concat(cycle(Path(sys.argv[1]),0,1,ROOT),ignore_index=True)
    g,h=summarize(data)
    print(h[['alone','keep','better','worth_joint','worth_trade','better_joint','better_trade']].to_string())
