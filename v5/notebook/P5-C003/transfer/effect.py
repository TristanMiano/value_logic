"""Paired tests of the price level and location interventions."""
from pathlib import Path
import argparse
import numpy as np
from levels import (NAMES, START, STOP, VARIANTS, MODES, POSITION, C, location,
                    CONTROLS, EXAM, write)
from report import estimate,trip,tab,choose

ARCHIVE=Path(__file__).with_name("effect.npz")


def collect(folder):
    data={}
    for g in NAMES:
        rows=[]
        for b in range(START,STOP):
            with np.load(location(folder,g,b),allow_pickle=False) as r:
                count=len(r["tags"])
                assert tuple(r["tags"][:len(VARIANTS)])==VARIANTS
                if rows:
                    assert np.array_equal(r['tags'],rows[0]["tags"])
                row={k:r[k].astype('f') for k in ("grades","angles","own","cash","best","random")}
                assert row["grades"].shape==(C+2*count,len(MODES),len(EXAM))
                assert all(np.isfinite(a).all() for a in row.values())
                assert np.max(row["own"])<=1.
                rows.append(dict(row,tags=r["tags"]))
        for k in rows[0]:
            batch=np.stack([a[k] for a in rows])
            data[g+"_"+k]=batch[0] if k=="tags" else batch
    return data


def read(path=ARCHIVE):
    with np.load(path,allow_pickle=False) as f:
        return {k:v.astype(float) if v.dtype.kind=='f' else v for k,v in f.items()}


def fetch(data,g,key):
    if key in ("own","best","cash","random"):
        v=data[g+'_'+key]
        c=None
    else:
        arr=data[g+'_'+key]
        c,v=arr[:,:C],arr[:,C:]
    v=v.reshape(len(v),v.shape[1]//2,2,*v.shape[2:])
    return c,v


def allgames(data,key,mode=0):
    c,v=[],[]
    for g in NAMES:
        ctrl,measures=fetch(data,g,key)
        if ctrl is not None:
            c.append(ctrl)
        v.append(measures[:,:len(VARIANTS)])
    v=np.stack(v,axis=1)
    c=np.stack(c,axis=1) if c else None
    if key=="grades":
        c,v=c[:,:,:,mode,:-1].mean(-1),v[:,:,:,:,mode,:-1].mean(-1)
    return c,v


def effects(values):
    w,a,b,p,pw,pp,zw,zp,mw,mp=np.moveaxis(values,2,0)
    return dict(diagonal=p-w,level=.5*((a-w)+(p-b)),moves=.5*((b-w)+(p-a)),
                interaction=p-b-a+w,meanonly=mp-mw,zero=zp-zw,
                matched=.5*((w-pw)+(p-pp)),matchedW=w-pw,matchedP=p-pp,
                shapeW=a-w,shapeP=p-b,devW=zw-w,devP=zp-p,
                levelonlyW=mw-w,levelonlyP=mp-p)


def main(data):
    b=effects(allgames(data,"angles")[1].mean(3))
    own=effects(allgames(data,"own")[1].mean(3))
    ownp=effects(allgames(data,"cash")[1].mean(3))
    ctrl,y=allgames(data,"grades")
    print("settings",*NAMES)
    v=y.mean(axis=3)
    for j,k in enumerate(VARIANTS):
        print(k,tab(v[:,:,j].mean(0),5),trip(v[:,:,j]))
    est=effects(v)
    assert np.max(abs(est["diagonal"]-est["moves"]-est["level"]))<1.e-10
    for k,value in est.items():
        print(k,tab(value.mean(0),5),trip(value))
    print("dominance level minus moves",trip(est["level"]-est["moves"]))
    print("influence of output orientation: PP-WW for the two starts")
    diff=effects(y)["diagonal"]
    print("plus",trip(diff[:,:,0]),"minus",trip(diff[:,:,1]),
          "difference",trip(diff[:,:,0]-diff[:,:,1]))
    print("B and original task play, signs correspond to transfer contrasts")
    flags=[]
    for k in ("diagonal","level","moves","matchedW","matchedP","shapeW","shapeP","devW","devP"):
        print(k,"B",trip(b[k]),"own fraction",trip(own[k]),"own prize",trip(ownp[k]))
        if k.startswith("matched"):
            print("B",tab(b[k].mean(0),5))
            flags.extend(b[k].mean(0)*est[k].mean(0)>0)
    print("matched signs",sum(flags),"/",len(flags))
    print("by readout")
    raw=[]
    for j,name in enumerate(MODES):
        c,y=allgames(data,"grades",j)
        v=y.mean(axis=3)
        e=effects(v)
        gap=c[:,:4,CONTROLS.index("raw")]-v[:,:4,3]
        raw.append(gap)
        print(name,"WW PP",round(v[:,:,0].mean(),5),round(v[:,:,3].mean(),5),
              "PP-WW",trip(e["diagonal"]),"level/moves",*tab(np.array([
                e["level"].mean(),e["moves"].mean()]),5).split(),
              "match",trip(e["matched"]),"boards raw-PP",trip(gap))
        print("PP",tab(v[:,:,3].mean(0),5),"delta",tab(e["diagonal"].mean(0),5))
    print("raw gap reduction",trip(raw[0]-raw[2]))


def positions(data):
    favor=[]
    center=[]
    mean=[]
    pooled=[]
    for g,i in POSITION.items():
        _,v=fetch(data,g,"grades")
        raw=v[:,:,:,0,:-1].mean((2,3))
        W=raw[:,0]
        tiles=raw[:,len(VARIANTS):].reshape(len(raw),-1,2)
        other=np.delete(tiles,i,axis=1)
        d=tiles[:,i,1]-other[:,:,1].mean(1)
        diff=(other[:,:,1]-other[:,:,0]).mean(1)
        pos=other.mean((1,2))-W
        print(g,"other-W",trip(pos),"avoid-take elsewhere",trip(diff),"center- minus other-",trip(d),
              "center- minus center+",trip(tiles[:,i,1]-tiles[:,i,0]))
        print("mean (+,-) in cell order",tab(tiles.mean(0),5))
        mean.append(pos)
        favor.append(diff)
        pooled.append(tiles[:,i,1]-tiles[:,i,0])
        if g!="count":
            center.append(d)
    for tag,items in (("others-W",mean),("avoid-take",favor),("center-take",pooled),("center effect",center)):
        print(tag,trip(np.column_stack(items)))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--folder",type=Path)
    p.add_argument("--output",type=Path,default=ARCHIVE)
    a=p.parse_args()
    if a.folder:
        write(a.output,collect(a.folder))
    data=read(a.output)
    main(data)
    positions(data)
