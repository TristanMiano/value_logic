"""External binary probes and costs of orienting. P7-C003 · Codex (GPT-6)."""
import sys
from pathlib import Path
import numpy as np
from measure import table,contrasts
from width_fit import PAIRS,TAGS


def unpack(work,h,full,t):
    with np.load(work/f'width_{h}_{full}_{t}.npz') as data:
        u,w=data['u'].astype(float),data['w'].astype(float)
    # Recenter after loading float32 sites. Stored simplex coordinates
    # can sum to about 6e-8. The six-price identity uses zero sum.
    u-=u.mean(1,keepdims=True)
    w-=w.mean(2,keepdims=True)
    return u,w


def lower(rim,edge,h):
    # Rim_i = f({+u_i,-u_i}), Edge_i = f({+(u_j-u_k),-(u_j-u_k)}).
    # The latter quotes can be made at half scale and doubled.
    assert rim.shape==edge.shape and rim.shape[1]==3
    total=edge.sum(1,keepdims=True)/3.
    m=total-edge/1.5
    loss=.5*(total+m)-rim
    assert min(m.min(),loss.min())>-1.e-10
    missing=max(0,6-h)
    if not missing:
        return np.zeros(len(rim))
    budget=loss.sum(1,keepdims=True)
    simple=m.min(1)-2.*budget[:,0]/missing
    local=(m-2.*(budget-loss)).min(1)
    return 1.5*np.maximum(0.,np.maximum(simple,local))


def probes(w,u):
    a=u@w
    rim=np.abs(a).mean(2)
    edges=(np.roll(u,1,axis=1)-np.roll(u,-1,axis=1))*.5
    edge=np.abs(edges@w).mean(2)*2.
    b=lower(rim,edge,w.shape[-1])
    c=a.max(1).mean(1)
    d=-a.min(1).mean(1)
    return b,c,d,rim,edge


def pair(x):
    return x.reshape(-1,2).mean(1)


def statistics(u,w):
    b,c,d,rim,edge=probes(w,u)
    t,r,l,m,v=probes(-w,u)
    err=max(abs(m-rim).max(),abs(v-edge).max(),abs(r-d).max(),abs(l-c).max())
    assert err<1.e-12 and (b-abs(c-d)).max()<1.e-10
    ab=abs(c-d)
    x=np.clip(c,0.,1.)
    y=np.clip(d,0.,1.)
    z=.5*(x+y)
    loss=.5*((1.-x)**2+(.5-y)**2)
    blend=.5*((1.-z)**2+(.5-z)**2)
    return dict(bound=pair(b),effective=pair(b>.35),almost=pair(b>.20),
        actual=pair(ab),signed=pair(c-d),high=pair(ab>.35),
        weak=pair(ab<.1),clipped=pair(abs(x-y)),loss=pair(loss),blend=pair(blend),
        diff=pair(loss-blend),gap=pair(ab-b),mirror=pair(np.maximum(abs(r-d),abs(l-c))),
        probes=pair(np.sqrt(.5*(((rim-2/3)**2).mean(1)+((edge-1.)**2).mean(1)))))


def run(work):
    rows=[]
    stats={}
    for h,f in TAGS:
        for age in (128,1024):
            u,w=unpack(work,h,f,age)
            z=statistics(u,w)
            rows.append(dict(h=h,full=f,t=age,pairs=PAIRS,
                          **{k:v.mean() for k,v in z.items()}))
            if age==1024:
                stats[h,f]=z
    table(work,'width',rows)
    a=stats[5,0]['actual']
    tests=[('three',stats[3,0]['bound'],'>',.4),
        ('five',stats[5,0]['bound'],'>',.24),
        ('jump',a-stats[6,0]['actual'],'>',.04),
        ('twelve',a-stats[12,0]['actual'],'>',.15),
        ('wide',stats[24,0]['actual'],'<',.14),
        ('dense',stats[5,1]['effective'],'>',.5),
        ('hedge',stats[12,0]['diff'],'>',.002)]
    contrasts(work,'width_tests',tests)
    rng=np.random.default_rng(416310)
    # test untrained sites under arbitrary signed directions
    from gardens import world
    for h in range(2,14):
        u=world(1024,2,7645).astype(float)
        w=rng.normal(size=(len(u),2,h))
        w-=w.mean(2,keepdims=True)
        # Use a double precision frame, the inputs may be near a kink.
        a=np.arctan2(u[:,0,1],u[:,0,0])[:,None]+np.arange(3)*2*np.pi/3
        u=np.stack([np.cos(a),np.sin(a)],axis=2)
        statistics(u,w)


if __name__=='__main__':
    run(Path(sys.argv[1]))
