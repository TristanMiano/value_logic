"""What loss-of-control risks do independently learned endpoints already express?"""
from pathlib import Path
import numpy as np
import sys
from panel import game, TEACH, pairs, split
from trace import path,snapshots,UPDATES,mac,matched,WIDTHS

EPS=1e-11
PAIR=np.arange(len(TEACH))^1


def features(H,h,w):
    # H and h in each teacher's own orientation, one column per teacher
    dot=lambda x,y:np.einsum("ij,ij,i->j",x,y,w)
    S=H+H[:,PAIR]
    C=H-.5*S
    R=h+h[:,PAIR]
    A=h-.5*R
    ss=dot(S,S)
    hh=dot(h,h)
    HH=dot(H,H)
    sH=dot(S,H)
    sh=dot(S,h)
    hH=dot(h,H)
    ss_perp=ss-sh**2/hh
    assert min(ss_perp.min(),hh.min(),HH.min())>EPS
    b=(sH-sh*hH/hh)/ss_perp
    a=(hH-b*sh)/hh
    skill=hH/np.sqrt(hh*HH)
    r=dot(H,S)/np.sqrt(HH*ss)
    null=sH/ss*(1-skill**2)/(1-(skill*r)**2)
    agree=np.sign(h.round(9))*np.sign(h[:,PAIR].round(9))
    strict=H*H[:,PAIR]>1e-10
    denom=w@strict
    conflicts=np.divide(w@(strict*(.5-.5*agree)),denom,
                        out=np.full(len(denom),np.nan),where=denom>1e-9)
    return dict(a=a,b=b,noise=null,excess=b-null,skill=skill,scale=hH/hh,spread=ss_perp,
                null_sep=1-null-null[PAIR],sep=1-b-b[PAIR],strict=denom,
                middle=dot(A,C)/np.sqrt(dot(A,A)*dot(C,C)),
                tilt=dot(R,S)/np.sqrt(dot(R,R)*ss),oppose=w@(.5-.5*agree),
                oppose_crit=conflicts,fortune=dot(h,C)/np.sqrt(hh*dot(C,C)),
                regret=(w@np.abs(H)-dot(np.sign(h.round(9)),H))*.5,
                capture=dot(np.sign(h.round(9)),H)/(w@np.abs(H)))


def follow(H,h,w,fitted):
    # Fit a separate one-score slope for each risk as well as a two-score rule.
    dot=lambda x,y:np.einsum("ij,ij,i->j",x,y,w)
    S=H+H[:,PAIR]
    gh=fitted["a"]
    b=fitted["b"]
    sh=fitted["proj"]
    out={}
    for name,p in [("own",0.),("half",.5),("hostile",1.0),("fitted",b)]:
        y=H-S*p
        mul=gh+(b-p)*sh
        base=h*mul
        aug=h*gh+(b-p)*S
        if name=="fitted":
            np.testing.assert_array_equal(base,aug)
        out[name+"_mse"]=dot(y-base,y-base)-dot(y-aug,y-aug)
        out[name+"_value"]=.5*dot(np.sign(aug.round(9))-np.sign(base.round(9)),y)
        out[name+"_slope"]=mul
    return out


def analyze(g,truth,src,width,seed):
    fit,student,market,test=split(g,seed)
    offers={}
    for key,states in (("train",fit),("cal",student),("market",market),("test",test)):
        i,j,w=pairs(g,states)
        offers[key]=(i,j,w,truth[i]-truth[j])
    res={}
    zlast=None
    for t,q in snapshots(src,g.name,width,"original",seed):
        for key,(i,j,w,H) in offers.items():
            h=q[i]-q[j]
            row=features(H,h,w)
            if key=="cal":
                learn=row.copy()
                S=H+H[:,PAIR]
                learn["proj"]=(w@(h*S))/(w@(h*h))
            if key=="test":
                row.update(follow(H,h,w,learn))
                if t in UPDATES:
                    last=h if zlast is None else zlast
                    row["change"]=w@(.5-.5*np.sign(h.round(9))*np.sign(last.round(9)))
                    zlast=h
            for measure,x in row.items():
                res[f"{key}_{t}_{measure}"]=x
    return res


def store(src,dest,name,width,first,count):
    g,_,_,truth=game(name)
    for seed in range(first,first+count):
        f=path(dest,name,width,"markers",seed)
        if f.exists():
            continue
        r=analyze(g,truth,src,width,seed)
        f.parent.mkdir(parents=True,exist_ok=True)
        tmp=f.with_suffix(".new.npz")
        np.savez(tmp,**r,seed=seed,width=width,name=name)
        tmp.replace(f)
        print(name,width,seed,flush=True)


def read(dest,name,width,first,count):
    buffers=[]
    for seed in range(first,first+count):
        with np.load(path(dest,name,width,"markers",seed)) as z:
            assert z["name"]==name and z["width"]==width and z["seed"]==seed
            buffers.append({k:z[k] for k in z if "_" in k})
    return {k:np.stack([d[k] for d in buffers]) for k in buffers[0]}


if __name__=="__main__":
    store(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],*map(int,sys.argv[4:]))
