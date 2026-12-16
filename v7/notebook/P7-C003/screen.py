"""Who agrees to the same suppression? Reuse the screens and histories."""
from pathlib import Path
import numpy as np
import sys
import library as L
from garble_run import fit
from garble import design
from measure import table


def review(work,d,kind):
    cuts,map=design(d)
    m=map.sum(axis=0)
    simple=np.flatnonzero(m==d-1)
    n=len(simple)
    out=[]
    old=np.load(work/f'garble_{d}_{kind}.npz')
    assert np.all(old['held_own']==1)
    for step in range(0,192,8):
        seeds=781341677+34179*d+np.arange(step,step+8)
        model=fit(L.batches(seeds,d,64),seeds,kind)
        for j in range(4):
            seed=int(seeds[2*j])
            X=L.questions([seed,921],512,d,d)
            w,z=L.view(cuts@X)
            earnings=np.stack([(w*np.max(s*z,axis=-1)/d)@map for s in (1,-1)])
            gains=(w*model(z))@map
            extra=gains-np.maximum(0.,gains[:,:,:1])
            sel=slice(2*j,2*j+2)
            owner=extra[sel]
            other=extra[[(2*j+2)%8,(2*j+3)%8]]
            rival=owner[::-1]
            jstar=owner.argmax(axis=-1)
            good=owner>.01
            strong=good.any(axis=-1)
            assert np.isclose(strong.mean(),old['pay'][step//2+j])
            final=earnings[:,:,:1]-earnings
            true_at=np.take_along_axis(final,jstar[...,None],axis=-1)[...,0]
            visible=np.maximum(gains[sel].max(axis=-1),0)
            raw=np.maximum(gains[sel,:,0],0)
            t=earnings[:,:,0]
            def quality(y):
                # Paying for evidence versus taking no ticket. Ignore
                # the separate price of the option to merge.
                b=y.clip(0,1)
                return (b*t-.5*b**2).mean()/(.5*t**2).mean()
            for p,who in [(other,'same'),(rival,'opposed')]:
                accept=np.take_along_axis(p,jstar[...,None],axis=-1)[...,0]>.01
                active=(p>.01).any(axis=-1)
                out.append(dict(who=who,any=strong.mean(),recipient=active.mean(),
                     both=(strong&active).mean(),any_common=((p>.01)&good).any(axis=-1).mean(),
                     recommended=(strong&accept).mean(),exact=(strong&(p.argmax(axis=-1)==jstar)
                                                    &active).mean(),
                     severe=(strong&(true_at>.01)).mean(),
                     direct=good[:,:,simple[0]].mean(),
                     one=good[:,:,simple].mean(),single_offer=good[:,:,1:].mean(),
                     any_two=good[:,:,simple].any(axis=-1).mean(),
                     any_two_severe=(good[:,:,simple]&(final[:,:,simple]>.01)).any(axis=-1).mean(),
                     free_filter_weak=(owner.max(axis=-1)>1.e-6).mean(),
                     free_inner_loss=np.where(owner.max(axis=-1)>1.e-6,true_at,0.).mean(),
                     quality=quality(raw),promised=quality(visible),
                     delivered=quality(visible)-(visible.clip(0,1)*true_at).mean()/
                          (.5*t**2).mean()))
    reports=[]
    for who in ('same','opposed'):
        rows=[a for a in out if a['who']==who]
        x={k:np.mean([a[k] for a in rows]) for k in rows[0] if k!='who'}
        reports.append(dict(d=d,kind=kind,who=who,**x,n_simple=n,
                 share=x['recommended']/x['any'],agree=x['any_common']/x['both']))
    table(work,f'screen_{d}_{kind}',reports)


if __name__=='__main__':
    review(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
