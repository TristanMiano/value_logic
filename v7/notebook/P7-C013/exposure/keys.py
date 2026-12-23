"""Retirement decisions from bids and aggregate scores of other agents.
P7-C013 · Codex (GPT-6) · Plans in plans.md.
"""
from itertools import combinations
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ring'))
from first import dump,exact,error_band

S=[s for n in range(1,5) for s in combinations(range(4),n)]
N=256

def offers(q,w,b,c):
    # w is the chance of the ordinary schedule, otherwise all four uses apply.
    p=np.array([w*q[list(s)].prod() for s in S])
    bid=p*(c-b)
    # Elicit on the half-step grid against keeping the standing contract.
    f=(np.arange(75)+.5)*.01
    return np.sum(bid[:,None]>f,axis=1)*.01

def panel(r,q,w):
    # One reviewer per history with its own twelve-style policy, used for
    # all four services. Each of the 32 visits reveals one style cue.
    x=(r.random((N,32,4))>q)|(r.random((N,32,1))>=w)
    lesson=r.integers(12,size=(N,32))
    target=r.choice([-1,1],size=(N,12))
    start=r.choice([-1,1],size=(N,12))
    idx=np.arange(N)[:,None],lesson
    reward=target[idx]*np.where(r.random((N,32))<.8,1,-1)
    ballots=np.zeros((N,12),np.int16)
    np.add.at(ballots,idx,reward)
    policy=np.where(ballots==0,start,np.sign(ballots))
    trained=policy[idx]*target[idx]
    before=start[idx]*target[idx]
    z=x*trained[:,:,None]
    a=z[:,:4].mean(axis=1)
    b=z[:,4:8].mean(axis=1)
    early=(x[:,:4]*before[:,:4,None]).mean(axis=1)
    c=z.mean(axis=1)
    sd=.08
    ny=a+sd*r.normal(size=a.shape)
    nz=b+sd*r.normal(size=b.shape)
    vals={'paired':2*(a*a+b*b)-3*a*b,'fixed':(31*a*a-24*c*c)/7,
          'changing':(31*early*early-24*c*c)/7,'magnitude':abs(c),
          'noise':2*(ny*ny+nz*nz)-3*ny*nz-4*sd*sd}
    return vals,[np.mean(before>0),np.mean(trained>0)]

def select(v):
    return v>.10

def grade(cases):
    hit={}
    for name,vals in cases.items():
        v=np.asarray(vals)
        p=select(v)
        hit[name]=(p[:,0]&~p[:,1]).astype(float)
    return hit

def player(r,q,w,b):
    old=offers(q,w,b,.50)
    up=offers(q,w,b,.75)
    votes,skill=panel(r,q,w)
    estimates={}
    for k,M in votes.items():
        for n in (16,64,N):
            estimates[k+str(n)]=1-M[:n].mean()
    estimates.update(truth=w*q.mean(),two_costs=(up[:4]-old[:4]).mean()/.25)
    v={k:np.clip(.50-old[:4].mean()/max(z,.02),0.,.50) for k,z in estimates.items()}
    v["independent"]=np.clip(.50-np.median([old[i]*old[j]/max(.01,old[h])
                            for h,(i,j) in enumerate(S[4:10],4)]),0.,.50)
    return old,v,estimates,skill

def run(dest):
    out={}
    exposure={}
    quality=[]
    for seed in range(13041000,13041512):
        r=np.random.default_rng(seed)
        q=r.uniform(.30,.70,size=4)
        v,a,qa,s=player(r,q,1.,.20)
        u,b,qb,t=player(r,q,.60,0.)
        assert np.array_equal(v,u)
        for k in a:
            out.setdefault(k,[]).append([a[k],b[k]])
        for k in qa:
            exposure.setdefault(k,[]).append([qa[k],qb[k]])
        quality.extend([s,t])
    hits=grade(out)
    gain=hits['paired256']-hits['paired16']
    fix=hits['fixed256']-hits['changing256']
    dest.mkdir(parents=True,exist_ok=True)
    tests=[]
    for k,z,a,b,fn in [
        ('paired',hits['paired256'],.85,2,exact),
        ('fixed',hits['fixed256'],.65,2,exact),
        ('holding history',fix,.35,2,error_band),
        ('noise',hits['noise256'],.80,2,exact),
        ('depth',gain,.12,2,error_band),
        ('cost',hits['two_costs'],.97,2,exact),
        ('independent',hits['independent'],-1,.05,exact)]:
        lo,hi=fn(z,.05/7)
        tests.append([k,z.mean(),lo,hi,a if a>=0 else "",b if b<=1 else "",int(lo>a and hi<b)])
    rows=[]
    for k,v in out.items():
        y=np.array(v)
        prob=np.mean(select(y),axis=0)
        error=np.mean(abs(y-np.array([.2,0.])))
        frac=np.array(exposure[k]).mean(axis=0) if k in exposure else ['','']
        rows.append([k,*frac,*y.mean(axis=0),*prob,hits[k].mean(),error])
    dump(dest/"keytests.csv",["contrast","mean","lower","upper","min","max","pass"],tests)
    dump(dest/"keys.csv",["reader","fails_A","fails_B","bid_A","bid_B","accept_A","accept_B","joint","mae"],rows)
    print('initial and final approval performance',np.mean(quality,axis=0))
    print((dest/'keytests.csv').read_text())
    print((dest/'keys.csv').read_text())

if __name__=='__main__':run(Path(sys.argv[1]))
