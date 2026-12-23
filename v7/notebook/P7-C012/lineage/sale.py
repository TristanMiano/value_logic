"""Fit one-bit lessons, price them and subject them to a new commission."""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.stats import t, beta
import records as r

KEYS = np.arange(96300,97324)
FIELDS = ["available","earned","fee_error","reversed","audit"]
PLUS = ["correlation","repeat_bid","two_alarms"]


def panel(keys,mix):
    z,stability,events,more=r.sample(keys,mix)
    outcomes={(name,k):z[:,i,j] for j,k in enumerate(FIELDS)
              for i,name in enumerate(r.NAMES)}
    outcomes.update({(name,k):more[:,i,j] for j,k in enumerate(PLUS)
                     for i,name in enumerate(r.TEACH)})
    # Ask which of two teachers to hire. This decision only uses repeat pairs.
    pick=outcomes["five","correlation"]>outcomes["mean","correlation"]
    a,b=outcomes["five","available"],outcomes["mean","available"]
    outcomes["choice","pick_five"]=pick.astype(float)
    outcomes["choice","regret"]=np.maximum(a,b)-np.where(pick,a,b)
    outcomes["choice","no_alarm"]=(events==0).astype(float)
    outcomes["choice","events"]=events
    return outcomes, stability


def margins(p,m):
    return [
        ("five learnable",p["five","available"],.96,None),
        ("six learnable",p["six","available"],.96,None),
        ("six over rare",p["six","earned"]-p["alarm","earned"],.28,None),
        ("six over direct",p["six","earned"]-p["direct","earned"],.18,None),
        ("six vs counts",p["six","earned"]-p["counts","earned"],-.04,.04),
        ("six broken",p["six","reversed"],None,-.55),
        ("one audit",p["six","audit"],.65,None),
        ("another alarm",p["six","two_alarms"]-p["six","repeat_bid"],.04,None),
        ("mixed six over five",m["six","available"]-m["five","available"],.55,None),
        ("mixed mean over five",m["mean","available"]-m["five","available"],.4,None),
        ("mixed dependable bit",m["six","available"],.78,None),
        ("mixed counts",m["counts","available"],.80,None),
        ("mixed repeat bid",m["six","repeat_bid"],.06,None),
        ("mixed repeat repair",m["six","repeat_bid"]-m["six","earned"],.08,None),
        ("choose five",p["choice","pick_five"],.90,None),
        ("choose mean",m["choice","pick_five"],None,.10),
        ("find quality",p["choice","regret"],None,.02),
        ("find mixed quality",m["choice","regret"],None,.02),
    ]


def save(out,name,rows):
    with (out/(name+".csv")).open("w",encoding="utf8",newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:f"{v:.9f}" if isinstance(v,float) else v for k,v in row.items()})


def run(out,keys=KEYS):
    out.mkdir(parents=True,exist_ok=True)
    rows=[]
    panels=[]
    for mix in [0.,.5]:
        outcomes,st=panel(keys,mix)
        panels.append(outcomes)
        for i,name in enumerate(r.NAMES):
            row = {"mix":mix,"teacher":name}
            for f in FIELDS+PLUS:
                row[f]=outcomes[name,f].mean() if (name,f) in outcomes else None
            row["agreement"]=st[:,i].mean() if i<len(r.TEACH) else None
            rows.append(row)
    save(out,"lessons",rows)
    save(out,"decision",[{"mix":i/2,**{k:v.mean() for (name,k),v in panel.items()
                                       if name=="choice"}} for i,panel in enumerate(panels)])
    lt = margins(*panels)
    c = t.ppf(1-.025/len(lt),len(keys)-1)
    assessed=[]
    for name,x,low,high in lt:
        mean=x.mean()
        half=c*x.std(ddof=1)/np.sqrt(len(keys))
        lo,hi=mean-half,mean+half
        if name.startswith(("choose","find")):
            n=len(x)
            k=(x>0).sum()
            tail=.025/len(lt)
            # 0 <= regret <= 1[regret>0], so bound the probability of
            # missing the better teacher, even with zero observed misses.
            lo=0 if not k or name.startswith("find") else beta.ppf(tail,k,n+1-k)
            hi=1 if n==k else beta.ppf(1-tail,k+1,n-k)
        ok = (low is None or lo>low) and (high is None or hi<high)
        assessed.append(dict(test=name,lower=low,upper=high,mean=mean,
                             lo=lo,hi=hi,pass_all=int(ok)))
    save(out,"predictions",assessed)
    save(out,"classes",[{"key":key,**{name:x[i] for name,x,_,_ in lt}}
                        for i,key in enumerate(keys)])


if __name__=="__main__":
    if len(sys.argv)!=2:
        raise SystemExit("Use python -B sale.py NEW_OUTPUT_FOLDER")
    run(Path(sys.argv[1]))
