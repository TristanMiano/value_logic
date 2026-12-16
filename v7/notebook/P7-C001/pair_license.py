"""Buy an advance license with opposite priors. Distinguish prevalence, use, and transfer."""
import numpy as np
from pathlib import Path
import sys
from license7 import (license_plan,pair_runs,bid,profile,load,NAMES,C,T,WORLD,save,reward,se)


def measure(work,name,first,n):
    v,_,sizes=load(work,name,first,n)
    summary=[]
    for j,num in enumerate(sizes):
        for k,law in enumerate(WORLD):
            G=v[:,j,:,0,:,k]
            allchoices={}
            for item in ("positive","negative"):
                z,q=pair_runs(G,item)
                teacher,yes,c,u,_,public=license_plan(z,"market",.005)
                allchoices[item]=teacher,yes,c,u,public,q
            a,b=allchoices.values()
            any_both=a[1]&b[1]
            same=a[0]==b[0]
            same_cat=a[0]//2==b[0]//2
            for reason,sel in (("any",any_both),("one",any_both&same),("kind",any_both&same_cat)):
                sa=a[3][:,:,0]
                sb=b[3][:,:,0]
                ga=reward(a[5],a[2],0)-reward(a[5],a[4],0)
                gb=reward(b[5],b[2],0)-reward(b[5],b[4],0)
                ok=(ga.mean((1,2))>.005)&(gb.mean((1,2))>.005)
                summary.append(dict(game=name,n=num,world=law,match=reason,
                     buy=sel.mean(),both_gain=(sel&ok).mean(),
                     both_win=(sel&(a[0]<2)&(b[0]<2)).mean(),
                     both_fourth=(sel&(a[0]//2==3)&(b[0]//2==3)).mean(),
                     use=(sa&sb&sel[:,None]).mean()))
    return summary


def report(work,out):
    games=NAMES[:2]+NAMES[4:]
    rows=[r for g in games for r in measure(work,g,*((101,64) if g in NAMES[:2] else (6101,48)))]
    save(out/"paired_license.csv",rows)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
