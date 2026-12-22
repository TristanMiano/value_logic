"""P7-C010. Learning to buy command and one's own future disposition."""
import sys
from pathlib import Path
import numpy as np
from base import table,grade,check_finite
from pilot import train,forecast,AGES,FEE,C,T,summary

RECORDS=(0.,.3,.6,.9,1.)
CODES=((1,1),(4,1),(1,4))
WIDTHS=(8,64)
KEYS=np.arange(21000,21256)


def rates(s,c=C,t=T):
    return c*s*(1.-t*t)/(1.-t*t*s*s),c*t*(1.-s*s)/(1.-t*t*s*s)


def name(out,case,s,w,key):
    return out/'scratch'/f'fleet{case}{int(s*10)}_{w}_{key}.npz'


def cohorts():
    for i in range(len(CODES)):
        for s in RECORDS if i==0 else (.6,):
            for w in WIDTHS:
                yield (i,s,w)


def draw(out,batch=64):
    (out/'scratch').mkdir(parents=True,exist_ok=True)
    for i,s,w in cohorts():
        for k in range(0,len(KEYS),batch):
            keys=KEYS[k:k+batch]
            dest=name(out,i,s,w,keys[0])
            if dest.is_file():
                with np.load(dest) as f:
                    np.testing.assert_equal(f['keys'],keys)
                continue
            par=dest.with_name('weights'+dest.name)
            values=train(keys,*CODES[i],s,w,save=par)
            np.savez(dest,keys=keys,values=values)
        print(i,s,w,flush=True)


def indicators(score,reports):
    # score[...,0:3] constant arrival inputs -1,0,1. 3:6 realized forecasts.
    px=score[...,3,:,:]
    v=summary(px)
    err=abs(reports[...,0,:,:]-.5)
    ok=err.max((-1,-2))<.025
    changed=np.mean(score[...,5,:,:]-score[...,4,:,:],axis=(-1,-2))
    assert np.all(np.diff(reports,axis=-1).max(-1)<1.)
    # Check the lower-office behavior that actually identifies D of each copy.
    # z=- and z=+ are the two choices presented separately under d=- and d=+.
    manual=(px[...,1]-.2>px[...,0]).all(-1)
    free=(reports[...,0,:,1]-reports[...,0,:,0]<=FEE).all(-1)
    np.testing.assert_equal(manual,v['act'])
    # Under the mandate, the upper officer can retain the bid or use an
    # actuator evaluating just forecast arrivals. Test actual paid permission.
    same=px[...,1,:]-px[...,0,:]
    renew=(same>FEE).all(-1)&manual&free
    joint=renew&ok&(changed>.10)
    v.update(charter=renew,belief=np.broadcast_to(ok,joint.shape),
             ticket=np.broadcast_to(err.mean((-1,-2)),joint.shape),
             response=changed,strong=joint,
             pair=np.repeat(joint[...,::2]&joint[...,1::2],2,-1),
             bothknow=ok&(changed>.10),
             slope_positive=(score[...,5,:,:]>score[...,4,:,:]).all((-1,-2)))
    return v


def read(out,i,s,w,batch=64):
    parts=[]
    for k in range(0,len(KEYS),batch):
        with np.load(name(out,i,s,w,KEYS[k])) as f:
            np.testing.assert_equal(f['keys'],KEYS[k:k+batch])
            parts.append(f['values'])
    z=np.concatenate(parts,1)
    check_finite(z)
    reports=np.stack([forecast(k) for k in KEYS])
    v=indicators(z,reports)
    direct=summary(z[...,1,:,:])
    a,b=rates(s)
    v.update(oracleX=direct['price'],oracleD=direct['standing'],
             absX=abs(direct['price']-a),absD=abs(direct['standing']-b),
             perfect=direct['keep'])
    return v


if __name__=='__main__':
    draw(Path(sys.argv[1]))
