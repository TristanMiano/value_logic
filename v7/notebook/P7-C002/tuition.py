"""Development diagnostics for selecting learned sources."""
from pathlib import Path
import sys
import numpy as np
from tutors import room, train, TASK, benefits, readout
from sectors import data
from tutor_market import (S,H,C,PLUS,RIVAL,MORN,private_days,private_read,
                          panel,tape,summaries)


def paired(c,z,seeds):
    idx,_=private_days(c,seeds)
    for kind in ("score","hidden","untrained"):
        x=private_read(c,z[kind],idx)
        for n in range(len(seeds)):
            for j in range(2):
                b=readout(c,z[kind][n],idx[n,j])
                np.testing.assert_allclose(np.clip(x[n,j].T+c.base[None,:,j],0.,1.),
                                           b[:,:,j],atol=1.e-9,rtol=1.e-9)


def main(tmp,key,width,count):
    c=room(data(tmp)[key])
    seeds=range(1,count+1)
    z=train(c,width,seeds)
    paired(c,z,seeds)
    frozen,adaptive,b=panel(c,z,seeds)
    print(key,width,"start",b)
    for tag,g in (("fixed",frozen),("update",adaptive)):
        print(tag,"per role")
        v=g[:,:,b:,:].mean(2)
        print("C,A,H-C,H-A,M, raw",np.round(v[:,:,[S+PLUS,S+RIVAL,H+PLUS,H+RIVAL,S+MORN,C+1]].mean(0),3))
        print("C-A",np.round((v[:,:,S+PLUS]-v[:,:,S+RIVAL]).std(0),3))
        fields="paid joint net both_net regret tutor hidden rand raw same_task same_paid morning agree_plus agree_minus distance"
        print(fields)
        for company,archive in (("pair","own"),("special","own"),("both","own"),
                                 ("both","common"),("both","selected"),
                                 ("trained","own"),("raw","own"),("all","own")):
            hist=tape(g,b,seeds,company,archive)
            out=summaries(hist)
            print(company,archive," ".join("%.3f"%out[1][1][j].mean() for j in fields.split()))
        print("first and last",[(r,round(v['same_task'].mean(),3),
              round(v['distance'].mean(),3)) for r,v in summaries(tape(g,b,seeds))])


if __name__=="__main__":
    main(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
