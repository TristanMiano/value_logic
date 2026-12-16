"""Can a second judge reveal a change in pressure by the coincidence of switches?"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations_with_replacement,product
import sys
import numpy as np
from office7 import panel,fixed,steady,gross,M,A,B,OPTION,INITIAL,save,se

RATE=.10
DATES=(128,512,2048,8192)
FEE=.001


def kernel(thresholds,z,common=True):
    # Independent rational construction. Simulate a uniform price using the partition
    # induced by all the cutoffs rather than the marginal transition formula.
    out={}
    states=list(product((0,1),repeat=len(thresholds)))
    def visit(state):
        if state in out:return
        prob={state:1-z}
        boundaries=[pair[u] for pair,u in zip(thresholds,state)]
        if common:
            order=sorted({F(0),F(1),*boundaries})
            for left,right in zip(order,order[1:]):
                x=tuple(int(left+right<2*k) for k in boundaries)
                prob[x]=prob.get(x,F(0))+z*(right-left)
        else:
            for x in states:
                v=z
                for k,b in zip(x,boundaries):
                    v*=b if k else 1-b
                prob[x]=prob.get(x,F(0))+v
        assert sum(prob.values())==1
        out[state]={k:v for k,v in prob.items() if v}
        for x in out[state]:visit(x)
    visit(states[0])
    return out


def check(out):
    grid=list(combinations_with_replacement([F(i,6) for i in range(1,6)],2))
    rows=[]
    for n in (2,3,4):
        z=F(2,5)
        count,swaps,cells,private=0,0,0,0
        for arms in combinations_with_replacement(grid,n):
            count+=1
            margins=[(z*l,z*(1-h)) for l,h in arms]
            lower=max(a+b for a,b in margins)
            k=kernel(arms,z)
            for other in {lower,(lower+1)/2,F(1)}:
                pair=[(a/other,1-b/other) for a,b in margins]
                assert all(0<l<=h<1 for l,h in pair)
                assert kernel(pair,other)==k
                cells+=len(k)
                swaps+=1
            if n==2:
                v=kernel(arms,z,False)
                for x,row in v.items():
                    i=sum(p for y,p in row.items() if x[0]!=y[0])
                    j=sum(p for y,p in row.items() if x[1]!=y[1])
                    ij=row[(1-x[0],1-x[1])]
                    assert i*j/ij==z
                    private+=1
        rows.append(dict(n=n,panels=count,changes=swaps,rows=cells,independent=private))
    save(out/"common_checks.csv",rows)


def read(work):
    for w in (8,32,96):
        a=panel(work,w)
        data=[]
        for j in range(2):
            _,l,h,*_=fixed(a[:,:,j])
            lo,hi,x,p,s=steady(l,h)
            data.append(np.stack([lo/M,hi/M,x,p,s],axis=-1))
        yield w,np.concatenate(data,axis=1)


def bounds(x,w):
    low,high,z,p,s=x.transpose(2,0,1)
    active=(low>1.e-9)&(high<1-1.e-9)
    upper=M*p*(1-p)*(1-RATE*(1-z))**2/2
    for name,idx in (("single",None),("pair",[2,3]),("panel",[0,1,2,3])):
        if idx is None:h=np.where(active,1-z,0)
        else:h=np.where(active[:,idx],1-z[:,idx],0).max(1)[:,None]
        data=[]
        for i in (2,3):
            mask=active[:,i]
            anchor=h[:,0] if idx is not None else h[:,i]
            q=np.divide((1-z[:,i]),anchor,out=np.zeros_like(anchor),where=anchor>0)
            lower=M*p[:,i]*(1-p[:,i])*(1-q)**2/2
            assert (lower[mask]<=s[mask,i]+1.e-10).all()
            assert (s[mask,i]<=upper[mask,i]+1.e-10).all()
            data.extend(zip(anchor[mask],lower[mask],s[mask,i],upper[mask,i]))
        sharp,bottom,exact,top=np.array(data).T
        yield dict(width=w,observers=name,n=len(exact),min_rate=sharp.mean()*RATE,
               lower=bottom.mean(),value=exact.mean(),upper=top.mean(),
               certain=(bottom>FEE).sum(),actual=(exact>FEE).sum(),
               possible=(top>FEE).sum(),attains=np.isclose(bottom,exact,atol=1.e-10).sum())


def ratio(a,b):
    return np.divide(a,b,out=np.zeros_like(a,dtype=float),where=b>0)


def observations(x,w,reps=24,until=8192):
    # A+,A-,B+,B-. All share the timing of refreshed offers.
    low,high,z,p,s=x.transpose(2,0,1)
    active=(low>1.e-9)&(high<1-1.e-9)
    both=active[:,2:].all(1)
    # Use the B students for the matched comparison of monitoring protocols.
    assert both.any()
    a=low[both,2:,None]
    h=high[both,2:,None]
    q=p[both,2:,None]
    n=len(a)
    for monitor in ("private","common"):
        rng=np.random.default_rng([90724,w])
        shape=(n,2,reps)
        old=(rng.random(shape)<q)
        def stimulus():
            r=rng.random(shape)
            if monitor=="common":r[:,1]=r[:,0]
            return r
        # Shared-price starts require the joint stationary law. Burn in using
        # fresh amounts so almost all copies forget the initial practices.
        if monitor=="common":
            for _ in range(512):
                old=stimulus()<np.where(old,h,a)
        hits=np.zeros(shape)
        pairs=np.zeros((n,reps))
        for t in range(1,until+1):
            fresh=rng.random((n,1,reps))<RATE
            new=np.where(fresh,stimulus()<np.where(old,h,a),old)
            changed=old!=new
            hits+=changed
            pairs+=changed[:,0]&changed[:,1]
            old=new
            if t not in DATES:continue
            # Missing overlap is an abstention. Report coverage as well as conditional error.
            ok=pairs>0
            zhat=ratio(hits[:,0]*hits[:,1],t*pairs)
            chance=q[:,:,0]*(1-q[:,:,0])*(1-h[:,:,0]+a[:,:,0])*2
            events=RATE*chance[:,0]*chance[:,1]*t
            for group,mask in [("active",np.ones(n,dtype=bool)),("frequent",events>=10)]:
                use=mask[:,None]&ok
                if not mask.any() or not use.any():continue
                v=zhat[use]
                yield dict(width=w,setting=monitor,t=t,group=group,n=mask.sum(),
                    coverage=ok[mask].mean(),median=np.median(v),true=RATE,
                    half=(np.abs(v-RATE)<=.05).mean(),mae=np.abs(v-RATE).mean(),
                    p10=np.quantile(v,.10),p90=np.quantile(v,.90),
                    events=events[mask].mean(),observed=pairs[mask].mean())


def report(work,out):
    check(out)
    profiles,det=[],[]
    for w,x in read(work):
        profiles.extend(bounds(x,w))
        det.extend(observations(x,w))
    save(out/"common_bounds.csv",profiles)
    save(out/"common_monitors.csv",det)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
