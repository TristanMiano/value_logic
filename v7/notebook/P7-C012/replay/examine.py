"""Read-only C012 checks. No imports of either study. Codex (GPT-6)."""
from pathlib import Path
import csv
import os
for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[var]="1"

import numpy as np
from scipy.stats import binomtest, t

CYCLE=Path(__file__).resolve().parents[1]
LESSON=CYCLE/"lesson"/"tables"
LINE=CYCLE/"lineage"
WIDTHS=(32,64)


def read(folder,name):
    with (folder/(name+".csv")).open(encoding="utf8",newline="") as file:
        return list(csv.DictReader(file))


def same(a,b,e=2.e-9):
    np.testing.assert_allclose(a,b,rtol=0,atol=e)


def boards(seed,width,key,n):
    rng=np.random.default_rng([32170,width,seed,key])
    return rng.integers(-65536,65537,size=(n,7,2))/65536


def play(x,units):
    """Recover game margins from a total-holdings rather than difference recursion."""
    lots=x@units.T
    sums=np.pad(np.cumsum(lots,axis=1),((0,0),(1,0),(0,0)))
    take=lots
    for length in range(2,7):
        total=sums[:,length:]-sums[:,:-length]
        take=total-np.minimum(take[:,1:],take[:,:-1])
    left,right=(sums[:,-1]-2*take[:,i] for i in (1,0))
    assert np.all(np.maximum(left,right)+np.roll(np.maximum(left,right),len(units)//2,axis=1)<=0)
    assert np.all(np.maximum(left,right)<=lots[:,::2].sum(1)-lots[:,1::2].sum(1))
    return np.stack([left,right],axis=2)


def openings(x):
    angle=np.arange(1,32,2)*np.pi/16
    units=np.rint(4096*np.c_[np.cos(angle),np.sin(angle)])/4096
    y=play(x,units)
    return y[:,:,0]-y[:,:,1],units


def diff(x):
    # Mirror contrasts span six coordinates. Doubling them in the original
    # ridge doubles both the data Gram and its trace, leaving predictions fixed.
    return x[:,:3]-x[:,6:3:-1]


def ridge(x,y):
    g=x.swapaxes(-1,-2)@x
    reg=np.eye(x.shape[-1])*.05*np.trace(g,axis1=-1,axis2=-2)[...,None,None]
    return np.linalg.solve(g+reg,x.swapaxes(-1,-2)@y)


def scores(block,width):
    x=boards(block,width,82,10240)[2048:]
    delta,unit=openings(x)
    test=diff(x)
    scaled=np.einsum("bid,jd->jbi",test,unit)
    def utility(y):
        return (((y>0)*2-1)*delta).sum(0)/np.abs(delta).sum(0)
    report=[]
    for role in (80,81):
        z=boards(block,width,role,512)
        target,_=openings(z)
        rows=[]
        for n in (32,512):
            d=diff(z[:n])
            r=ridge(d.reshape(n,-1),target[:n]).T.reshape(-1,3,2)
            raw=utility(test.reshape(len(test),-1)@r.reshape(-1,6).T)
            # Stronger baseline 1. Keep only the first singular component
            # of the unconstrained 3x2 position-by-commodity matrix.
            U,S,V=np.linalg.svd(r,full_matrices=False)
            factor=(U[:,:,:1]*S[:,:1,None])@V[:,:1,:]
            rankone=utility(test.reshape(len(test),-1)@factor.reshape(-1,6).T)
            # Stronger baseline 2. Assume the exchange direction known
            # in advance and reduce every lot to its signed point value.
            a=np.einsum("bid,jd->jbi",d,unit)
            beta=ridge(a,target[:n].T[:,:,None])
            projection=utility((scaled@beta).squeeze(-1).T)
            rows.append(np.mean([raw,rankone,projection],axis=1))
        report.append(rows)
    return np.mean(report,axis=0)


def schools():
    """Exploratory stress test on the exact same openings."""
    values=np.array([[scores(i,w) for w in WIDTHS] for i in range(7100,7164)])
    # Rows are block,width,examples,method. Match the supplied raw comparator.
    table=read(LESSON,"school")
    for j,w in enumerate(WIDTHS):
        for k,n in enumerate((32,512)):
            row,=[r for r in table if int(r["w"])==w and int(r["n"])==n
                  and r["school"]=="four" and int(r["layer"])==2]
            same(float(row["raw_gain"]),values[:,j,k,0].mean())
    pooled=values.mean(axis=1)
    blocks=read(LESSON,"blocks")
    early=np.array([float(x["early four minus raw"]) for x in blocks])
    later=early-np.array([float(x["advantage over raw shrinks"]) for x in blocks])
    broad=pooled[:,:,0]+np.stack([early,later],axis=1)
    print("For 32 and 512 examples. Means, then blocks won by broad (of 64).")
    print("broad",broad.mean(axis=0))
    for r,name in enumerate(("raw","rank-one","known exchange")):
        print(name,pooled[:,:,r].mean(axis=0),(broad>pooled[:,:,r]).sum(axis=0))


def exact_range(k,n,family):
    interval=binomtest(k,n).proportion_ci(confidence_level=1-.05/family)
    return np.array([interval.low,interval.high])


def intervals():
    """Reconstruct every prospective interval from the published paired units."""
    specifications=[
        (LESSON,"blocks","tests",64,18),
        (LESSON,"notice_blocks","notice_tests",64,10),
        (LESSON,"overlap_blocks","overlap_tests",64,10),
        (LINE/"tables","units","contrasts",768,16),
        (LINE/"survey","units","contrasts",128,16),
        (LINE/"sale","classes","predictions",1024,18)]
    for folder,raw,claims,n,m in specifications:
        source=read(folder,raw)
        rows=read(folder,claims)
        assert len(rows)==m
        passed=0
        for row in rows:
            label=row.get("forecast") or row.get("check") or row["test"]
            x=np.array([float(s[label]) for s in source if s.get("uses")==row.get("uses")])
            if folder==LINE/"tables":
                x/=36864
            assert len(x)==n
            if label.startswith(("choose ","find ")):
                edge=exact_range(np.count_nonzero(x>0),n,m)
                if label.startswith("find "):
                    assert np.all((x>=0)&(x<=1))
                    edge[0]=0
            else:
                edge=t.interval(1-.05/m,n-1,loc=x.mean(),scale=x.std(ddof=1)/np.sqrt(n))
            want=[row.get("lower"),row.get("upper")] if "forecast" in row else [row["lo"],row["hi"]]
            same([x.mean(),*edge],np.float64([row["mean"],*want]))
            if "forecast" in row:
                ok=edge[0]>float(row["minimum"])
                assert ok==(row["pass_lower"]=="True")
            else:
                ok=edge[0]>float(row.get("above",row.get("lower")) or "-inf")
                ok=ok and edge[1]<float(row.get("below",row.get("upper")) or "inf")
                assert int(ok)==int(row["pass_all"])
            passed+=int(ok)
        print(folder.parent.name,claims,passed,"of",m)
    for row in read(LESSON,"reliability"):
        for f in ("joint","paid"):
            ci=exact_range(int(row[f]),64,96)
            same(ci,np.float64([row[f+"_low"],row[f+"_high"]]))
            assert (ci[0]>.80)==(row[f+"_pass"]=="True")
    print("96 binomial intervals checked")


def overlap():
    for n in (32,512):
        rows=[x for x in read(LESSON,"overlap") if x["lag"]=="0" and x["school"]=="win"
              and int(x["n"])==n]
        def avg(col):
            return np.mean([float(x[col]) for x in rows])
        start,end=avg("fresh"),avg("match")
        print("n",n,"Fitted lower bounds at quarter, half, three quarters, 13/16",
              [round(float(end-start-(avg(k)-start)/q),7) for k,q in
               (("q1",.25),("q2",.5),("q3",.75),("q13",13/16))])
        print("practice gap",round(end-start,7),"pure initialization, data, interaction",
              *(round(avg(k),7) for k in ("pure_init","pure_data","mix")))


def optional_rows():
    """Local intermediates (untracked, regenerable) for redundancy checks."""
    base=LESSON.parent/"local"
    def pref(arr):
        return [q for q in arr if int(q["layer"])==2 and int(q["n"])==512
                and q["school"]=="win" and int(q["lag"]) in (1,8)]
    def sample(arr,field):
        return np.array([float(q[field]) for q in arr])
    def loss(x,y):
        # Integrate the regret from the interval on which predictions disagree.
        high=np.clip(np.maximum(x,y),-.04,.04)
        low=np.clip(np.minimum(x,y),-.04,.04)
        return np.mean((high-low)*np.abs(y-(high+low)/2)/.08)
    reliable=read(LESSON,"reliability")
    costs=[]
    for w in WIDTHS:
        refs=[pref(read(base/"pilot",f"prices_{w}_{j}")) for j in range(4,16)]
        prior,freq=[np.mean([sample(a,k) for a in refs],axis=0) for k in ("truth","freq")]
        counts={}
        for block in range(7100,7164):
            prices=pref(read(base/"fresh",f"prices_{w}_{block}"))
            assert [(x["lag"],x["job"]) for x in prices]==[(x["lag"],x["job"]) for x in refs[0]]
            truth=sample(prices,"truth")
            strategies=[sample(prices,k) for k in ("random","focus","full")]
            strategies.extend([prior,prior*sample(prices,"freq")/freq])
            costs.append([loss(x,truth) for x in strategies])
            raw=read(base/"fresh",f"checks_{w}_{block}")
            for row in reliable:
                if int(row["w"])!=w:
                    continue
                key=row["school"],row["varied"]
                group=[a for a in raw if (a["school"],a["varied"])==key]
                assert len(group)==2
                joint=all(min(float(q["board"]),float(q["moves"]))>=.75 and float(q["agree"])>=.80
                          for q in group)
                paid=all(float(q["risk"])<=.10 and float(q["gain_shift"])<=.05 for q in group)
                counts[key]=counts.get(key,np.zeros(2))+[joint,paid]
        for row in reliable:
            if int(row["w"])==w:
                same(counts[row["school"],row["varied"]],[int(row["joint"]),int(row["paid"])])
    market=[r for r in read(LESSON,"market") if r["school"]=="win" and int(r["lag"]) in (1,8)]
    same(np.mean(costs,axis=0),[sample(market,j+"_cost").mean() for j in
                                ("random","focus","full","prior","scaled")])
    for block in range(8100,8164):
        for a in read(base,f"early_{block}"):
            e={k:float(v) for k,v in a.items() if k!="test"}
            same(e["public"],(e["both"]+e["backup"])/2)
            same(e["corrected"],e["public"]+e["early_split"]-e["early_shared"])
            same(e["realized"],e["early_gain_shared"]-e["early_gain_split"])
    print("Local school pass counts, fee losses and disclosure arithmetic checked")


def refit():
    """Selected replay. One net at a time, sequential dense modules."""
    import torch
    from torch import nn
    torch.set_num_threads(1)
    def inputs(x):
        return torch.tensor(np.stack([x,x[:,::-1]],axis=1).reshape(-1,14),dtype=torch.float32)
    def fit(x,rng,width,broad):
        layers=[]
        for a,b in ((14,width),(width,width),(width,4)):
            w=nn.Linear(a,b)
            w.weight.data.copy_(torch.tensor(rng.normal(0,np.sqrt(2/a),(a,b)).T))
            w.bias.data.zero_()
            layers.extend([w,nn.ReLU()])
        net=nn.Sequential(*layers[:-1])
        optim=torch.optim.Adam(net.parameters(),lr=.004)
        y=play(x,np.array([[1.,0.],[0.,1.],[-1.,0.],[0.,-1.]]))
        j=np.arange(len(x))%4 if broad else np.zeros(len(x),int)
        y=y[np.arange(len(x)),j]
        if not broad:
            y=np.sign(y)
        y=torch.tensor((y/y.std()).ravel(),dtype=torch.float32)
        arr=inputs(x)
        choice=torch.tensor(j[:128].repeat(2),dtype=torch.long)
        for k in range(0,len(arr),256):
            pred=net(arr[k:k+256])[torch.arange(256),choice]
            loss=(pred-y[k:k+256]).square().sum()/(256*7)
            optim.zero_grad()
            loss.backward()
            optim.step()
        def features(x):
            with torch.no_grad():
                z=net[:-1](inputs(x)).numpy().astype(float)
                return z[::2]-z[1::2]
        return features
    block=7100
    scores=[]
    for width in WIDTHS:
        x=boards(block,width,82,10240)[2048:]
        truth,_=openings(x)
        delta=[]
        for broad in (False,True):
            estimated=[]
            for school in (0,1):
                seed=np.random.default_rng([32170,width,block,4+school])
                h=fit(boards(block,width,school,65536),seed,width,broad)
                heval=h(x)
                for role in (80,81):
                    z=boards(block,width,role,512)
                    pred=heval@ridge(h(z),openings(z)[0])
                    estimated.append((((pred>0)*2-1)*truth).sum(0)/abs(truth).sum(0))
            delta.append(np.mean(estimated))
        scores.append(delta[1]-delta[0])
    target=float(read(LESSON,"blocks")[0]["four minus win"])
    print("Separate training run, block 7100. Broad minus victory",np.mean(scores),"recorded",target)


if __name__=="__main__":
    import sys
    intervals()
    overlap()
    schools()
    if "--local" in sys.argv:
        optional_rows()
    if "--neural" in sys.argv:
        refit()
