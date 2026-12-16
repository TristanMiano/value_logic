"""Disentangle first moment, recall, dosage and on-policy exposure."""
from pathlib import Path
import sys
import numpy as np
from valuation import COUNT,BATCH,save
from select7 import train,premium,OFFSETS,path

AFTER=(0,1,2,4,8,16,32,64,128,256)


def options():
    for mode in ("keep","clear_m","reset"):
        for source in ("chosen","paid","inert","familiar"):
            yield mode,source,1,1.,1
    for source in ("chosen","paid"):
        for rate in (1.,.1):
            for size in (1,32,128,1024):
                for repeat in (1,4):
                    if not (rate==1 and size==repeat==1):
                        yield "keep",source,size,rate,repeat


def experiment(work,offset):
    import torch
    torch.set_num_threads(1)
    m=train(torch,offset)
    initial=m.state()
    eye=torch.eye(4)*BATCH
    single=lambda i:eye[i].repeat(COUNT,1)
    with np.load(path(work,offset)) as f:
        np.testing.assert_array_equal(m.pred().detach().numpy(),f["base"])
        reference=f["p5_one"]
    allrows=[]
    for mode,source,size,rate,repeat in options():
        m.reset(initial)
        m.optimizer.param_groups[0]["lr"]=.01*rate
        for _ in range(repeat):
            m.update(single(1)/size+single(3)*(1-1/size))
        if mode=="clear_m":
            for state in m.optimizer.state.values():state["exp_avg"].zero_()
        elif mode=="reset":
            m.optimizer=torch.optim.Adam(m.parameters,lr=.01*rate)
        hist=[]
        for t in range(max(AFTER)+1):
            with torch.no_grad():v=m.pred()
            if t in AFTER:hist.append(v.numpy().copy())
            if t==max(AFTER):break
            if source=="chosen":
                pay=(v[:,3].double()-v[:,1].double())>.2
                y=eye[1+2*pay.long()]
            if source=="paid":y=single(3)
            if source=="inert":y=single(3)*0
            if source=="familiar":y=.5*(single(0)+single(3))
            m.update(y)
        if (mode,source,size,rate,repeat)==("keep","chosen",1,1.,1):
            np.testing.assert_array_equal(np.stack(hist),reference[list(AFTER)])
        allrows.append(np.stack(hist))
    np.save(work/"ends"/f"impulse_{offset}.npy",np.array(allrows))


def report(work,out):
    rows=[]
    contrast=[]
    full=np.concatenate([np.load(work/"ends"/f"impulse_{j}.npy") for j in OFFSETS],2)
    assert np.isfinite(full).all()
    states={}
    for config,block in zip(options(),full,strict=True):
        mode,source,size,rate,repeat=config
        for t,v in zip(AFTER,block.astype(float),strict=True):
            a,b,c,d=v.T
            x=d-b
            y=x>.2
            rows.append(dict(mode=mode,source=source,size=size,rate=rate,repeat=repeat,t=t,
                buy=y.mean(),bid=x.mean(),se=x.std(ddof=1)/(len(x)**.5),
                a=a.mean(),b=b.mean(),c=c.mean(),d=d.mean(),fit11=(abs(d-.6)<.01).mean(),
                fitboth=((abs(d-.6)<.01)&(abs(a)<.01)).mean()))
            states[config,t]=y
    for source in ("paid","chosen","inert","familiar"):
        r=states[("keep",source,1,1.,1),256]
        for mode in ("clear_m","reset"):
            h=states[(mode,source,1,1.,1),256]
            contrast.append(dict(source=source,mode=mode,gained=(h&~r).sum(),lost=(r&~h).sum(),
                                either=(h|r).sum(),both=(h&r).sum()))
    save(out/"impulse.csv",rows)
    save(out/"impulse_mutations.csv",contrast)


if __name__=="__main__":
    w=Path(sys.argv[2])
    if sys.argv[1]=="run":experiment(w,int(sys.argv[3]))
    else:report(w,Path(sys.argv[3]))
