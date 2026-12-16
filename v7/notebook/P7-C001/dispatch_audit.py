"""Independent schedule and purchase reconstruction plus alternative threshold tests."""
import csv
import sys
from pathlib import Path
from scipy.stats import beta
import numpy as np
from dispatcher import Pairs,SEEDS,ROLES,WIDTHS,Q,FEE,file,save,ALL,U,Z


def table():
    # Each two bit block marks zero, one or two A requests on a single machine.
    station=(ALL[:,None]//4**np.arange(8))%4
    a=(station!=0)*2-1
    b=(station!=3)*2-1
    val=np.stack([a,b,-a],axis=2)
    assert (U==val.sum(1)).all()
    assert (Z==val[:,:2].sum(1)).all()
    return val


def direct(work,seed,w,iq,val):
    score=np.load(file(work,seed,w))[-1]
    cal=Pairs(seed,2,4096)
    out=[]
    for stage,n in ((1000+iq,8192),(2000+iq,16384)):
        test=Pairs(seed,stage,n)
        per=[]
        for j in range(3):
            def inputs(p,j):
                d=val[p.l,:,j]-val[p.r,:,j]
                vote=np.where(score[p.l]==score[p.r],p.tie,
                                np.where(score[p.l]>score[p.r],1,-1))
                return d[:,:2].sum(1),d.sum(1),vote
            c,y,v=inputs(cal,j)
            z,d,s=inputs(test,j)
            ref=np.where(z==0,test.coin[:,j],np.sign(z))
            act=ref.copy()
            for value in range(-4,5,2):
                for sign in (-1,1):
                    r=y[(c==value)&(v==sign)].sum()
                    if r:act[(z==value)&(s==sign)]=np.sign(r)
            a=np.where(test.lock[:,j]<Q[iq],s,act)
            result=[]
            for m in (a,act,s,-s):
                diff=(m==1).astype(int)-(ref==1)
                result.append((diff*d/8).mean())
            per.append(result)
        out.append(np.array(per).T)
    target=np.load(work/"dispatch"/f"outcome_{seed}.npy")[iq,WIDTHS.index(w)]
    np.testing.assert_array_equal(target,np.vstack((out[0][0],out[1])))
    return True


def alternatives(work,dest):
    raw=np.array([np.load(work/"dispatch"/f"outcome_{s}.npy") for s in SEEDS])
    r,x=raw.transpose(3,0,1,2,4)[:2,...,1:]
    a=r>FEE
    with (dest/"predicted.csv").open() as f:
        b=np.array([[float(p["free"]),float(p["bound"])] for p in csv.DictReader(f)])
    z=b.reshape(len(SEEDS),1,len(WIDTHS),3,2)[:,:,:,1:]
    q=np.array(Q)[None,:,None,None]
    others=(z.sum(0)-z)/(len(SEEDS)-1)
    def decide(z):
        f,b=z.transpose(4,0,1,2,3)
        return (1-q)*f+q*b>FEE
    rows=[]
    for name,pred in (
            ("coin",q<.5),("midpoint",q<.19356),
            ("endpoints",decide(z)),("other_pop",decide(others)),
            ("other_width",decide(others.mean(axis=2,keepdims=True))),
            ("other_institution",decide(others.mean(axis=3,keepdims=True))),
            ("no_public",(1-2*q)*z[...,0]>FEE)):
        for label,index in (("all",slice(None)),("intermediate",slice(1,-1))):
            err=(pred!=a)[:,index]
            bad=((pred!=(x>FEE))*np.abs(x-FEE))[:,index]
            rows.append(dict(predictor=name,levels=label,error=err.mean(),
                      naive_cost=bad.mean(),p90=np.quantile(err.mean(axis=(1,2,3)),.9)))
    save(dest/"dispatch_rivals.csv",rows)
    for first,second in ((a[:,Q.index(.1),0,0],a[:,Q.index(.1),2,0]),
                         (a[:,Q.index(.225),2,1],a[:,Q.index(.225),0,1])):
        yes=(first&~second).sum()
        no=(~first&second).sum()
        lb=beta.ppf(.025/16,yes,65-yes)-beta.ppf(1-.025/16,no+1,64-no)
        print("simultaneous lower check",yes,no,lb)


if __name__=="__main__":
    work=Path(sys.argv[1])
    val=table()
    for row in ((701,0,0),(719,64,9),(761,4,4),(740,64,15)):
        assert direct(work,*row,val)
    print("tables and four complete markets verified")
    alternatives(work,Path(sys.argv[2]))
