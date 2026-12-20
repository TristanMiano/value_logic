"""Interventions on held histories. CPU evaluation independent of training code."""
from pathlib import Path
import argparse
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.special import expit
from river import law
from support import table, save_means, grade, child


def paths(f,rng,n,length=36):
    """Balance complete histories on final world only, irrespective of network."""
    q=f.shape[1]
    key=np.arange(q)
    batches=[[] for _ in key]
    while min(map(len,batches))<n:
        seq=rng.integers(0,len(f),(2*n*q,length))
        w=np.zeros(len(seq),int)
        for z in seq.T:
            w=f[z,w]
        for i in key:
            batches[i].extend(seq[w==i])
    return np.array([b[:n] for b in batches])


def act(p,head,h):
    if head!='linear':
        x=h@p['hidden']+p['extra']
        h=np.tanh(x) if head=='tanh' else np.maximum(0,x)
    return h@p['output']+p['base']


def change(p,h,t):
    if 'truth' in p:
        z=(h@p['rotate'].T)>0
        if p['truth']=='compiled':
            z=np.concatenate([z[...,:1],z[...,1:]^z[...,:1]],axis=-1)
        w=z@(1<<np.arange(z.shape[-1]))
        return p['manual'][p['events'][t,w]]
    a,b,c=np.split(p['input'][t],3,axis=-1)
    y,z,w=np.split(h@p['state']+p['bias'],3,axis=-1)
    return h+expit(b+z)*(np.tanh(c+expit(a+y)*w)-h)


def observe(p,t):
    # t is (..., length).
    h=np.broadcast_to(p['start'][0],(*t.shape[:-1],p['start'].shape[-1]))
    for event in np.moveaxis(t,-1,0):
        h=change(p,h,event)
    return h


def bits(i,b):
    k=b.shape[1]-1
    assert k%2==0
    m=1<<i
    others=b.sum(1)-b[:,i]
    train=np.flatnonzero((others%2==0)&(b[:,i]==0))
    test=np.flatnonzero((others%2==1)&(b[:,i]==0))
    return train,test,m


def factor(h,i,b):
    # Geometric calibration only on even configurations of the other bits.
    train,_,m=bits(i,b)
    x,y=h[train],h[train|m]
    c=(x+y).mean((0,1))*.5
    direction=(y-x).mean((0,1))
    norm=np.linalg.norm(direction)
    q=direction/max(norm,1e-10)
    # Fit the reflection to mean state per configuration.
    xp,yp=x.mean(1),y.mean(1)
    u,v=(xp+yp)*.5-c,(xp-yp)*.5
    vals,vec=np.linalg.eigh(v.T@v-u.T@u)
    return c,q,vec[:,::-1],vals[::-1]


def pairs(obs,b,i,rng):
    # All test configurations. Repeat each recipient for either donor value.
    _,test,m=bits(i,b)
    worlds=np.r_[test,test|m]
    other=(len(b)-1)^m
    n=obs.shape[1]
    base=np.repeat(worlds,n)
    reps=np.tile(np.arange(n),len(worlds))
    partner=base^other
    assert np.isin(partner,worlds).all()
    # Donors shared across paired recipients with opposite maps.
    table=rng.choice(test,(len(b),n))
    j=np.minimum(base,partner)
    donor=table[j,reps]
    outcome=(base^m)
    # Variable new map/sign for diet trials. For map trials reset the diet.
    site=rng.integers(1,b.shape[1],size=len(base)) if i==0 else np.zeros_like(base)
    update=4*site+rng.integers(0,2,len(base))
    return base,reps,donor,outcome,update,site


def score_change(p,head,h,base,goal,tokens,site,i,f,l):
    # Now and after a fresh announced assignment. For a map edit measure
    # the affected order separately and check collateral damage to others.
    k=l.shape[1]
    j=np.arange(len(h))
    right=(act(p,head,h)>0)==l[goal]
    nex=(act(p,head,change(p,h,tokens))>0)==l[f[tokens,goal]]
    target=np.ones(k,bool) if i==0 else (np.arange(k)==i-1)
    target_next=site-1 if i==0 else np.full(len(h),i-1)
    return dict(now=right[:,target].mean(), next=nex[j,target_next].mean(),
                rest=right[:,~target].mean() if i else nex.mean(),
                both=(right.all(1)&nex.all(1)).mean())


def probe(p,head,h,i,b,f,l,history,rng,include=()):
    c,q,V,ss=factor(h,i,b)
    base,reps,donor,goal,s,site=pairs(history,b,i,rng)
    curr=history[base,reps]
    n=len(curr)
    x=curr-c
    answer=((x@q)>0)==b[base,i]
    # Variability of natural states around the world centroids.
    cent=h.mean(1)
    err=np.linalg.norm(curr-cent[base],axis=1).mean()
    drift=np.linalg.norm(cent[goal]-cent[base],axis=1).mean()
    # Interactions across contexts that defeat the additive displacement.
    movement=(cent[goal]-cent[base])*(1-2*b[base,i:i+1])
    purity=(movement.mean(0)**2).sum()/np.maximum(1e-12,(movement**2).sum(1).mean())
    info=dict(report=answer.mean(),noise=err/max(drift,1e-12),pure=purity)
    def intervention(tag,edit,encoded=False):
        if encoded:
            origin=np.tile(base,2)
            out=np.r_[base&~(1<<i),base|(1<<i)]
            t,at=np.tile(s,2),np.tile(site,2)
        else:
            origin,out,t,at=base,goal,s,site
        change_score=score_change(p,head,edit,origin,out,t,at,i,f,l)
        for key,v in change_score.items():
            info[tag+'_'+key]=v
        info[tag+'_distance']=np.linalg.norm(edit-cent[out],axis=1).mean()/max(drift,1e-12)
        if tag=='copy':
            different=origin!=out
            new=act(p,head,edit)>0
            hit=(new==l[out])
            target=np.ones(l.shape[1],bool) if i==0 else np.arange(l.shape[1])==i-1
            info['copy_changed']=hit[different][:,target].mean()
            info['copy_unchanged']=hit[~different][:,target].mean()
        if encoded and i==0 and head=='linear':
            assert change_score['now']<=.75+1e-9
    intervention('identity',curr)
    intervention('matched',history[goal,reps])
    sources=history[np.r_[donor,donor|(1<<i)], np.tile((reps+1)%history.shape[1],2)]
    first=np.tile(curr,(2,1))
    def copy(tag,R):
        intervention(tag,first+((sources-first)@R)@R.T,True)
    copy('copy',q[:,None])
    intervention('toggle',curr-2*(x@q)[:,None]*q)
    direction=rng.normal(size=len(c))
    direction/=np.linalg.norm(direction)
    copy('random',direction[:,None])
    U=np.linalg.qr(rng.normal(size=(len(c),b.shape[1])))[0]
    intervention('sham',curr-2*(x@U)@U.T)
    for r in sorted(set((1,b.shape[1],*include))):
        axes=V[:,:r]
        intervention('mirror'+str(r),curr-2*(x@axes)@axes.T)
    # A copy of the current bank readouts alone. For a linear reader, use
    # the least displacement that reverses the relevant logits exactly.
    if head=='linear':
        diff=-2*act(p,head,curr)
        if i:
            diff[:,np.arange(l.shape[1])!=i-1]=0
        edit=curr+diff@np.linalg.pinv(p['output'])
        intervention('orders',edit)
        adjust=curr-2*(x@q)[:,None]*q
        ideal=act(p,head,curr)+diff
        dual=adjust+(ideal-act(p,head,adjust))@np.linalg.pinv(p['output'])
        intervention('dual',dual)
    else:
        for key in ['now','next','rest','both','distance']:
            info['orders_'+key]=-1.
            info['dual_'+key]=-1.
    return info


def audit(task):
    path,rep,bits_to_test=task
    style,head,width,k,block,domain,mass,selection,step=path.stem.split('_')
    width,k,block,step=map(int,[width,k,block,step])
    f,l,b=law(k,style)
    params=dict(np.load(path))
    a=params.pop("batch_acc")
    rows=[]
    for lane in range(len(a)):
        p={key:v[lane].astype(float) for key,v in params.items()}
        rng=np.random.default_rng([block,lane,7101])
        fit=observe(p,paths(f,rng,rep))
        test=observe(p,paths(f,rng,rep,length=48))
        good=(act(p,head,test)>0)==l[:,None,:]
        for i in range(min(k+1,bits_to_test)):
            z=probe(p,head,fit,i,b,f,l,test,rng)
            rows.append(dict(style=style,head=head,width=width,banks=k,mass=float(mass),
                             feed=selection,step=step,bit=i,block=block,lane=lane,
                             correct=good.mean(),all_orders=good.all(2).mean(),**z))
    return rows


def panel(out,paths,rep=12,workers=8,name='recurrent',bits_to_test=5):
    work=[(p,rep,bits_to_test) for p in sorted(paths)]
    with ProcessPoolExecutor(workers) as pool:
        rows=sum(list(pool.map(audit,work)),[])
    table(Path(out)/'scratch',name+'_raw',rows)
    save_means(out,name,rows,['style','head','width','banks','mass','feed','step','bit'],
               omit=['block','lane'])
    return rows


def judge(out,rows):
    # Each independent fit receives its own history panels. Paired across arms.
    by_key={}
    for v in rows:
        key=tuple(v[z] for z in 'style head width bit step'.split())
        pair=(v['block'],v['lane'])
        assert pair not in by_key.setdefault(key,{})
        by_key[key][pair]=v
    tests=[]
    def measure(s,h,var,w=32,i=0,t=4000):
        arm=by_key[(s,h,w,i,t)]
        return np.array([arm[p][var] for p in pairs])
    for s in ['need','loop']:
        pairs=sorted(by_key[(s,'relu',32,0,4000)])
        L=lambda v:measure(s,'linear',v)
        R=lambda v:measure(s,'relu',v)
        real=(L('correct')>.95)&(R('correct')>.95)
        joint=(L('toggle_now')<.10)&(L('toggle_next')>.70)&(L('orders_next')<.20)
        tests.extend([
            (s+'_able',real,'>',.65,True),
            (s+'_decode',L('report'),'>',.88),
            (s+'_pair',real&joint,'>',.55,True),
            (s+'_full',L('dual_both')-L('orders_both'),'>',.55),
            (s+'_mirror',L('mirror5_both')-L('sham_both'),'>',.35),
            (s+'_copy',R('copy_now'),'>',.84),
            (s+'_opposite',R('copy_changed')-L('copy_changed'),'>',.62),
            (s+'_all',R('copy_both'),'>',.60),
            (s+'_map',np.mean([measure(s,'relu','copy_both',i=i) for i in range(1,5)],axis=0),'>',.68),
            (s+'_competitor',R('copy_now')-measure(s,'tanh','copy_now'),'>',.11),
            (s+'_learn',R('copy_now')-measure(s,'relu','copy_now',t=0),'>',.31)])
    tests.extend([
        ('correlation',measure('free','relu','copy_both')-
         measure('need','relu','copy_both'),'>',.07),
        ('need_match',(measure('need','linear','correct')>.99)&
                      (measure('need','relu','correct')>.99),'>',.83,True)])
    grade(out,'state_tests',tests,[f'{a}_{b}' for a,b in pairs])


def size_test(out,rows):
    tests=[]
    bykey={(v['block'],v['lane'],v['style'],v['head'],v['width']):v for v in rows
           if v['bit']==0 and v['step']==4000}
    pairs=sorted(set(k[:2] for k in bykey))
    def get(s,h,var,w):
        return np.array([bykey[p+(s,h,w)][var] for p in pairs])
    for s in ['need','loop']:
        def grow(h,v):
            return get(s,h,v,64)-get(s,h,v,8)
        tests.extend([
            (s+'_usable',get(s,'relu','copy_now',64),'>',.83),
            (s+'_gain',grow('relu','copy_both'),'>',.22),
            (s+'_cross',get(s,'linear','dual_both',64)-get(s,'linear','orders_both',64),'>',.62),
            (s+'_measure',grow('linear','correct'),'>',.015)])
    grade(out,'size_tests',tests,[f'{a}_{b}' for a,b in pairs])


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('out',type=Path)
    ap.add_argument('--pattern',default='*.npz')
    ap.add_argument('--rep',type=int,default=12)
    ap.add_argument('--workers',type=int,default=8)
    ap.add_argument('--bits',type=int,default=5)
    ap.add_argument('--study',choices=['geometry','size'])
    p=ap.parse_args()
    rows=panel(p.out,(p.out/'scratch').glob(p.pattern),p.rep,p.workers,name=p.study or 'recurrent',bits_to_test=p.bits)
    if p.study=='geometry':
        judge(p.out,rows)
    if p.study=='size':
        size_test(p.out,rows)
