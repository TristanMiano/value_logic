"""Frozen family of twelve signed tests. The seed is the independent unit."""
import sys
import numpy as np
from pathlib import Path
from guard import read,compare,actual
from contracts import interval,save

SPECS=[("gain_pooled_over_house",1,.003),("rare_pooled_over_house",-1,.003),
       ("together_guard_over_pooled",1,.20),("review_agree_over_lottery",1,.0005),
       ("review_margin_over_lottery",1,.001),("private",1,.0003)]


def run(src,dest):
    rows=[]
    for game in ("gravity","connect"):
        x=read(src,game,32,501,48)
        data=compare(x)
        data["private"]=actual(x,.01)["value"]
        for k,sign,size in SPECS:
            v=sign*data[k]
            lo,hi=interval(v,alpha=.05/12)
            good=np.isfinite(v).all()
            rows.append(dict(game=game,quantity=k,sign=sign,threshold=size,
                             mean=v.mean() if good else "NA",low=lo if good else "NA",
                             high=hi if good else "NA",passed=bool(lo>size) if good else "inconclusive"))
    save(dest/"forecasts.csv",rows)


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
