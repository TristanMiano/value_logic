"""Causal gate manipulation and sensitivity to compute, skill and calibration.
Exploratory from the frozen network cohorts. Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np

from net_value import center, assess
from net_pop import roster, STEPS
from net_views import choices, related
from measure import table


def rules(f,y,t,fee=.88):
    calibrated,cut,stats=assess(f,y,t)
    var=t.var(axis=1)
    active=(cut>0)&(cut<=fee*.0008*var)
    price=.0032*calibrated.var(axis=1)/(.0032*var)
    return active,price,calibrated


def selected(net,truth,index):
    core,cost,v=assess(net,truth,truth)
    # Test the exact price identity in the uncapped positive case.
    a,b=center(net),center(truth)
    den=np.sqrt((a*a).mean(axis=1)*(b*b).mean(axis=1))
    rho=np.divide((a*b).mean(axis=1),den,out=np.zeros_like(den),where=den>0.)
    if np.any(~np.isfinite(rho)):
        raise ValueError(index)
    mask=(v['scale']>0)&(v['scale']<1.75)
    assert np.allclose(core.var(axis=1)[mask]/b.var(axis=1)[mask],rho[mask]**2)
    assert np.allclose(cost,v['actual'])
    return rho**2


def run(work):
    rows,curves,match=[],[],[]
    for d in (3,4):
        for m in (6,96):
            X,T,Y,A=roster(d,m)
            store={w:np.load(work/f'net_{d}_{m}_{w}.npy') for w in (0,2,8,32,-32)}
            for w,pred in store.items():
                for step,f in zip(STEPS if w else [0],pred):
                    index=dict(d=d,n=m,width=w,steps=step)
                    e=selected(f,T,index)
                    a,ratio,core=rules(f,A,T)
                    b,rr,ref=rules(f,T,T)
                    hi,rh,_=rules(f,A,T,1.35)
                    rows.append(dict(**index,rho_square=e.mean(),valid=a.mean(),
                            oracle=b.mean(),error=np.mean(a!=b),larger=hi.mean(),
                            causal_drop=np.mean(hi&~a),
                            actual=np.mean(a*ratio),truth=np.mean(rr*b),
                            private=np.mean(.0032*core.var(axis=1)*a),
                            restored=np.mean(.0032*core.var(axis=1)*hi)))
            C=store[32][2]
            for alpha in np.linspace(0.,1.,11):
                f=(1-alpha)*store[0][0]+alpha*C
                stats=choices(f,A,T,.88)
                curves.append(dict(d=d,n=m,fraction=alpha,
                          **{k:stats[k].mean() for k in ['skill','activate','retention',
                             'candidate_dual','candidate_literal','net']}))
            # Descriptive matched support. Match entire blocks without
            # replacement on mean centered skill. Do not pair within a
            # block on an outcome of the training intervention.
            for w1,t1,w2,t2 in ((2,768,32,48),(8,192,32,48),(2,192,32,192)):
                p,q=[store[w][STEPS.index(t)] for w,t in ((w1,t1),(w2,t2))]
                v,z=[choices(f,A,T,.88) for f in (p,q)]
                delta=abs(v['skill'][:,None]-z['skill'][None,:])
                used=set()
                other=set()
                comparison=[]
                for k in np.argsort(delta.ravel()):
                    i,j=divmod(int(k),len(delta))
                    if delta[i,j]>.005:
                        break
                    if i not in used and j not in other:
                        used.add(i)
                        other.add(j)
                        comparison.append((i,j))
                keys=['skill','activate','relprice','candidate_literal','candidate_dual']
                diffs={k:np.mean([z[k][j]-v[k][i] for i,j in comparison])
                       if comparison else np.nan for k in keys}
                match.append(dict(d=d,n=m,left=w1,t1=t1,right=w2,t2=t2,
                                blocks=len(comparison),**diffs))
    table(work,'net_assay',rows)
    table(work,'net_blend',curves)
    table(work,'net_matched',match)


if __name__=='__main__':
    run(Path(sys.argv[1]))
