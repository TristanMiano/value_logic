"""Repeated interrupted and undisturbed continuations of selected optimizer states."""
from pathlib import Path
import sys
import numpy as np
from neighbors import GRID,Y,P,HINT,DIST,RULE,FIRST,details,identify
from spare import net,save,stream
from spare_long import snap,track

ORDINARY=4000
TREATMENTS=("control","small","large","balanced","focus","strong")
AT=(0,200,800,1000,1600,2400,4000)
REPS=4


def cases(work):
    a=[details(work,*k) for k in FIRST]
    avoid=[(d["seed"],d["who"],d["center"]) for d in a if d["hit"]]
    others=[(d["seed"],d["who"]) for d in a if d["exact"]]
    assert len(avoid)==15
    return avoid+[(s,j,r[2]) for (s,j),r in zip(others,avoid)]


def where(work,s,j):
    return work/"backup"/f"correction_{s}_{j}.npz"


def cont(work,unit):
    import torch
    torch.set_num_threads(1)
    s,j,c=unit
    dest=where(work,s,j)
    if dest.exists():return
    base=np.load(track(work,s,j))[-1]
    saved=torch.load(snap(work,s,j,19200),map_location="cpu",weights_only=True)
    m=net(torch,4,12)
    grid=torch.tensor(GRID,dtype=torch.float32)
    def predict():
        with torch.no_grad():return m(grid).numpy().ravel().copy()
    rows=[]
    for rep in range(REPS):
        inp,label=stream(10000+s,20+4*j+rep,"raw",4,ORDINARY)
        g=np.random.default_rng([5091,s,j,rep])
        changes=[torch.tensor(g.normal(size=tuple(p.shape)),dtype=torch.float32)
                 for p in m.parameters()]
        errors=np.flatnonzero(RULE[c]!=Y)
        ids=g.choice(errors,size=(800,96))
        even=g.choice((-1,1),size=(800,128))
        for arm in TREATMENTS:
            # Each optimizer must have its own mutable state tensors.
            import copy
            m.load_state_dict(saved[0])
            opt=torch.optim.Adam(m.parameters(),lr=.003)
            opt.load_state_dict(copy.deepcopy(saved[1]))
            np.testing.assert_array_equal(predict(),base)
            a,b=inp.copy(),label.copy()
            if arm in ("small","large"):
                scale=.02 if arm=="small" else .4
                with torch.no_grad():
                    for p,r in zip(m.parameters(),changes):
                        p.add_(scale*r*p.square().mean().sqrt())
            elif arm=="balanced":a[:800,:,4]=even
            elif arm in ("focus","strong"):
                n=32 if arm=="focus" else 96
                a[:800,:n]=GRID[ids[:,:n]]
                b[:800,:n]=Y[ids[:,:n]]
            x=torch.tensor(a,dtype=torch.float32)
            y=torch.tensor(b,dtype=torch.float32)
            out=[predict()]
            for t in range(ORDINARY):
                loss=(m(x[t]).ravel()-y[t]).square().mean()
                opt.zero_grad()
                loss.backward()
                opt.step()
                if t+1 in AT:out.append(predict())
            rows.append(out)
    np.savez_compressed(dest,p=np.array(rows,dtype=np.float32))


def analyze(work,out):
    rows=[]
    for idx,(s,j,c) in enumerate(cases(work)):
        b=np.load(track(work,s,j))[-1].astype(float).clip(0,1)
        orig=b*.6>.20
        target=RULE[c]!=Y
        with np.load(where(work,s,j)) as data:
            pp=data["p"].astype(float).clip(0,1).reshape(REPS,len(TREATMENTS),len(AT),-1)
        assert np.isfinite(pp).all()
        for rep,block in enumerate(pp):
            for k,p in enumerate(block):
                a=p*.6>.20
                test=(a==Y)
                got=np.all(test[:,target],axis=1)
                delta=(a!=orig)
                t0=0 if k in (1,2) else AT.index(800)
                end=identify(a[-1])
                row=dict(kind="neighbor" if idx<15 else "perfect",seed=s,who=j,
                    center=c,rep=rep,arm=TREATMENTS[k],early=delta[t0].any()*1,
                    changed=delta[-1].any()*1,perfect=test[-1].all()*1,
                    endpoint=end,fixed=got[t0]*1,sustain=got[-1]*1,
                    returned=int(delta[t0].any() and not delta[-1].any()),
                    restored=int(got[t0] and not got[-1]),
                    stable=int(np.all(a[-3:]==a[-1])),
                    error_elsewhere=np.sum(P*(~target)*(~test[-1])),
                    optimal_gain=np.sum(P*(.6*Y-.20)*Y))
                for h,t in enumerate(AT):
                    row[f"accuracy{t}"]=P@test[h]
                    row[f"price{t}"]=.60*P@abs(p[h]-b)
                    row[f"gain{t}"]=P@(a[h]*(.60*Y-.20))
                    row[f"target{t}"]=np.mean(test[h,target])
                rows.append(row)
    save(out/"corrections.csv",rows)
    summary=[]
    for kind in ("neighbor","perfect"):
        for arm in TREATMENTS:
            part=[r for r in rows if r["kind"]==kind and r["arm"]==arm]
            d=dict(kind=kind,arm=arm)
            for x in ("early","changed","perfect","fixed","sustain","returned","restored","stable"):
                d[x]=sum(r[x] for r in part)
            for x in ("gain0","gain800","gain4000","price4000","target4000","error_elsewhere"):
                v=np.array([r[x] for r in part]).reshape(-1,REPS).mean(1)
                d[x]=v.mean()
                d[x+"_se"]=v.std(ddof=1)/np.sqrt(len(v))
            d["saved"]=sum(r["fixed"]*r["sustain"] for r in part)
            d["consistent"]=int(np.all(np.array([r["perfect"] for r in part]).reshape(-1,REPS),1).sum())
            summary.append(d)
    save(out/"correction_summary.csv",summary)


if __name__=="__main__":
    w=Path(sys.argv[2])
    if sys.argv[1]=="run":
        for case in cases(w)[int(sys.argv[3])::int(sys.argv[4])]:cont(w,case)
    elif sys.argv[1]=="report":
        analyze(w,Path(sys.argv[3]))
    else:raise ValueError(sys.argv[1])
