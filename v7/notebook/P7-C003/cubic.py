"""Predict a common direction from terms of degree three. P7-C003, Codex (GPT-6)."""
from pathlib import Path
import numpy as np
import sys
from measure import table,contrasts
from new_axis import init,propose,D,a,R,M,C,founders,vote
from tilt import predict,launch,evaluate,normalized

def dot(x,y):
    return np.sum(x*y,axis=1,keepdims=True)


def field(x,z):
    # Compile base path for 128 steps. No experimental trajectories are inputs.
    u=-.5*dot(z,z)*x
    v=np.zeros_like(z)
    weights=np.eye(len(x))
    frames={}
    def prev(x):
        return np.roll(x,1,axis=0)
    def nxt(x):
        return np.roll(x,-1,axis=0)
    for j in range(128):
        q=propose(x)
        pre=prev(x)
        alpha=D*dot(pre,x-q)
        p=dot(q,x+a*nxt(x)+alpha*pre)
        def update(b):
            return (b+a*nxt(b)+alpha*prev(b))/p
        t=update(z)
        r=update(u)
        b=-.5*dot(t,t)
        f=r+q*(b-dot(q,r))
        g=(pre-q*dot(q,pre))/p
        d=D*(dot(pre,u-f)+dot(prev(u),x-q)+dot(prev(z),z-t))/(1.+D*dot(pre,g))
        Q=f+g*d
        k=dot(q,r+pre*d/p)-b
        V=update(v)+prev(z)*d/p-k*t
        weights=update(weights)
        x,z,u,v=q,t,Q,V
        if j+1 in (1,8,32,128):
            frames[j+1]=(v.mean(axis=0),weights.mean(axis=0),x,z,u,v)
    return frames


def verify(x,b,frames):
    eps=.001
    y=launch(x,eps*b)
    for n in range(1,9):
        y=propose(y)
        if n in frames:
            _,_,q,t,r,v=frames[n]
            err=np.max(abs(y[:,2:]-eps*t-eps**3*v))
            assert err<2.e-13
            assert abs(y[:,:2]-q-eps**2*r).max()<1.e-9


def sample(k):
    rng=np.random.default_rng([940121,k])
    x=init(k+35000,2)
    W=predict(x)
    raw=rng.standard_normal((12,10))/np.sqrt(10.)
    b=raw-W[-1]@raw
    frames=field(x,b)
    if k<12:
        verify(x,b,frames)
    h,w=frames[128][:2]
    l=w-w.mean()
    change=-2.*np.outer(l,h)/(l@w)
    assert np.max(abs(change.sum(axis=0)))<1.e-9
    assert np.allclose(w@change,-2.*h)
    other=change[rng.permutation(12)]
    simple=normalized((b*dot(b,b)).sum(axis=0))
    candidates=np.stack([normalized(frames[n][0]) for n in [1,8,32,128]])
    dotu=(founders*np.roll(founders,1,axis=0)).mean(axis=1)
    observations=[]
    for eps in ([.001,.01,.03] if k<32 else [.001]):
        results=[]
        quality=[]
        starts=[]
        for correction in (0.*change,change,other):
            t=eps*b+eps**3*correction
            start=launch(x,t)
            starts.append(start)
            quality.append(vote(0.*start,R*start,M,C,dotu))
            results.append(evaluate(x,t,W))
        r=np.stack([p[1] for p in results])
        s=r[0,2:]
        avg=lambda key:np.mean([p[0][key] for p in results])
        observations.append(dict(size=eps,formed=avg('formed'),veto=avg('veto'),
            agree=avg('agree'),steps=results[0][0]['steps'],swapped=results[1][0]['steps'],
            worst=np.min(quality),maxgainchange=np.max(abs(quality[1]-quality[0])),
            rms=np.linalg.norm(starts[1]-starts[0])/np.sqrt(12.),
            peak=np.linalg.norm(starts[1]-starts[0],axis=1).max(),
            mean=np.linalg.norm((starts[1][:,2:]-starts[0][:,2:]).mean(axis=0)),
            simple=abs(simple@s),**dict(zip(('one','eight','short','long'),candidates@s)),
            reverse=r[0]@r[1],random=r[0]@r[2]))
    return observations


def run(work):
    rows=[s for k in range(128) for s in sample(k)]
    result=[]
    for eps in [.001,.01,.03]:
        chosen=[s for s in rows if s['size']==eps]
        get=lambda key:np.array([s[key] for s in chosen])
        result.append(dict(n=len(chosen),**{k:get(k).mean() for k in rows[0]},
            worstflip=get('reverse').max(),largest=get('peak').max()))
        if eps==.001:
            contrasts(work,'cubic_tests',[
                ('choose',get('long'),'>',.9),
                ('advantage',get('long')-get('simple'),'>',.25),
                ('reverse',get('reverse'),'<',-.8),
                ('allocation',get('random')-get('reverse'),'>',.5)])
    table(work,'cubic',result)


if __name__=='__main__':
    run(Path(sys.argv[1]))
