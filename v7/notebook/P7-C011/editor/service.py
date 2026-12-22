"""Counterfactual choices on already scored careers. No new evolution."""
from ancestry import trial
from island import bank, STARTS, M, WINDOW
from permit import streams
from court import *
import sys


from fees import OFF, T, DEN, days
from functools import lru_cache
from verify import row


# All amounts below use a common integer scale.
K=T*DEN
UNIT=24*K*25


def decomposition(g,e):
    a,d,p,q=row(g)
    u=days(p,q,e)
    fee=0
    for j,weight in enumerate((u,K-u)):
        for i in range(4):
            m=(g>>(10*j+2+2*i))&3
            fee+=weight*(0,3,3,2)[m]
    return 25*fee,25*(u*a+(K-u)*d-fee)


@lru_cache(None)
def cases(g):
    results=[]
    for e in range(2):
        fee1,err1=decomposition(g,e)
        fee0,err0=decomposition(g&~OFF,e)
        rows=[]
        for reliability in (0,3,5):
            paid=fee1+(5-reliability)*err1//5
            closed=fee0+(5-reliability)*err0//5
            idle=(5-reliability)*UNIT//10
            delta=closed-paid
            flexible=min(idle,closed)-min(idle,paid)
            rows.append([delta/UNIT,50*delta>3*UNIT,10*delta>UNIT,
                         flexible/UNIT,50*flexible>3*UNIT,10*flexible>UNIT,
                         50*flexible>-UNIT,50*flexible>UNIT,
                         (err0-err1)/UNIT])
        results.append(rows)
    return np.mean(results,axis=0)


def probe(gen):
    total=np.zeros((3,9))
    values,counts=np.unique(gen,return_counts=True)
    for g,multiplicity in zip(values,counts):
        total+=cases(int(g))*multiplicity
    return total/gen.size


LABELS='premium small large flexible f_small f_large control_small control_large error_change'.split()


def study(src,out):
    names=['worker','suspend','first']
    observed={}
    for filename in ['worlds','buyers']:
        with (src/(filename+'.csv')).open(encoding='utf8') as f:
            for row in csv.DictReader(f):
                if row['arm'] in names:
                    observed[row['arm'],int(row['key'])]=row
    rows=[]
    means=[]
    for arm,name in enumerate(names):
        keys=np.arange(128)+(312000 if arm==2 else 311000)
        _,mut,cut=(streams(keys) if arm==2 else bank(keys))
        group=[]
        for j,key in enumerate(keys):
            gen,parent,score,counts=trial(mut[j],cut[j],STARTS[1 if arm==0 else 2],arm)
            frac=counts[-WINDOW:].mean()/M
            r=observed[name,key]
            if (abs(score.mean()-float(r['cost' if arm==2 else 'life']))>1e-9 or
                abs(frac-float(r['opt' if arm==2 else 'optimal']))>1e-9):
                raise ValueError((key,name))
            diag=probe(gen[-WINDOW:])
            if arm==2:
                for k,item in enumerate(LABELS[:3]):
                    if abs(diag[0,k]-float(r[item]))>1e-9:
                        raise ValueError((key,item))
            for rho,x in zip((0.,.6,1.),diag):
                rows.append(dict(arm=name,key=int(key),rho=rho,**dict(zip(LABELS,x))))
            group.append(diag)
        for rho,x in zip((0.,.6,1.),np.mean(group,axis=0)):
            means.append(dict(arm=name,n=len(group),rho=rho,**dict(zip(LABELS,x))))
    table(out,'service',rows)
    table(out,'service_mean',means)


if __name__=="__main__":
    study(Path(sys.argv[1]),sys.argv[2])
