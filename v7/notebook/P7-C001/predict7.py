"""Score the frozen five comparisons and the first-refusal predictions."""
import numpy as np
import sys
from pathlib import Path
from scipy.stats import beta,t
from transfer7 import (WIDTHS,OFF,GROUPS,TYPES,PREFIX,COUNT,COST,ETA,P,Y,
                       save,kernels,premium,location)

HYP=(
    ("shared_base","pair_base",.28,.10),
    ("cells_base","pair_base",.25,.08),
    ("pair_fs","pair_ff",.25,.08),
    ("pair_ffs","pair_ff",.28,.08),
    ("shared_fs0","pair_fs0",.95,.60),
)


def load(work,w):
    out={}
    for off in OFF:
        with np.load(location(work,w,off)) as f:
            for k in f:out.setdefault(k,[]).append(f[k])
    return {k:np.concatenate(v,1 if k=="z" else 0) for k,v in out.items()}


def category(u,gram):
    r=gram[:,2,3]
    t=u[:,2]
    d=premium(u,P)
    h=np.array([P-1,-P,1-P,P])
    m0=t*(gram[:,2]@h)
    m1=t*(gram[:,3]@h)
    b1=d-ETA*m0
    bf=d-m0
    lim=d-(m0-r*m1)/np.maximum(1-r*r,1.e-12)
    danger=(r>1-1.e-9)|(r<0)|(abs(t)<1.e-9)
    for v in (b1,bf,lim):danger|=abs(v-COST)<1.e-8
    return np.select([d<=COST,danger,b1<COST,lim<COST,bf>COST],
                     ["initial","edge","first","later","never"],default="split")


def check(w,stats):
    for a,b,prior,cut in HYP:
        diff=stats[a][:,-1].astype(float)-stats[b][:,-1]
        n=len(diff)
        delta=diff.std(ddof=1)*t.ppf(1-.025/len(HYP),n-1)/np.sqrt(n)
        plus=int((diff>0).sum())
        minus=int((diff<0).sum())
        low=beta.ppf(.025/10,plus,n-plus+1) if plus else 0
        high=beta.ppf(1-.025/10,minus+1,n-minus) if minus<n else 1
        yield dict(width=w,high=a,low=b,forecast=prior,cut=cut,est=diff.mean(),
             lo=diff.mean()-delta,hi=diff.mean()+delta,yes=plus,no=minus,
             cp_lo=low-high,passes=int(diff.mean()-delta>cut),primary=int(w==32))


def report(work,out):
    checks=[]
    summary=[]
    examples=[]
    points=[]
    for w in WIDTHS:
        s=load(work,w)
        checks.extend(check(w,s))
        n=len(s["u"])
        masks=dict(kernels(s["k"]))
        first=(s["z"]==0).argmax(0)+1
        assert (s["z"]==0).any(0).all()
        indiv=[dict(width=w,seed=OFF[0]+i,r=s["k"][i,2,3],
                    oppose=s["k"][i,2,1],u10=s["u"][i,2],u01=s["u"][i,1])
               for i in range(n)]
        for name in TYPES:
            for key in PREFIX:
                a=s[name+"_"+key]
                v=s["v_"+name+"_"+key]
                assert a.shape==(n,513)
                assert (a[:,-1]==(premium(v,P)>COST)).all()
                summary.append(dict(width=w,name=name,pre=key,before=a[:,0].sum(),
                    final=a[:,-1].sum(),mean=a[:,:-1].mean(),
                    always=a.all(1).sum(),never=(~a).all(1).sum(),
                    returns=(np.diff(a*1,axis=1)>0).any(1).sum(),
                    after64=(np.diff(a[:,64:]*1,axis=1)!=0).any(1).sum(),
                    mae=abs(v-Y).mean(),bid=premium(v,P).mean(),
                    ends_cost=a[:,:-1].sum(1).mean()*COST))
            a=s[name+"_base"]
            before=category(s["u"],masks[name if name!="native" else "shared"])
            after=a[np.arange(n),first]
            if name!="native":
                assert a[before=="never"].all()
                assert not after[before=="first"].any()
                assert after[(before=="split")|(before=="later")].all()
            for k in np.unique(before):
                g=before==k
                points.append(dict(width=w,name=name,case=k,n=g.sum(),
                    stays=a[g].all(1).sum(),after=after[g].sum(),last=a[g,-1].sum(),
                    rank4=(np.linalg.eigvalsh(masks.get(name,masks["shared"])[g])[:,0]>1e-9).sum()))
            for i,v in enumerate(indiv):
                v["pred_"+name]=before[i]
                v["refused_"+name]=int((~a[i]).any())
                for key in PREFIX:v[name+"_"+key]=int(s[name+"_"+key][i,-1])
        examples.extend(indiv)
    save(out/"feature_checks.csv",checks)
    save(out/"feature_modes.csv",summary)
    save(out/"feature_cases.csv",points)
    save(out/"feature_agents.csv",examples)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
