"""Protect an earlier scalar only at the decision, or rehearse it during learning."""
from pathlib import Path
import sys
import numpy as np
from select7 import train,PROBS,OFFSETS,draw,path,premium,COST
from selective_test import load_all
from valuation import COUNT,BATCH,save

FIX={"none":(), "old11":(3,), "old00":(0,), "known":(0,3),
     "old01":(1,),"audit":(0,3),"practice":(),"recall":()}
MID=(.5,.75,.9)


def run(work,offset):
    import torch
    torch.set_num_threads(1)
    z,_=draw(offset)
    m=train(torch,offset)
    u=m.pred().detach().numpy().copy()
    start=m.state()
    eye=BATCH*torch.eye(4)
    results=[]
    with np.load(path(work,offset)) as a:
        for p in MID:
            y=torch.tensor(z<p,dtype=torch.long)
            for k,ix in FIX.items():
                m.reset(start)
                if k=="audit":
                    for _ in range(3):m.update(eye[1].repeat(COUNT,1))
                v=[]
                for t in range(513):
                    current=m.pred().detach().numpy().copy()
                    v.append(current)
                    if t==512:break
                    s=current.copy()
                    s[:,ix]=u[:,ix]
                    decision=(premium(s.astype(float),p)>COST)
                    obs=eye[2*torch.tensor(decision,dtype=torch.long)+y[t]]
                    if k=="practice":obs=obs/2+eye[0]/4+eye[3]/4
                    if k=="recall":obs=obs/2+eye[3]/2
                    m.update(obs)
                block=np.stack(v)
                if k=="none":
                    np.testing.assert_array_equal(block,a[f"p{PROBS.index(p)}_chosen"])
                results.append(block)
    np.savez_compressed(work/"ends"/f"protected_{offset}.npz",u=u,y=np.stack(results))


def report(work,out):
    x,orig=load_all(work)
    data=[]
    for s in OFFSETS:
        with np.load(work/"ends"/f"protected_{s}.npz") as f:data.append(f["y"])
    states=np.concatenate(data,axis=2).astype(float)
    results=[]
    events=[]
    for pi,p in enumerate(MID):
        base=orig[p,"chosen"]
        old=premium(base,p)>COST
        t=(~old).argmax(axis=0)
        mask=old[0] & (~old).any(axis=0) & (p*(x[:,3]-x[:,1])>COST)
        first=base[t,np.arange(len(t))][mask]
        change=first-x[mask]
        flip=[]
        for j in range(4):
            u=first.copy()
            u[:,j]=x[mask,j]
            flip.append(int((premium(u,p)>COST).sum()))
        events.append(dict(p=p,events=mask.sum(),median=np.median(t[mask]),
            d00=change[:,0].mean(),d01=change[:,1].mean(),d10=change[:,2].mean(),
            d11=change[:,3].mean(),fix00=flip[0],fix01=flip[1],fix10=flip[2],fix11=flip[3]))
        for j,(k,ix) in enumerate(FIX.items()):
            z=states[pi*len(FIX)+j]
            s=z.copy()
            s[:,:,ix]=x[:,ix]
            d=premium(s,p)
            act=d>COST
            # At t, only preceding observations are available.
            err=abs(z[:,:,(0,3)]-np.array([0.,.60]))
            loss=(act[:-1]*1.-old[:-1]).sum(0)*COST
            results.append(dict(p=p,mode=k,initial=act[0].sum(),buy=act[-1].sum(),
                late=act[-32:].mean(),always=act.all(0).sum(),bid=d[-1].mean(),
                cost=act[:-1].sum(0).mean()*COST,extra=loss.mean(),
                se=loss.std(ddof=1)/np.sqrt(len(x)),affected=(act!=old).any(0).sum(),
                end_more=(act[-1]&~old[-1]).sum(),end_less=(~act[-1]&old[-1]).sum(),
                old_mae=err.mean(),end_mae=err[-1].mean(),
                used_mae=abs(s[:,:,(0,3)]-np.array([0.,.60])).mean(),
                seen01=(~act[:-1] & (np.concatenate([draw(o)[0] for o in OFFSETS],1)<p)).any(0).sum()))
    save(out/"protect.csv",results)
    save(out/"crossings.csv",events)


if __name__=="__main__":
    if sys.argv[1]=="run":run(Path(sys.argv[2]),int(sys.argv[3]))
    else:report(Path(sys.argv[2]),Path(sys.argv[3]))
