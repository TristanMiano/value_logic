"""Longer histories after a matched continuation, extinction or reintroduction
of correlated production risk. Each block shares the full first 2048 periods.
"""
from pathlib import Path
import sys
from concurrent.futures import ProcessPoolExecutor
from fleet import (np, evolution, stage, prices, test_inputs, best, merit, PRICE, B,
                   DIM, WIDTH, GENES)

AGES=np.array([0,64,256,1024,2048,2112,2304,3072,4096,6144,8192])
YEARS=48
CAP=144
FORK=2048
END=8192
SEED=5631
BRANCHES=['same','insure','return','partial','mixed']


def inputs():
    # Ensure no shared large random arrays between independent economies.
    # A smaller integration panel than the original for longitudinal tests.
    return np.array([[c,e,b,d] for c in [-1.,1.] for b in [-B,-.35,0.,.35,B]
                    for d in [.22,.32,.42,.52,.62] for e in [-1.,-.75,-.5,-.25,0.,.25,.5,.75,1.]])


X=inputs()
C,E,H,S=X.T
IDEAL=best(H,E,S)
BENCH=merit(IDEAL,H,E,S)
BASE=merit(0.,H,E,S)


def history(k,branch,ages=AGES):
    env=stage(k,ages[-1]*YEARS,'varied')
    g=np.random.default_rng([523,k])
    e=env[FORK*YEARS:,1]
    if branch=='insure':
        e[:]=0.
    elif branch=='return':
        e[:1024*YEARS]=0.
    elif branch=='partial':
        e*=g.uniform(.0,1.,len(e))
    elif branch=='mixed':
        e[g.random(len(e))<.25]=0.
    else:
        assert branch=='same'
    rng=int(np.random.SeedSequence([SEED,k,2]).generate_state(1)[0])
    return evolution(env,2,CAP,YEARS,.01,rng,ages,False)[0]


def value(t):
    return t*(4+t)


def price(z):
    return np.clip(np.sqrt(np.maximum(1,4+z))-2,-PRICE,PRICE)


def trace(P):
    # rows are agents, columns are all non-exposure conditions, last is e.
    shape=(len(P),-1,9)
    v=P.reshape(shape)
    z=value(v)
    y=value(IDEAL.reshape(-1,9))
    a=(z[:,:,0]+z[:,:,-1])/2
    slope=(z[:,:,-1]-z[:,:,0])/2
    half=(z[:,:,2]+z[:,:,-3])/2
    # Same end-only behavior for every interpolation at absolute exposure one.
    direct=(half-.25*a)/.75
    middle=z[:,:,4]
    out={}
    def miss(x,y):
        return abs(price(x)-price(y)).mean()/(2*PRICE)
    for label,c in [('endpoint',a),('growth',a*0),('calibrated',direct),('nearest',half)]:
        out['zero_'+label]=miss(c,middle)
        e=np.array([-.75,-.25,.25,.75])
        pred=c[...,None]+(a-c)[...,None]*e**2+slope[...,None]*e
        out['held_'+label]=miss(pred,z[:,:,[1,3,5,7]])
    # Direct interpolation of four raw prices at -1, -.5, .5, 1.
    knots=np.array([-1.,-.5,.5,1.])
    goals=np.array([-.75,-.25,0.,.25,.75])
    mat=np.vander(goals,4)@np.linalg.inv(np.vander(knots))
    interp=(v[:,:,[0,2,6,8]]@mat.T).clip(-PRICE,PRICE)
    out['zero_cubic']=abs(interp[:,:,2]-v[:,:,4]).mean()/(2*PRICE)
    out['held_cubic']=abs(interp[:,:,[0,1,3,4]]-v[:,:,[1,3,5,7]]).mean()/(2*PRICE)
    # Fit one putative direct aversion to dispersion on the .35 background,
    # test it at the .68 magnitude without using any actual zero-exposure bid.
    background=abs(H[::9]);risk=S[::9]**2
    train=background==.35
    test=background==B
    a1=(direct[:,train]*risk[train]).sum(1)/(risk[train]**2).sum()
    out['grade']=a1.mean()
    out['grade_abs']=abs(a1).mean()
    out['range']=((a1>=0)&(a1<=1)).mean()
    cross=middle[:,test]
    for k,src in [('scalar',a1[:,None]*risk[None,test]),
                  ('common',np.zeros_like(cross)),('individual',risk[None,test]),
                  ('local',direct[:,test])]:
        out['other_'+k]=miss(src,cross)
    out['direct_size']=abs(price(direct)).mean()
    out['paid_from_partial']=np.mean((abs(price(direct))>.05)==(abs(price(middle))>.05))
    out['half_linear']=miss(.5*(v[:,:,2]+v[:,:,-3])*(4+.5*(v[:,:,2]+v[:,:,-3])),middle)
    out['slope_error']=abs(slope-y[:,-1]+.5*(y[:,-1]+y[:,0])).mean()
    return out


def effects(pop):
    t=prices(pop,X,2).clip(-PRICE,PRICE)
    r={}
    policy=merit(t,H,E,S)
    for k,m in [('old',abs(E)==1),('between',(abs(E)>0)&(abs(E)<1)),('zero',E==0)]:
        if k!='zero':
            r['gain_'+k]=(policy[:,m]-BASE[m]).mean()/(BENCH-BASE)[m].mean()
        r['loss_'+k]=(BENCH-policy)[:,m].mean()
        r['error_'+k]=abs(t[:,m]-IDEAL[m]).mean()
    a=t[:,E==0]
    mean=a.mean(0)
    r.update(positive=mean.mean(),absolute=abs(a).mean(),
             costly=(abs(a)>.05).mean()/2,
             majority=(abs(mean)>.05).mean()/2,
             spread=a.var(0).mean(),mean_square=(mean**2).mean(),
             full=(a**2).mean())
    assert abs(r['full']-r['spread']-r['mean_square'])<1e-9
    r.update(trace(t))
    return r,mean


def trial(k):
    start=None
    stats={}
    for branch in BRANCHES:
        a=history(k,branch)
        if start is None:
            start=a[AGES<=FORK]
        assert np.all(start==a[AGES<=FORK])
        for t,x in zip(AGES,a):
            if t>FORK or branch=='same':
                stats[branch,t]=effects(x)
    return stats


def run(work,first,n,jobs):
    work=Path(work)
    work.mkdir(exist_ok=True,parents=True)
    keys=np.arange(first,first+n)
    left=[k for k in keys if not (work/f'path{k}.npz').exists()]
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for i,(k,d) in enumerate(zip(left,pool.map(trial,left))):
            tags=list(d)
            fields=list(d[tags[0]][0])
            values=np.array([[r[0][x] for x in fields] for r in d.values()])
            assert np.isfinite(values).all()
            np.savez(work/f'path{k}.npz',labels=[t[0] for t in tags],ages=[t[1] for t in tags],
                     fields=fields,values=values,mean=np.stack([r[1] for r in d.values()]))
            if i%4==0:
                print(i,k,flush=True)


if __name__=='__main__':
    run(sys.argv[1],*map(int,sys.argv[2:]))
