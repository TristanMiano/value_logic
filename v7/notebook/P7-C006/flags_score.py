"""Prospective decomposition and held-out choice comparisons."""
from itertools import combinations
from pathlib import Path
import sys
from flags import (REGIMES,case,compose,credits,NEW,PZ,DELTA,BASE,Target,
                   exogenous,residual,solve,separate,two)
from support import table, grade, np, meanrow, center, cos, rms, cka
from ferry import worlds, disagree
from ferry_panel import Task, evaluate, WIDE, NEAR, TRIALS


def agree(d,w):
    # Track every state and weight the power-by-flag interaction separately.
    aa,bb=np.array(list(combinations(range(4),2))).T
    rows={}
    for i,(k,p) in enumerate(REGIMES):
        y,h=case(w,k,p)
        truth=solve(y,h,w.idx,y)
        z=d['v1280'][:,i].astype(float)
        r=dict(corr=cos(center(z),center(truth[:,None])).mean(1),
               miss=disagree(z,truth[:,None],w.idx[:,None]).mean(1),
               repeat=disagree(z[:,aa],z[:,bb],w.idx[:,None]).mean(1))
        for tag in ['a','b']:
            v=d[tag][:,i].astype(float)
            effect=(v*PZ[None,None,:,None]).reshape(len(v),4,4,32,-1).mean(2)
            r[tag]=cka(v[:,aa],v[:,bb]).mean(1)
            r[tag+'_contrast']=cka(effect[:,aa],effect[:,bb]).mean(1)
        rows[k,p]=r
    return rows


def block(d,paired):
    keys=d['keys']
    assert np.array_equal(paired['keys'],keys)
    w=exogenous(keys)
    rows={}
    for (k,p),r in agree(d,w).items():
        rows['reliability',k,p,1280]=r
    for st in (80,320,1280):
        for i,(k,p) in enumerate(REGIMES):
            y,h=case(w,k,p)
            t=Target(w,k)
            rr=[]
            for v in d['v'+str(st)][:,i].swapaxes(0,1):
                e=residual(v.astype(float),w.idx,h)
                rr.append(e)
            for a in ([p,'both'] if p=='flip' else [p]):
                out=[]
                for j,e in enumerate(rr):
                    fit=two(old[j],e) if a=='both' else separate(e,p)
                    v=t.plan(compose(*fit,NEW))
                    u=center(fit[1])
                    out.append(dict(gain=t.quality(v),
                                    miss=disagree(v,t.v,t.idx),
                                    close=cos(u,w.u),
                                    run=cos(center(fit[0]),w.r),
                                    g_err=rms(fit[2]-credits(w,k)[2]),
                                    q_err=rms(fit[4]-credits(w,k)[4]),
                                    fit_err=rms(compose(*fit,h)-e),
                                    credit_err=rms(e-y)))
                rows['design',k,a,st]={k1:np.mean([r[k1] for r in out],0) for k1 in out[0]}
            if p=='cross':
                old=rr
    prev=worlds(keys)
    for b,design in [('wide',WIDE),('near',NEAR)]:
        tsets=[]
        for h,j in TRIALS:
            t=Task(prev,h,exchange=True)
            for v in paired['v640'].astype(float).swapaxes(0,2).swapaxes(1,2):
                a=evaluate(prev,v,t,j,design)
                tsets.append(dict(close=a['rays']['close'],run=a['rays']['run'],
                                  gain=a['rays']['gain'],miss=a['rays']['miss'],
                                  common=a['common']['miss'],single=a['single']['gain']))
        rows['condition','neutral',b,640]={k:np.mean([r[k] for r in tsets],0) for k in tsets[0]}
    return rows


def main(work):
    parts=[]
    keys=[]
    for j in range(0,160,16):
        with np.load(work/f'flag{j}.npz') as p,np.load(work/f'paired{j}.npz') as q:
            d=dict(p)
            keys.extend(d['keys'])
            parts.append(block(d,dict(q)))
        print(j,flush=True)
    w=worlds(keys)
    assert len(set(keys))==160
    assert np.all((cos(w.r,w.u)>.55)==(np.arange(160)%2==1))
    assert np.all(abs(cos(w.r,w.u))>.55)
    rows={}
    tables={}
    for tag in parts[0]:
        name,k,p,st=tag
        r={field:np.concatenate([row[tag][field] for row in parts]) for field in parts[0][tag]}
        rows[tag]=r
        for key,mask in [('opposed',slice(0,None,2)),('aligned',slice(1,None,2)),('all',slice(None))]:
            tables.setdefault(name,[]).append(meanrow({f:x[mask] for f,x in r.items()},
                group=key,contract=k,design=p,steps=st))
    for name,t in tables.items():
        table(work,'flags_'+name,t)
    # Standardize each fixed-stratum combination as a pair of independent
    # worlds indexed by draw order. Equal weighting is part of the estimand.
    def panel(k,p,f='gain',st=1280):
        return rows['design',k,p,st][f].reshape(-1,2)
    def contrast(z):
        return z[:,1]-z[:,0]
    def avg(z):
        return z.mean(1)
    def prev(p,f):
        return rows['condition','neutral',p,640][f].reshape(-1,2)
    tests=[
        ('near_hurts_alignment',contrast(prev('near','miss')-prev('wide','miss')),'>',.03),
        ('separation_matters_for_conflict',contrast(prev('wide','single')-prev('wide','gain')),'>',.20),
        ('neutral',avg(panel('neutral','power')),'>',.98),
        ('single_cross',avg(panel('separate','cross','close')),'>',.97),
        ('both_tags_matter',avg(panel('separate','cross')-panel('separate','power')),'>',.025),
        ('contrast_stable',panel('separate','cross','close')[:,1],'>',.97),
        ('joint_credit',avg(panel('separate','cross')-panel('pair','cross')),'>',.04),
        ('good_fit',avg(panel('pair','cross','credit_err')),'<',.025),
        ('bad_inference',avg(panel('pair','cross','close')),'<',.90),
        ('reverse',avg(panel('pair','both')-panel('pair','cross')),'>',.04),
        ('recover_interaction',avg(panel('pair','both','q_err')),'<',.02),
        ('more_fit_small_effect',avg(panel('pair','cross')-panel('pair','cross','gain',80)),'<',.025)]
    grade(work,'flags_tests',tests,[str(a)+'_'+str(b) for a,b in np.reshape(keys,(-1,2))])


if __name__=='__main__':
    main(Path(sys.argv[1]))
