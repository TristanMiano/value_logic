"""Can a balanced or locally indifferent user obtain a different answer?"""
from pathlib import Path
import sys
import numpy as np
from audience import (branch, unit, common_scores, square, curve,
                      integrate, at)
from bulletin import LEVEL
from sectors import data
from school import save


def candidates(s):
    """Nine thresholds per score, with the same reader as the transfer test."""
    names=[]
    streams=[]
    for name in s.names:
        for i,u in enumerate(LEVEL):
            m=branch(s,name,idx=i)
            names.append((name,u))
            streams.append(curve(m["y"],m["ref"],m["act"])/unit(m))
    return names,np.stack(streams)


def analysis(tag,s):
    m=branch(s,"am")
    n=m["split"]
    gap=-m["jump"][1]/(m["jump"][0]-m["jump"][1])
    fees=.5*square(m["y"]-m["ref"])/unit(m)
    names,paths=candidates(s)
    pub=[i for i,(q,v) in enumerate(names) if q=="public_joint"]
    own=[i for i,(q,v) in enumerate(names) if q=="am"]
    all_bits=[i for i in range(len(names)) if i not in pub]
    bespoke=[i for i,(q,v) in enumerate(names) if q=="average"]
    g=paths[:,n:].mean(1)
    for goal,t in (("midday",1.),("quiet",0.),("balanced",.5),("cancel",gap)):
        cost=.04*at(fees[:n].mean(0),t)
        calibrated=at(paths[:,:n].mean(1),t)
        realized=at(g,t)
        for kind,cands in (("old",[1]),("morning",own),("average",bespoke),
                           ("private",all_bits),("public",pub)):
            j=cands[np.argmax(calibrated[cands].round(11))]
            star=cands[np.argmax(realized[cands].round(11))]
            chosen=[]
            paid=[]
            gross=[]
            z=at(paths,t)
            for i in range(n,z.shape[1],14):
                recent=z[:,i-56:i].mean(1)
                k=cands[np.argmax(recent[cands].round(11))]
                realised=z[k,i:i+14]
                take=recent[k]>cost
                chosen.extend([k]*len(realised))
                paid.extend([take]*len(realised))
                gross.extend((realised-cost)*take)
            yield dict(site=tag,objective=goal,mix=t,menu=kind,fee=cost,
                       selected=names[j][0],quantile=names[j][1],
                       estimate=calibrated[j],gain=realized[j],
                       best=names[star][0],best_q=names[star][1],
                       upper=realized[star],renewals=np.mean(paid),
                       net=np.mean(gross),distinct=len(set(chosen)))


def main(tmp,out):
    save(out/"other_questions.csv",(row for tag,df in data(tmp).items()
         for row in analysis(tag,common_scores(df))))


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
