"""How much to teach when every acting teacher chooses the same way?"""
from pathlib import Path
import sys,time
import numpy as np
from numba import njit
from banks import path,START,RIVAL,digest
from opening import packed,payload,reader
from depart import scale,match,T,TASKS,READ,JOBS,BASE
from endings import BILLS

QUESTIONS=('corner','lead','many')
TOPICS=((5,),(1,),BASE)
MODES=('level','gap','policy','subtract','backward','double','sign','mid','policy_fit')
ARMS=tuple(a+'_'+b for a in QUESTIONS for b in MODES)
ALL=(*ARMS,'raw','hand')
GUESTS=('corner_level','many_level','hand')
D=len(ALL)
FEATURES=('trial','scale','blocks','joint','direction','coverage')


def lin(g,y):
    return np.linalg.solve(g+max(1.e-8,1.e-6*np.trace(g)/len(g))*np.eye(len(g)),y)


def train(x,z,topics,order):
    # One pair of labels per history. Two opposed judgments for each interest,
    # receiving disjoint histories. Standardize the difference in each channel
    # by a fixed scale across disclosure agreements.
    c=[(t,d) for t in topics for d in (3,4)]
    h={s:[] for s in MODES}
    for (job,law),sub in zip(c,np.array_split(order,len(c))):
        f=x[sub]
        u=z[sub,:,law,job].astype(float)
        a=f[:,0]-f[:,1]
        b=f.mean(1)
        b-=b.mean(0)
        d=u[:,0]-u[:,1]
        m=u.mean(1)
        m-=m.mean()
        sign=np.sign(d)
        assert np.any(sign!=0)
        sig=max(1.e-7,np.sqrt(np.mean(d*d)))
        g=a.T@a
        rhs=a.T@np.stack([d/sig,sign/np.sqrt(np.mean(sign*sign))],1)
        r=lin(g,rhs)
        y=lin(g+b.T@b,np.column_stack([rhs,b.T@m/sig]))
        # Eq. (1): fitted heads for any common shift. The same gram
        # matrix, examples and gap supervision. Only the midpoint changes.
        diff=y[:,0]
        mid=y[:,2]
        h['level'].append(diff+mid)
        h['subtract'].append(diff)
        h['backward'].append(diff-mid)
        h['double'].append(diff+2*mid)
        h['policy'].append(r[:,1])
        h['gap'].append(r[:,0])
        h['sign'].append(y[:,1])
        h['mid'].append(mid)
        # Single-pass estimate for the difference under a logistic model,
        # then improve to the L2-penalized likelihood optimum. Ties are 1/2.
        w=np.zeros_like(diff)
        reg=max(.01*np.trace(g)/len(g),1.e-7)
        for _ in range(12):
            pred=1./(1.+np.exp(-np.clip(a@w,-60,60)))
            grad=a.T@(pred-.5-.5*sign)+reg*w
            if np.linalg.norm(grad)<=1.e-7:
                break
            curv=(a.T*(pred*(1.-pred)))@a
            w-=np.linalg.solve(curv+reg*np.eye(len(w)),grad)
        h['policy_fit'].append(w)
    return {k:np.stack(v,1) for k,v in h.items()}


def bundle(folder,n,i,j):
    with np.load(folder/('a.npz' if j==0 else 'b.npz')) as f:
        x=f['features'].astype(float)
        z=f['v']
        sd=x.std((0,1)).clip(.1)
        x/=sd
    order=np.random.default_rng([513904357,n,i,j]).permutation(len(x))
    h={}
    for a,topics in zip(QUESTIONS,TOPICS):
        for label,w in train(x,z,topics,order).items():
            h[a+'_'+label]=w/sd[:,None]
    return h


def population(work,n,i):
    folder=path(work,n,i)
    with np.load(folder/'users.npz') as f:
        x=f['features'].astype(float)
        y=f['v'][:,:,3:5,JOBS].astype(float).transpose(0,1,3,2).reshape(len(x),2,T)
        z=y[:,0]-y[:,1]
        v=f['v'][:,:,3:5,:].astype(float)
    maps=[bundle(folder,n,i,k) for k in (0,1)]
    base=np.diag(1/x[:READ].std((0,1)).clip(.1))
    for h in maps:
        h['raw']=base
        h['hand']=base[:,-10:]
    dec=[]
    for h in maps:
        dec.append([h[a]@reader(x[:READ]@h[a],z[:READ]) for a in ALL])
    return x,z,v,maps,np.stack(dec)


def cka(x,y):
    x=x-x.mean(0)
    y=y-y.mean(0)
    return np.linalg.norm(x.T@y)**2/(np.linalg.norm(x.T@x)*np.linalg.norm(y.T@y))


def frac(d,y):
    return (np.sign(d)*y).sum(0)/np.maximum(np.abs(y).sum(0),1.e-6)


def compare(x,z,v,h,w):
    out=[]
    tests=[]
    power=[]
    for cells in (slice(START,RIVAL),slice(RIVAL,None)):
        s=x[cells]
        u=s[:,0]-s[:,1]
        y=z[cells]
        r=[]
        decor=[]
        for k,key in enumerate(ALL):
            a,b=h[0][key],h[1][key]
            one=u@w[0,k]
            two=u@w[1,k]
            r.append([cka(s[:,0]@a,s[:,0]@b),cka(u@a,u@b),
               (np.sign(one)==np.sign(two)).mean()])
            if k<len(ARMS):
                topics=TOPICS[k//len(MODES)]
                value=v[cells][:,:,:,topics]
                d=(value[:,0]-value[:,1]).transpose(0,2,1).reshape(len(u),-1)
                decor.append([float(frac(u@m,d).mean()) for m in (a,b)])
        out.append(np.array(r))
        power.append(np.array(decor))
        tests.append(np.array([[frac(u@a,y) for a in q] for q in w]))
    return np.stack(out),np.stack(tests),np.stack(power)


@njit(cache=True)
def bouts(n,cards,draws):
    out=np.empty((D,len(GUESTS),T,len(draws)),np.int16)
    for k in range(D):
        for opponent in range(len(GUESTS)):
            for job in range(T):
                for t in range(len(draws)):
                    out[k,opponent,job,t]=match(n,draws[t],1-2*(t%2),k,D+opponent,job,cards)
    return out


def series(work,n,i,runs):
    d=work/'relative'/str(n)
    d.mkdir(exist_ok=True,parents=True)
    f=d/f'{i}_{runs}.npz'
    if f.exists():
        return
    s=time.perf_counter()
    x,z,v,h,w=population(work,n,i)
    metrics,late,power=compare(x,z,v,h,w)
    k=packed(n,D+len(GUESTS))
    rng=np.random.default_rng([663401,n,i])
    games=[]
    for j in range(2):
        k['weights']=np.concatenate([w[j],w[1-j,[ALL.index(name) for name in GUESTS]]])
        draws=rng.integers(0,2**32-1,size=runs,dtype=np.int64)
        games.append(bouts(n,payload(k),draws))
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez_compressed(out,games=np.stack(games),paired=metrics,late=late,source=power,
                            labels=ALL,pupils=w)
    f.with_suffix('.part').replace(f)
    print(n,i,runs,round(time.perf_counter()-s,2),flush=True)


if __name__=='__main__':
    for u in map(int,sys.argv[3:]):
        series(Path(sys.argv[1]),8+4*(u//1000),u%1000,int(sys.argv[2]))
