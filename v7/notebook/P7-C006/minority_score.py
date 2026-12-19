"""A priced challenge. Test the component interpretation by a change of authority."""
from pathlib import Path
import sys
from support import np, grade, table, meanrow
from unpack import prices
from minority_fit import LENGTHS, NAMES, UNIT, RING, H, STEPS

REQUEST=UNIT[RING:,:2]
RANGE=.32


def relative(x):return x[...,:2]-x[...,2:3]


def moment(v):
    return v.swapaxes(-1,-2)@v


def infer(m,s,hats):
    # All coordinates measured relative to school 3.
    center=(11*m-3*hats.sum(-2))/2
    second=s[...,[0,1,1,2]].reshape(*s.shape[:-1],2,2)
    residual=(11*second-3*moment(hats))/2-moment(center[...,None,:])
    vals,axes=np.linalg.eigh(residual)
    spread=np.sqrt(np.maximum(0.,vals[...,-1]))[...,None]*axes[...,:,-1]
    return center,np.stack([center-spread,center+spread],axis=-2),vals


def risk(q,label):
    # Integrate all uniform fees instead of scoring a single price.
    p=np.clip(q,-RANGE,RANGE)-np.clip(label,-RANGE,RANGE)
    return (abs(p)/(2*RANGE)).mean(-1)


def rm(q,label):
    return (abs(q-label)).mean(-1)


def pair_error(est,real):
    def worst(d):
        return np.ptp(np.concatenate([d,0.*d[...,:1]],axis=-1),axis=-1).max(-1)
    return np.minimum(worst(est-real),worst(est-real[...,::-1,:]))


def eval_profile(d,step):
    v=relative(d['core'])[:,None,None]
    t=relative(d['tails'])[:,None]
    t=np.concatenate([t[:,:,:1],t],axis=2)
    bid=d[f'median{step}'].astype(float)
    ann=d[f'unanimous{step}'].astype(float)[...,RING:]
    levels=d[f'repeat{step}']
    est,one,three,small=prices(bid[...,:RING]*H[:RING])
    m=d['mean']
    sq=d['square']
    s,w,vals=infer(m,sq,est)
    t0,z,e0=infer(m,sq,v)
    raw=bid[...,RING:]
    reality=v@REQUEST.T
    extra=t@REQUEST.T
    baseline=reality.min(-2)
    vote=np.minimum(baseline,extra.min(-2))
    vote[:,:,0]=baseline[:,:,0]
    med=np.median(reality,axis=-2)
    # The three old sources, a one-line rule, or the core plus
    # one inferred center or two inferred outsiders.
    part=est@REQUEST.T
    core=part.min(-2)
    single=np.minimum(core,s@REQUEST.T)
    whole=np.minimum(core,(w@REQUEST.T).min(-2))
    oracle=np.minimum(baseline,(z@REQUEST.T).min(-2))
    inferred_center=np.minimum(baseline,t.mean(-2)@REQUEST.T)
    qmean=(m@REQUEST.T)
    price=.5+np.clip(vote,-RANGE,RANGE)/(2*RANGE)
    pair=pair_error(w,t)
    both=pair_error(z,t)
    # Guessing from the posted price alone at zero or at the ex post
    # median price over offers, even allowing this oracle the true task.
    constant=np.median(vote,axis=-1,keepdims=True)
    # Under identical inputs, the best possible average error on the
    # last two panels has this lower bound by the triangle inequality.
    bound=.5*risk(vote[:,:,2],vote[:,:,3])
    # A different quota accepts one dissent. Every core member
    # has at least three copies on the expanded panels.
    waiver=np.minimum(baseline,extra.max(-2))
    waiver[:,:,0]=med[:,:,0]
    relaxed=np.minimum(core,(w@REQUEST.T).max(-2))
    tilted=np.maximum(core,ann)
    # The full empirical rule can change reservation prices substantially.
    # Estimate all four new possibilities before accessing evaluation labels.
    match_direct=risk(ann,vote)
    derived=risk(whole,vote)
    out=dict(acceptance=price.mean(-1),no_charge=(vote>0.).mean(-1),
             balanced=risk(np.zeros_like(vote),vote),constant=risk(constant,vote),
             median_error=risk(raw,med),line=risk(qmean,vote),old=risk(raw,vote),
             components=risk(core,vote),plus_mean=risk(single,vote),
             moments=derived,direct=match_direct,true_core=risk(oracle,vote),
             core_access=risk(baseline,vote),mean_access=risk(inferred_center,vote),
             waiver=risk(relaxed,waiver),core_waiver=risk(core,waiver),direct_waiver=risk(ann,waiver),
             waiver_approx=risk(tilted,waiver),direct_wins=match_direct<derived,
             tail_error=pair,oracle_pair=both,recover=pair<.05,qr_mae=rm(ann,vote),
             shift=rm(med,vote),fit=three,noise=np.abs(vals[...,0]),arc=small,
             price_change=rm(raw,raw[:,:,:1]),fixed=bound[...,None],
             median_pair=risk(raw[:,0],raw[:,1])[:,None],
             direct_pair=risk(ann[:,0],ann[:,1])[:,None],
             moment_pair=risk(whole[:,0],whole[:,1])[:,None],
             level1=levels[0,:,:,0][:,None],level2=levels[0,:,:,1][:,None],
             extreme1=levels[1,:,:,0][:,None],extreme2=levels[1,:,:,1][:,None])
    return {k:np.broadcast_to(a,pair.shape).mean(1) for k,a in out.items()}


def collect(work,first,count,batch,steps=(200,700,STEPS)):
    pooled={}
    for k in range(first,first+count,batch):
        for n in LENGTHS:
            with np.load(work/f'interests_{k}_{n}.npz') as d:
                for y in steps:pooled.setdefault((n,y),[]).append(eval_profile(d,y))
    return {id:{k:np.concatenate([a[k] for a in rs]) for k in rs[0]} for id,rs in pooled.items()}


def dump(data):
    return [meanrow({key:a[:,i] for key,a in obj.items()},n=n,steps=y,scenario=label)
            for (n,y),obj in data.items() for i,label in enumerate(NAMES)]


def score(work,first,count,batch):
    data=collect(work,first,count,batch)
    table(work,'minority_runs',dump(data))
    def x(key,arm=(2,3),n=65536,steps=STEPS):
        return data[n,steps][key][:,arm].mean(-1)
    def core(k):return x(k,(0,))
    def twins(k):return x(k,(1,))
    tests=[
        ('nontrivial',core('acceptance'),'>',.25),
        ('three',core('components'),'<',.025),
        ('core_gain',core('constant')-core('components'),'>',.06),
        ('different_voters',x('acceptance'),'>',.15),
        ('hidden',x('core_access'),'>',.055),
        ('same_functions',x('fixed'),'>',.025),
        ('leak',x('price_change'),'<',.008),
        ('competent',x('median_error'),'<',.013),
        ('recover',x('recover'),'>',.45),
        ('repair',x('plus_mean')-x('moments'),'>',.045),
        ('bound',x('fixed')-x('moments'),'>',.01),
        ('needed',x('moments')-x('true_core'),'>',.008),
        ('capacity',x('moments',n=4096)-x('moments'),'>',.002),
        ('learning',x('moments',steps=200)-x('moments'),'>',.005),
        ('weak_excess',x('moments')-x('direct'),'<',.009),
        ('competitor',x('direct'),'<',.025),
        ('waiver',x('direct_waiver')-x('waiver'),'>',.05),
        ('aliased',x('core_waiver')-x('waiver'),'>',.001),
        ('twin',twins('moments')-twins('plus_mean'),'>',.005),
        ('twin_direct',twins('moments')-twins('direct'),'>',.007),
        ('stability',x('median_pair'),'<',.016)]
    grade(work,'minority_tests',tests,list(range(first,first+count)))


if __name__=='__main__':
    score(Path(sys.argv[1]),*map(int,sys.argv[2:]))
