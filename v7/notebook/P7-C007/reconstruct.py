"""Withhold dietary labels while ranking every order-compatible code."""
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from orient import pairs,scores,report,reverse,SIGN
from clinic import observe,act,change
from river import law
from badges import protocol,episodes
from support import child,save_means,table,grade


def judge(path):
    task,head,width,block,step=path.stem.split('_')
    p=dict(np.load(path))
    rows=[]
    _,order,x=law(4,'free')
    for lane in range(len(p['input'])):
        net={k:v[lane].astype(float) for k,v in p.items()}
        seed=child(int(block),lane,42)
        key,perm,hold=protocol(seed)
        events,y,held,site=episodes(seed,task)
        h=observe(net,key[:,None])
        r=change(net,h[:,None,:],events[:,:,1])
        z=act(net,head,r)
        before=(act(net,head,h)>0)==order
        right=(z>0)==y[:,:,1]
        hit=right[np.arange(32)[:,None],np.arange(10),site-1]
        test=(site==hold[:,None])
        q,g=pairs(h,order,np.random.default_rng([seed,7242]))
        full,solo=scores(q)
        truth=1.-2*x[g[:,0],0]
        rival=1.-2*x[perm[g[:,0]],0]
        best=np.argmax(full)
        # Prediction of which orders replace the current ones given a direct
        # announcement about an unseen bank. Fix global naming with one label.
        sign=SIGN[best]*truth[0]*SIGN[best,0]
        recovered=np.mean(sign==truth)
        energy=np.mean((h-h.mean(0))**2)
        frac=np.mean(q*q)/max(1e-12,energy)
        alt=report(full,rival)
        result=report(full,truth)
        single=report(solo,truth)
        maps=full-solo
        code_A=truth if not task.startswith('other') else rival
        code_B=rival if task.startswith(('other','mixed')) else truth
        # A single external alignment point for each kind of statement.
        # Choose the first member of the first pair. Truth labels are used
        # only to fix global complements, never to choose an orientation.
        def rank(scores,anchor):
            raw=SIGN[np.argmax(scores)]
            signed=raw*raw[0]*anchor[0]
            out=np.empty(len(x),dtype=int)
            out[g[:,0]]=signed<0
            out[g[:,1]]=signed>0
            return out
        def forecast(q1,q2):
            # Score all bank holds. In a twin study, score diet changes
            # only where both signs were withheld during network training.
            d=rank(q1,code_A)
            dm=rank(q2,code_B)
            z0=order[:,None,:]^dm[:,None,None]^np.arange(2)[None,:,None]
            ask=site==hold[:,None]
            expected=d[:,None]^np.arange(2)[None,:]
            got=(z>0)[np.arange(32)[:,None],np.arange(10),site-1][ask].reshape(-1,2)
            twins=held[:,0] if task.endswith('Twin') else np.ones(len(h),bool)
            behavior=(np.mean((z[:,:2]>0)[twins]==z0[twins])+np.mean(got==expected))/2
            ideal=(np.mean(y[:,:2,1][twins]==z0[twins])+np.mean(
                y[:,:,1][np.arange(32)[:,None],np.arange(10),site-1][ask].reshape(-1,2)==expected))/2
            return behavior,ideal
        # Behavioral competitor with no hidden coordinates. A simple majority
        # of the six observed map responses recovers the initial diet.
        outcomes=(z>0)
        probe=outcomes[np.arange(len(x))[:,None],np.arange(10),site-1]
        indicated=probe^(np.arange(10)%2)
        tested=((~held)&(site>0))
        pred=(indicated*tested).sum(1)>tested.sum(1)/2
        diet_target=np.where(task.startswith('other'),x[perm,0],x[:,0])
        vote=np.mean(pred==diet_target)
        full_fit,full_gain=forecast(full,full)
        split_fit,split_gain=forecast(solo,maps)
        # Alternative using the other member of the pair for a missing diet
        # response. Opposite diet under either convention means opposite maps.
        twins=held[:,0] if task.endswith('Twin') else np.ones(len(h),bool)
        hidden_d=right[:,:2][twins].mean()
        twin_d=((z[(np.arange(32)^31),:2]<=0)[twins]==y[:,:2,1][twins]).mean()
        response=right.mean()
        # The one-chart ceiling applies to the actual learner's trajectory
        # at exact current accuracy. Mark exceptions separately.
        qualify=bool(before.all()) and response>.90+1e-10
        rows.append(dict(task=task,head=head,width=int(width),step=int(step),
                         block=int(block),lane=lane,now=before.mean(),train=right[~held].mean(),
                         test=hit[test].mean(),diet=right[site==0].mean(),pair_share=frac,
                         identified=recovered,vote=vote,**result,alt=alt['exact'],alt_gap=alt['gap'],
                         solo=single['exact'],solo_gap=single['gap'],
                         post=response,beyond=int(qualify),exact_now=int(before.all()),
                         mapfit=int(np.argmax(maps)==reverse(code_B)),
                         endfit=int(np.argmax(solo)==reverse(code_A)),
                         endgap=report(solo,code_A)['gap'],
                         mapgap=report(maps,code_B)['gap'],
                         one=full_fit,two=split_fit,
                         hidden_d=hidden_d,twin_d=twin_d,
                         one_gain=full_gain,two_gain=split_gain,
                         net_gain=(hidden_d+hit[test].mean())/2,
                         joint=int(np.argmax(solo)==reverse(code_A) and
                                   np.argmax(maps)==reverse(code_B))))
    return rows


def test(out,glob='*.npz',workers=8):
    files=sorted((out/'scratch').glob(glob))
    with ProcessPoolExecutor(workers) as pool:
        rows=sum(list(pool.map(judge,files)),[])
    table(out/'scratch','badge_raw',rows)
    save_means(out,'badges',rows,['task','head','width','step'],omit=['block','lane'])
    return rows


def evaluate(out,rows):
    bykey={(r['block'],r['lane'],r['task'],r['head'],r['step']):r for r in rows}
    keys=sorted(set(k[:2] for k in bykey))
    def values(t,v,step=1500):
        return np.array([[bykey[(*p,t,h,step)][v] for h in ['linear','relu','tanh']]
                         for p in keys])
    def avg(*args):
        return values(*args).mean(1)
    def all_heads(*args):
        return values(*args).astype(bool).all(1)
    def any_head(*args):
        return values(*args).astype(bool).any(1)
    tests=[
       ('whole',all_heads('whole','exact'),'>',.75,True),
       ('alternate',all_heads('other','alt'),'>',.75,True),
       ('misread',any_head('other','exact'),'<',.10,True),
       ('initial',any_head('whole','exact',0),'<',.10,True),
       ('order',any_head('order','exact'),'<',.10,True),
       ('able_control',all_heads('order','exact_now'),'>',.80,True),
       ('gap',avg('whole','gap'),'>',.045),
       ('use',avg('whole','test'),'>',.9),
       ('incompatible',all_heads('mixed','beyond'),'>',.78,True),
       ('mixed_fit',avg('mixed','two')-avg('mixed','one'),'>',.11),
       ('twin_code',all_heads('wholeTwin','exact'),'>',.75,True),
       ('twin_change',all_heads('otherTwin','alt'),'>',.75,True),
       ('twin_veto',avg('wholeTwin','hidden_d'),'<',.62),
       ('twin_lose',avg('wholeTwin','hidden_d'),'>',.38),
       ('twin_fix',avg('wholeTwin','one_gain')-avg('wholeTwin','net_gain'),'>',.20),
       ('twin_interpret',avg('wholeTwin','one_gain')-avg('wholeTwin','two_gain'),'>',.12),
       ('control_limits',avg('orderTwin','hidden_d')-avg('orderTwin','twin_d'),'>',.8),
       ('alternate_limit',avg('mixedTwin','twin_d')-avg('mixedTwin','hidden_d'),'>',.35),
       ('no_split',avg('mixedTwin','two_gain')-avg('mixedTwin','one_gain'),'>',.05)]
    grade(out,'badge_tests',tests,[f'{i}_{j}' for i,j in keys])


if __name__=='__main__':
    import sys
    result=test(Path(sys.argv[1]),*sys.argv[2:])
    if len(sys.argv)==2:
        evaluate(Path(sys.argv[1]),result)
