"""Which market helps an office learn its own valuation of uncertain plans?"""
from gaps import *
from repair import tasks,define
RECORDS=(256,4096,65536,0)
PAIRS=('same','other','opposite','matched','random')
ROOT=2349823


def source(src,offset):
    data=np.load(src/'scores_0_384.npz')
    take=slice(offset,None,SIZE2)
    g=data['g'][:,take].astype(float)
    spec=roles()
    v=np.stack([scores(c,spec[t],BINS) for c,t in zip(g,LABELS)],axis=1)
    p=prob(PROBS)
    z=v@p.T
    w=np.stack([scores(c,spec[t],p@BINS) for c,t in zip(g,LABELS)],axis=1)
    return data['keys'][take],v,z,w


def half(q):
    top=np.argsort(q,axis=1,kind='stable')[:,16:]
    return np.sum(top[:,:,None]==np.arange(32),axis=1)


def choice(w,u,sd):
    base=half(w[:,0])
    assert base.sum(1).min()==16
    return dict(same=half(u[:,0]),other=half(u[:,1]),opposite=half(-u[:,0]),
                matched=1-base,random=half(sd.random(base.shape)))


def average(v,n,rng):
    p=prob(PROBS)
    c=rng.multinomial(n,np.broadcast_to(p,(len(v),32,32)))
    ans=(v@mat(c))/n
    assert np.max(abs(c.sum(2)-n))==0
    return ans


def fit(w,post,mass,n):
    # Weighted regression of realized minus installed score on installed scores.
    # Intercept unnecessary for downstream comparisons. Shrink toward no correction.
    center=lambda y:y-np.sum(y*mass[:,None,:],axis=2,keepdims=True)/32.
    wx=center(w)
    cx=center(post-w)
    cov=lambda a,b:((a*mass[:,None,:])@mat(b))/32.
    return w+cov(cx,wx)@np.linalg.inv(cov(wx,wx)+np.eye(3)*(.01+(64/n if n else 0)))@w


def run_one(src,k1,k2,seed,which=PAIRS):
    keys,v,z,w=source(src,k1)
    u=source(src,k2)[3]
    rng=np.random.default_rng(seed)
    bases=half(w[:,0])
    second=choice(w,u,rng)
    first,pos,pre,after,_=define(z,w)
    for n in RECORDS:
        left,right=(average(v,n//32,rng),average(v,n//32,rng)) if n else (z,z)
        for name in which:
            m=second[name]
            mass=bases+m
            assert np.all(mass.sum(1)==32)
            obs=(left*bases[:,None]+right*m[:,None])/np.maximum(mass[:,None],1)
            # For the saturated table, use a fixed 32 prior observations per cell at the current score.
            alpha=(mass*n/32)/(32+mass*n/32) if n else (mass>0).astype(float)
            table=w+(obs-w)*alpha[:,None]
            for typ,dec in [('table',table),('linear',fit(w,obs,mass,n))]:
                # Limit extrapolation to keep all possible price cutoffs supported.
                norm=np.maximum(np.ptp(dec,axis=2,keepdims=True)/3.95,1.)
                dec=dec/norm
                fix,_,own,rem,_=define(z,dec)
                # Direct calculation of the average accuracy on an original externally scored job
                outside=distance(dec-BINS[:,[0,2,1]].T@prob(PROBS).T)
                yield pd.DataFrame(dict(key=keys,records=n,pair=name,method=typ,distinct=(mass>0).sum(1),
                       clip=np.max(norm[:,:,0],axis=1)>1,base=pre.mean(1),best=after.mean(1),
                       own=own.mean(1),after=rem.mean(1),transfer=(own-after).mean(1),task=outside,
                       profitable=(own.mean(1)<after.mean(1)).astype(int),
                       pressure=((own-rem)>1e-5).mean(1),willing=((after-own)>1e-5).mean(1)))


def report(panel):
    cols=['distinct','base','best','own','after','transfer','pressure','willing']
    return panel.groupby(['records','method','pair'])[cols].mean()


if __name__=='__main__':
    data=pd.concat(run_one(Path(sys.argv[1]),0,1,ROOT),ignore_index=True)
    print(report(data).round(7).to_string())
