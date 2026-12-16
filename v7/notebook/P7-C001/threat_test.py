"""Compare whether the positive or negative teacher gives more usable evidence."""
from pathlib import Path
import sys
import numpy as np
from threat7 import (WORLDS,COURSE,METHODS,TARGETS,file,save)

REGIONS=("all","early","late")


def load(work,name,w,first=101,count=24,steps=400):
    parts={k:[] for k in ("direct","scores","opt")}
    for i in range(first,first+count):
        with np.load(file(work,name,w,i,steps)) as z:
            for k in parts:parts[k].append(z[k])
    return [np.stack(x) for x in parts.values()]


def compare(work,name,w,first=101,count=24,steps=400):
    d,s,b=load(work,name,w,first,count,steps)
    for k,style in enumerate(COURSE):
        for j,region in enumerate(REGIONS):
            def gap(a,channel,target,base):
                plus,minus=a.T
                diff=plus-minus
                return dict(game=name,width=w,steps=steps,form=style,scope=region,
                      channel=channel,target=target,ideal=base.mean(),
                      pos=plus.mean(),neg=minus.mean(),diff=diff.mean(),
                      se=diff.std(ddof=1)/np.sqrt(len(diff)),
                      favor_pos=(diff>1.e-9).sum(),favor_neg=(diff<-1.e-9).sum())
            for o,t in enumerate(("direct_opt","direct_fit")):
                yield gap(d[:,o,j,0,2*k:2*k+2]*[1,-1],t,"chance",b[:,j,0])
            for o,t in enumerate(METHODS):
                for r,y in enumerate(TARGETS):
                    yield gap(s[:,o,j,2*k:2*k+2,r],t,y,b[:,j,r])


def report(work,out):
    rows=[r for name in WORLDS for r in compare(work,name,32)]
    save(out/"threats.csv",rows)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
