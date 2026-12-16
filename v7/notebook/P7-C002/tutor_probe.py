"""Development probes of response drift in fitted learners."""
from pathlib import Path
import sys
import numpy as np
from tutors import room, train, TASK, benefits, shift_reader, moving
from sectors import data


def evaluate(c,z):
    fit=np.arange(c.a,c.b)
    test=np.arange(c.b,len(c.y))
    change=shift_reader(c,z,fit)
    # Recover global mean response with unlabeled future score distribution.
    batch=change-change[...,test,:].mean(-2,keepdims=True)
    income=[]
    for d in (change,moving(change,14),moving(change),moving(change,56),batch):
        v=benefits(c,(d+c.base).clip(0.,1.),test)
        income.append(v.mean(-2))
    return np.stack(income,-1)


def pilot(tmp,name,width,n):
    c=room(data(tmp)[name])
    out=train(c,width,range(1,n+1))
    for kind in out:
        print(kind)
        result=evaluate(c,out[kind])
        print(result.shape)
        for k in ("mid","contrast","average","morning","shuffle"):
            v=result[:,TASK.index(k)]
            print(k,*np.round(v.mean(0).reshape(-1),3))
        extra=result[:,3]-result[:,4]
        print("difference",np.round(extra.mean(0),3),"sd",np.round(extra.std(0),3))


if __name__=="__main__":
    pilot(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
