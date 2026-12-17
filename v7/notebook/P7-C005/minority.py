"""What would winning clients pay to retain teaching on how to lose?"""
from pathlib import Path
import sys,time
import numpy as np
from banks import path,board_features,digest
from endings import samples

ROWS=4096
PUPILS=256
MARKET=512
TRIAL=1536
STYLES=(0,1)
NUM=(1,0,27,28,30,31)
CLIENTS=('margin','win','safe','narrow','target','outsider')
GROUPS=('large','conditions','positive','survivors','rivals','mixed')
OFFERS=('home','copy','drop','token','eighth','quarter','equal','most','total',
        'flips','territory','positive','broad','count','tactics','raw')
SHARES=np.array([0,0,0,1/32,1/8,1/4,.5,.875,1.,0,0,0,0,0,0,0],float)
N=len(CLIENTS)
C=len(OFFERS)
BUDGET=(32,256)
assert N==6


def scaling(n):
    # payments in normalized points
    return np.array([n*n,1.,1.,1.,n*n+n,1.],float)


def pool():
    p=np.zeros((len(GROUPS),2*N))
    p[0,:3]=1/3
    p[1,3:N]=1/3
    p[2,:N]=1/N
    p[3,1:N]=1/(N-1)
    p[4,N:]=1/N
    p[5]=1/(2*N)
    return p


def coeff(x,r,t,train):
    # Two separate jobs or multiple jobs share an exhaustive partition
    # of labeled offers. Signs '+' and '-' represent separately solved goals.
    assert t.ndim==3 and t.shape[1]==2
    a=x[train]
    y=t[train]
    mid=a.mean(1)
    mid-=mid.mean(0)
    left=np.concatenate((a[:,0]-a[:,1],mid))
    u=y.mean(1)
    right=np.concatenate((y[:,0]-y[:,1],u-u.mean(0)))
    gram=left.T@left
    penalty=1.e-6*np.trace(gram)/len(gram)
    w=np.linalg.solve(gram+penalty*np.eye(len(gram)),left.T@right)
    sd=y.std((0,1)).clip(1.e-6)
    return (r@(w/sd)).astype(float)


def library(n,source,patrons,smart,rng):
    # Fitted forecasts have no intercept on move differences.
    x=source['features'][:ROWS].astype(float)
    scale=x.std((0,1)).clip(.1)
    x/=scale
    u=patrons['features'][:PUPILS+MARKET+TRIAL].astype(float)
    raw=u[:,0]-u[:,1]
    r=raw/scale
    v=source['v'][:ROWS]
    a=v[:,:,3 if smart else 0].astype(float)
    b=v[:,:,4].astype(float) if smart else -a
    z=np.concatenate([a[:,:,NUM],b[:,:,NUM],
           a[:,:,[16,14]],source['tally'][:ROWS,:,2:3]],axis=-1)
    order=rng.permutation(ROWS)
    all_ids=np.arange(ROWS)
    def fit(ix,*fields):
        return coeff(x,r,z[:,:,list(fields)],ix)
    one=fit(all_ids,0)
    out=dict(home=one,total=fit(all_ids,N),count=fit(all_ids,14))
    for key,share in zip(OFFERS,SHARES):
        if not 0<share<1:
            continue
        k=int(share*ROWS)
        up=fit(order[k:],0)
        rev=fit(order[:k],N)
        out[key]=np.concatenate([up,rev],-1)
        if key=='equal':
            out['drop']=up
            out['copy']=np.concatenate([up,-fit(order[:k],0)],-1)
            out['flips']=np.concatenate([up,fit(order[:k],12)],-1)
            out['territory']=np.concatenate([up,fit(order[:k],13)],-1)
    for key,m in [('positive',N),('broad',2*N)]:
        out[key]=np.concatenate([fit(ix,j) for j,ix in enumerate(np.array_split(order,m))],-1)
    sd=u[:PUPILS].std((0,1)).clip(.1)
    out['tactics']=(raw/sd)[:,-10:]
    out['raw']=raw/sd
    return out


def goals(n,features,smart):
    v=features['v'][:PUPILS+MARKET+TRIAL]
    a=v[:,:,3 if smart else 0].astype(float)
    b=v[:,:,4].astype(float) if smart else -a
    y=np.concatenate([a[:,:,NUM]/scaling(n),b[:,:,NUM]/scaling(n)],axis=-1)
    return y[:,0]-y[:,1]


def fit_student(x,y,t,reg=.15):
    a=x[:t]
    gram=a.T@a
    multiplier=np.trace(gram)*reg/len(gram)
    w=np.linalg.solve(gram+np.eye(len(gram))*multiplier,a.T@y[:t])
    return x[PUPILS:]@w


def compare(n,source,patrons,smart,i):
    # Each customer wants its own task, no instructions about how to read a score.
    y=goals(n,patrons,smart)
    rng=np.random.default_rng([8871,n,i])
    offered=library(n,source,patrons,smart,rng)
    trial=y[PUPILS:]
    preds=[]
    for t in BUDGET:
        p=np.stack([fit_student(offered[key],y,t) for key in OFFERS])
        preds.append(np.sign(p))
    actions=np.stack(preds)
    rewards=actions*trial*.5
    # The equal treatment must coincide with the copy control under random continuation.
    if not smart:
        assert np.array_equal(actions[:,OFFERS.index('equal')],actions[:,OFFERS.index('copy')])
    return dict(practice=rewards[:,:,:MARKET].mean(2),pay=rewards[:,:,MARKET:].mean(2),
              ceiling=np.abs(trial[MARKET:]).mean(0)*.5,actions=actions.astype(np.int8),
              delta=trial.astype(np.float32))


def collect(work,n,i):
    start=time.perf_counter()
    folder=work/'minority'/str(n)
    folder.mkdir(parents=True,exist_ok=True)
    file=folder/f'{i}.npz'
    if file.exists():
        return
    if i<4:
        p=path(work,n,i)
        with np.load(p/'a.npz') as teaching, np.load(p/'users.npz') as users:
            designs=[compare(n,teaching,users,k,i) for k in STYLES]
        markers=np.zeros(3)
    else:
        seeds=np.random.SeedSequence([21446,n,i]).generate_state(2)
        teaching=samples(n,int(seeds[0]),ROWS,4,7)
        users=samples(n,int(seeds[1]),PUPILS+MARKET+TRIAL,7,7)
        for bank in (teaching,users):
            bank['features']=board_features(bank['y'])
        q=digest(users['x'])
        markers=np.array([np.isin(q,digest(teaching['x'])).sum(),len(q)-len(np.unique(q)),
              sum(d['tally'][:,:,1].sum() for d in (teaching,users))])
        designs=[compare(n,teaching,users,k,i) for k in STYLES]
    temp=file.with_suffix('.partial')
    with open(temp,'wb') as f:
        np.savez_compressed(f,**{k:np.stack([a[k] for a in designs]) for k in designs[0]},
                 markers=markers,offers=OFFERS,clients=CLIENTS)
    temp.replace(file)
    print(n,i,round(time.perf_counter()-start,3),flush=True)


if __name__=='__main__':
    for j in map(int,sys.argv[2:]):
        collect(Path(sys.argv[1]),8 if j<1000 else 12,j%1000)
