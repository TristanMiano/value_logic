"""Test which decisions are left open by ordinary training.

Each independent observation is a history. Within it, use four independent
ordinary training replicates, then independent posterior draws per replicate.
Each draw changes only the two frozen first-layer columns of proposition 12.
"""
from pathlib import Path
import sys
from itertools import combinations
from licence import np, FEE, DIRECT, train_data, tests
from support import cka, grade, meanrow, table

PAIRS=20
AGENDA=48
QUOTES=np.array([.40,-.30,1.1])
K=AGENDA+len(QUOTES)
RENEW=.04
REPS=4
SD=10**-.5
LABELS=['outcome','direct']


def rhs(keys,hist):
    """Both kinds of zero service with paired archives, interspersed with
    calibration cases that are never scored as future agenda data."""
    d=tests(keys,hist,n=AGENDA)[:,1:3]
    x=np.zeros((len(d),2,K,5))
    x[:,:,:AGENDA]=d
    x[:,:,AGENDA:,2]=QUOTES
    x[:,0,AGENDA:,1]=QUOTES
    x[:,1,AGENDA:,3]=1
    x[:,:,AGENDA:,4]=1
    obs=np.stack([x[...,0],x[...,1]+x[...,2],x[...,3]+x[...,4]],-1)
    var=np.stack([x[...,1]-x[...,2],x[...,3]-x[...,4]],-1)
    def stack(x):
        return np.tile(np.repeat(x,REPS,0),(2,1,1,1)).reshape(len(d)*REPS*2,2*K,-1)
    return stack(obs),stack(var)


def down(h,p):
    # first axis is an independent ordinary fit
    for j in range(0,len(p),2):
        h=h@p[j][:,None]+p[j+1][:,None]
        if j+2<len(p):
            h=np.tanh(h)
    return h[...,0].reshape(*h.shape[:2],2,K)


def act(z,p):
    hs=[]
    h=z
    for j in range(2,len(p),2):
        h=np.tanh(h)
        hs.append(h)
        h=h@p[j][:,None]+p[j+1][:,None]
    return h[...,0].reshape(*h.shape[:2],2,K),hs


def event(y):
    v=y[...,:AGENDA]
    paid=v>FEE
    keep=(np.maximum(v-FEE,0).mean(axis=(-1,-2))>RENEW)
    return paid,keep


def evaluate(y,f):
    q,r=event(y)
    a,b=event(f)
    return dict(disagree=(q!=a).mean(axis=(-2,-1)),disagree_q=(q[:,:,0]!=a[:,:,0]).mean(-1),
        disagree_d=(q[:,:,1]!=a[:,:,1]).mean(-1),different=(r!=b).astype(float),
        price=abs(y[...,:AGENDA]-f[...,:AGENDA]).mean(axis=(-1,-2)),
        loss=(np.abs(y[...,:AGENDA]-FEE)*(q!=a)).mean(axis=(-2,-1)))


def geometry(y,h,p):
    out={}
    for j,hidden in enumerate(h):
        # Two posterior draws with exactly the same ordinary trajectory.
        # Preserve one clone's centered response within each intervention,
        # but swap in the other's constant component or vice versa.
        a,b=hidden[:,::2],hidden[:,1::2]
        def split(x):
            return x.reshape(*x.shape[:2],2,K,-1)[:,:,:,:AGENDA]
        d=split(a-b)
        u=d.mean(-2,keepdims=True)
        resid=d-u
        # Use changes on all offers including calibration in the intervention
        # only to simplify array shape. Calibration is excluded in the score.
        shift=np.broadcast_to(u,(*d.shape[:3],K,d.shape[-1])).reshape(a.shape)
        for key,vector in [('offset',b+shift),('vary',a-shift)]:
            z=down(vector,p[2*j+2:])
            r=evaluate(y[:,::2],z)
            out[f'{key}{j+1}']=r['disagree']
            out[f'{key}_renew{j+1}']=r['different']
        w=(d**2).mean(axis=(-1,-2,-3))
        out[f'share{j+1}']=(u**2).mean(axis=(-1,-2,-3))/np.maximum(1.e-14,w)
        out[f'center{j+1}']=cka(split(a),split(b)).mean(-1)
        out[f'pooled{j+1}']=cka(split(a).reshape(*a.shape[:2],2*AGENDA,-1),
                                 split(b).reshape(*b.shape[:2],2*AGENDA,-1))
    return out


def query(x,d,p,k,width,step,detail=False):
    # Double precision measurement on the saved model. Keep all shadow
    # contrasts fixed across learning checkpoints and matched objectives.
    size=len(x)//2
    g=np.random.default_rng([3261,width,k])
    diff=g.normal(0,SD,size=(size,2*PAIRS,2,p[0].shape[-1]))
    diff=np.concatenate([diff,diff],0)
    known=(x@p[0]+p[1])[:,None]
    z=known+d[:,None]@diff
    y,h=act(z,p)
    actual=y[:,::2]
    other=y[:,1::2]
    pay,keep=event(y)
    base=evaluate(actual,other)
    # Shared first-layer mean, different frozen differences. A single
    # measured activation licenses the *corresponding* axis only.
    assert np.all(d[:,:K,0]==0.) and np.all(d[:,K:,1]==0.)
    oneq=np.stack((actual[:,:,0],other[:,:,1]),axis=2)
    oned=np.stack((other[:,:,0],actual[:,:,1]),axis=2)
    m=act(known,p)[0]
    # Two measurements at control settings, propagated back through the
    # exact response. One uses a nonzero archive for the second axis.
    qv=z[:,:,AGENDA]-known[:,:,AGENDA]
    du=z[:,:,K+AGENDA]-known[:,:,K+AGENDA]
    co=np.stack([-du/QUOTES[0],-qv],axis=-2)
    rec=known+d[:,None]@co
    assert np.max(abs(rec-z))<1e-9
    yrec,_=act(rec,p)
    assert np.max(abs(y-yrec))<1e-8
    midpoint=actual[...,AGENDA:AGENDA+1]
    constant=np.broadcast_to(midpoint,actual.shape)
    slope=(actual[...,AGENDA+2:AGENDA+3]-actual[...,AGENDA+1:AGENDA+2])/(QUOTES[2]-QUOTES[1])
    archive=x[:,None,:,1].reshape(len(x),1,2,K).copy()
    archive[:,:,0]*=.5
    linear=actual[...,AGENDA+1:AGENDA+2]+slope*(archive-QUOTES[1])
    corrected=other+(midpoint-other[...,AGENDA:AGENDA+1])
    bids=dict(blind=base,mid=evaluate(actual,m),known_q=evaluate(actual,oneq),
              known_d=evaluate(actual,oned),both=evaluate(actual,yrec[:,::2]),
              constant=evaluate(actual,constant),offset=evaluate(actual,corrected),
              line=evaluate(actual,linear))
    out=dict(paid=pay.mean(axis=(-1,-2)),self_vote=keep,mae=abs(y[...,:AGENDA]).mean(axis=(-1,-2)),
             lower=base['disagree']/2,lower_vote=base['different']/2,
             single_q=base['disagree_q']/2,single_d=base['disagree_d']/2)
    if detail:
        out.update(geometry(y,h,p))
        # Same ordinary modules with different contrast scale at initialization.
        for size,amp in [('none',0.),('small',.2),('large',3.)]:
            new=act(known+(z-known)*amp,p)[0]
            e,r=event(new)
            out['buy_'+size]=e.mean(axis=(-1,-2))
            out['vote_'+size]=r
    def agg(z):
        return {tag:v.mean(1).reshape(2,-1,REPS).mean(-1) for tag,v in z.items()}
    return agg(out),{label:agg(r) for label,r in bids.items()}


def run(work,widths=(0,16,64),batch=12):
    with np.load(work/'records.npz') as data:
        keys=data['keys']
        hist=data['gains']
    values={}
    bills={}
    for width in widths:
        steps=[0,40,400,440,800] if width==16 else [800]
        for age in steps:
            diagnostics=[]
            methods=[]
            for i in range(0,len(keys),batch):
                part=keys[i:i+batch]
                a,b=rhs(part,hist[i:i+batch])
                with np.load(work/f's{width}_{i}.npz') as ckpt:
                    assert np.array_equal(ckpt['keys'],part)
                    p=[ckpt[f'p{j}_{age}'].astype(float) for j in range(6 if width else 2)]
                d,e=query(a,b,p,int(part[0]),width,age,age==800)
                diagnostics.append(d)
                methods.append(e)
            for target,tag in enumerate(LABELS):
                values[width,age,tag]={k:np.concatenate([z[k][target] for z in diagnostics])
                                    for k in diagnostics[0]}
                for method,r in methods[0].items():
                    bills[width,age,tag,method]={k:np.concatenate([z[method][k][target] for z in methods])
                                      for k in r}
            print(width,age,flush=True)
    return keys,values,bills


def score(work,keys,values,bills):
    def dump(source,method=False):
        names=list(dict.fromkeys(k for r in source.values() for k in r))
        out=[]
        for (w,t,l,*m),r in source.items():
            line=dict(width=w,step=t,target=l)
            if method:line['forecast']=m[0]
            out.append({**line,**{k:r[k].mean() if k in r else '' for k in names}})
        return out
    table(work,'silent_trajectory',dump(values))
    table(work,'silent_predictions',dump(bills,True))
    def diag(k,w=16,t=800,target="outcome"):
        return values[w,t,target][k]
    def pred(m,k='disagree',w=16,t=800,target="outcome"):
        return bills[w,t,target,m][k]
    claims=[
        ('possible_to_pay',diag('paid'),'>',.30),
        ('blind_lower',diag('lower'),'>',.14),
        ('renewal_lower',diag('lower_vote'),'>',.09),
        ('learning_increases',diag('lower')-diag('lower',t=0),'>',.05),
        ('direct_resolves',diag('lower_vote')-diag('lower_vote',target='direct'),'>',.08),
        ('direct_still_uncertain',diag('lower',target='direct'),'>',.04),
        ('wide_lower',diag('lower',64),'>',.08),
        ('symmetric_payment',diag('buy_none'),'>',.25),
        ('affine',pred('line',w=0),'<',.0001),
        ('reveal_q_or_d',pred('known_d','different')-pred('known_q','different'),'>',.02),
        ('exact_both',pred('both'),'<',.0001),
        ('two_scalar',pred('constant')-pred('offset'),'>',.02),
        ('four_scalar',pred('line'),'<',.07),
        ('four_scalar_renew',pred('line','different'),'<',.03),
    ]
    for k in ('1','2'):
        claims.extend([('center_high_'+k,diag('center'+k),'>',.97),
                        ('share_'+k,diag('share'+k),'>',.78),
                        ('offset_low_'+k,diag('offset'+k),'<',.13),
                        ('offset_over_center_'+k,diag('vary'+k)-diag('offset'+k),'>',.20),
                        ('omitted_subset_'+k,diag('center'+k)-diag('pooled'+k),'>',.02)])
    grade(work,'silent_tests',claims,keys)


if __name__=='__main__':
    work=Path(sys.argv[1])
    score(work,*run(work))
