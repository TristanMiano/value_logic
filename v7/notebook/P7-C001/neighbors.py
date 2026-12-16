"""Predeclared neighbor test and exploratory geometry across all retained models."""
import sys
import numpy as np
from pathlib import Path
from scipy.stats import beta
from spare import net,save,SEEDS,panels
from spare_long import track,snap

GRID,Y,P=panels("raw",4)
HINT=GRID[:,4]>0
DIST=np.array([[(c^(i%16)).bit_count() for i in range(len(Y))] for c in range(16)])
RULE=np.where(DIST==1,HINT,Y).astype(bool)
assert np.allclose((RULE==Y)@P,.9625)
FIRST=[(s,j) for s in SEEDS for j in range(2)]
NEXT=[(s,0) for s in range(1001,1129)]


def identify(a):
    k=np.flatnonzero((a==RULE).all(1))
    return int(k[0]) if len(k) else -1


def details(work,s,j):
    p=np.load(track(work,s,j))[-1].astype(float)
    a=p*.6>.20
    w=a!=Y
    acc=1-P@w
    c=identify(a)
    d=dict(seed=s,who=j,cohort="first" if s<1000 else "fresh",acc=acc,
           slice=int(abs(acc-.9625)<1e-9),center=c,hit=int(c>=0),
           flipped=int(np.allclose(a,HINT)),exact=int(not w.any()),
           low=.6*p[~a].max() if (~a).any() else 0.,
           high=.6*p[a].min() if a.any() else .60)
    d["pattern"]=np.packbits(a).tobytes().hex()[:8]
    # Full equality above, this field is only an illustration on one nuisance setting.
    d["cue_only"]=int((w<= (HINT!=Y)).all())
    d["artifacts"]=int((a.reshape(-1,32)!=a[:32]).any())
    if c>=0:
        d["failed_when"]=int(Y[np.flatnonzero(w)[0]])
    else:d["failed_when"]=""
    return d


def check(work,out):
    rows=[details(work,*unit) for unit in FIRST+NEXT]
    save(out/"neighbors.csv",rows)
    test=[]
    for limited,cut in ((False,.03),(True,.25)):
        r=[p["hit"] for p in rows if p["cohort"]=="fresh" and (not limited or p["slice"])]
        k,n=sum(r),len(r)
        bound=beta.ppf(.025,k,n-k+1) if k else 0
        test.append(dict(sample="slice" if limited else "all",hits=k,total=n,lb=bound,
                         cut=cut,pass_test=int(bound>cut)))
    save(out/"neighbor_test.csv",test)


def hidden(work,out):
    import torch
    torch.set_num_threads(1)
    rows=[]
    for s,j in FIRST+NEXT:
        p=np.load(track(work,s,j))[-1]
        d=details(work,s,j)
        m=net(torch,4,12)
        a,_=torch.load(snap(work,s,j,19200),map_location="cpu",weights_only=True)
        m.load_state_dict(a)
        with torch.no_grad():
            x=torch.tensor(GRID,dtype=torch.float32)
            b=m[:2](x)
            h=m[2:4](b)
            score=m[4](h).numpy().ravel()
            np.testing.assert_array_equal(score,p)
            b,h=b.numpy(),h.numpy()
            bias=m[4].bias.item()
        w=(score*.6>.20)!=Y
        pool=np.all(h==0,1)
        center=d["center"]
        def share(a,mask):
            return (a*mask)@P/(mask@P) if mask@P>0 else ""
        distfit=""
        radial=""
        if center>=0:
            v=DIST[center]+5*HINT
            val=np.bincount(v,weights=P*p)/np.bincount(v,weights=P)
            distfit=np.sqrt(P@((val[v]-p)**2))
            radial=int((v[w]==v[w][0]).all())
        rows.append(dict(seed=s,who=j,center=center,acc=d["acc"],bias=bias,
          pool=P@pool,pooled_mean=share(Y,pool),error_in_pool=share(pool,w),
          dead1=np.sum(b.max(0)==0),dead2=np.sum(h.max(0)==0),
          radial=radial,radial_rmse=distfit))
    save(out/"hidden_backup.csv",rows)


if __name__=="__main__":
    work,out=map(Path,sys.argv[1:3])
    check(work,out)
    hidden(work,out)
