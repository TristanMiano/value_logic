"""P7-C010. Prespecified statistics for the port comparisons."""
import sys
from pathlib import Path
import numpy as np
from base import table,grade,check_finite
from fleet import cohorts,AGES,RECORDS,CODES,KEYS,read,rates


def score(out):
    bank={}
    rows=[]
    for i,s,w in cohorts():
        z=read(out,i,s,w)
        bank[i,s,w]=z
        pd,pz=CODES[i]
        px,pr=rates(s)
        for j,age in enumerate(AGES):
            row=dict(d=pd,z=pz,s=s,width=w,age=age,target_x=px,target_d=pr)
            row.update({k:x[j].mean() for k,x in z.items()})
            for k in ('power','copy','joint','response'):
                for q in (10,50,90):
                    row[k+str(q)]=np.percentile(z[k][j],q)
            rows.append(row)
    table(out,'fleet',rows)
    tests=[]
    def v(k='strong',i=0,s=.6,w=64,j=-1):
        return bank[i,s,w][k][j].astype(float).reshape(-1,2).mean(-1)
    def ask(label,x,t,sign='>'):
        tests.append((label,x,sign,t))
    for k in ('absX','absD'):
        ask(k,np.mean([v(k,s=s) for s in RECORDS],0),.060,'<')
    ask('after',v(),.80)
    ask('change',v()-v(j=0),.75)
    for j,s in enumerate((0.,1.)):
        ask('extreme'+str(j),v()-v(s=s),.75)
    for i in (1,2):
        ask('widen'+str(i),v(i=i)-v(i=i,w=8),.40)
    for i,sign in ((1,1),(2,-1)):
        ask('role'+str(i),sign*(v('price',i,w=8)-v('standing',i,w=8)),.23)
    ask('pair',v('pair'),.65)
    ask('slope',v('response'),.14)
    grade(out,'fleet_tests',tests,KEYS[::2])


if __name__=='__main__':
    score(Path(sys.argv[1]))
