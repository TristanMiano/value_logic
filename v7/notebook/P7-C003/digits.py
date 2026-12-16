"""Precision audit and trembles for a controlled near-cancellation.
P7-C003 · Codex (GPT-6)."""
from decimal import Decimal as Q,localcontext
from pathlib import Path
import numpy as np
import sys
from cubic import init,predict,field,normalized,launch,founders,M,C,R,vote
from new_axis import follow
from measure import table


def rebuild(k):
    rng=np.random.default_rng([940121,k])
    x=init(k+35000,2)
    W=predict(x)
    orig=rng.standard_normal((12,10))/np.sqrt(10.)
    h=orig-W[-1]@orig
    w,t=field(x,h)[128][:2]
    l=t-t.mean()
    delta=-2.e-9*np.outer(l,w)/(l@t)
    return x,h*.001,delta,normalized(w)


def inner(x,y):
    return sum(u*v for u,v in zip(x,y))


def high(start):
    # Newton solution for the supplier coefficient, not the radius multiplier.
    with localcontext() as c:
        c.prec=45
        a=Q('1.25')
        D=Q('1.0125')
        z=[[Q(float(x)) for x in row] for row in start]
        first=z
        change=-1
        tolerance=Q('1e-35')
        for t in range(780):
            new=[]
            for i,s in enumerate(z):
                x=z[i-1]
                y=z[(i+1)%len(z)]
                alpha=Q(0)
                base=[v+a*w for v,w in zip(s,y)]
                old=inner(s,x)
                scale=inner(x,x)
                for _ in range(18):
                    temp=[b+alpha*v for b,v in zip(base,x)]
                    p=inner(temp,temp).sqrt()
                    answer=inner(x,temp)/p
                    res=alpha+D*(answer-old)
                    if abs(res)<tolerance:
                        break
                    alpha-=res/(1+D*(scale-answer*answer)/p)
                assert p>1 and abs(res)<tolerance
                new.append([v/p for v in temp])
            z=new
            if change<0 and sum(inner(row[2:],row[2:]) for row in new)>6:
                change=t+1
        return np.array(z,float),change


def verify(work):
    rows=[]
    dots=(founders*np.roll(founders,1,axis=0)).mean(axis=1)
    for k in (0,3,9,26,71,107):
        x,h,d,w=rebuild(k)
        for mode,add in [('unmodified',0.),('target',d)]:
            z=launch(x,h+add)
            fresh,age=high(z)
            y,fail,_,time,_=follow(z,dots,780)
            assert fail==0.
            rows.append(dict(group=k,mode=mode,decimal=age,standard=time,
                forecast=w@fresh[:,2:].mean(axis=0),rms=np.sqrt(((fresh-y)**2).sum()/12),
                cosine=np.mean((fresh*y).sum(axis=1))))
    table(work,'digits',rows)


def shake(work):
    cases=[rebuild(k) for k in range(128)]
    rows=[]
    dot=(founders*np.roll(founders,1,axis=0)).mean(axis=1)
    for sigma in [0.,1.e-12,1.e-11,1.e-10,1.e-9,1.e-8,1.e-7]:
        samples=[]
        for k,(x,h,d,w) in enumerate(cases):
            noise=np.random.default_rng([711532,k]).standard_normal(h.shape)*sigma/np.sqrt(10.)
            outcomes=[]
            for add in [0.,d]:
                z=launch(x,h+add+noise)
                assert (vote(z*0.,R*z,M,C,dot)>1.e-10).all()
                y,veto,_,time,_=follow(z,dot,1024)
                assert not veto
                axis=y.mean(axis=0)
                assert np.linalg.norm(axis)>.999
                outcomes.append(axis)
            p,q=outcomes
            samples.append([p@q,w@p[2:],w@q[2:]])
        u,v,f=np.array(samples).T
        rows.append(dict(rms=sigma,n=len(u),opposite=(u<-.8).mean(),
            final=u.mean(),baseline=v.mean(),adjusted=f.mean()))
    table(work,'trembles',rows)


if __name__=='__main__':
    work=Path(sys.argv[1])
    if sys.argv[2:]:
        for job in sys.argv[2:]:
            {'verify':verify,'shake':shake}[job](work)
    else:
        verify(work)
        shake(work)
