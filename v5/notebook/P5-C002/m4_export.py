"""Build the integer witness for the M4 post-score check. P5-C002."""
from m4_transfer import np, solve, prep, fit_rates, markets
from m4_radius import guarantee, intervals
from pathlib import Path
import json
import sys


P = 10**12


def build(table):
    d = dict(np.load(table))
    evidence = []
    for h in range(2):
        code,targets,_,_ = prep(d,h)
        def aggregate(ids):
            values = np.column_stack([np.ones(len(ids)),targets[ids,0]*6,targets[ids,1]])
            return np.rint([np.bincount(code[ids],weights=col,minlength=64)
                            for col in values.T]).astype(int).T.tolist()
        line = dict(horizon=1+5*h,calibration=aggregate(d["tr"]),held=aggregate(d["test"]),
                    prices=[])
        n = np.array(line["held"])[:,0]
        Q = n/n.sum()
        for t,key in enumerate(("panel","outcome")):
            q,v = fit_rates(code,targets[:,t],d["tr"])
            V = np.array(line["held"])[:,1+t]/np.maximum(n,1)/(6 if t==0 else 1)
            for name,s,w in markets():
                D = .1*w@((s*s)@q-(s@q)**2)
                y,lam = solve(q,w[:,None]*q,s,v,D,common=True)[-2:]
                lo,hi,r2 = intervals(s,w,v,y,lam,2048)
                multiplier = guarantee(lo,hi,r2,Q,V,D,return_price=True)
                line["prices"].append(dict(market=name,target=key,
                    y=(np.ceil(P*y).astype(int)+100).tolist(),
                    lam=int(np.ceil(P*lam)),audit=int(np.rint(P*multiplier))))
        evidence.append(line)
    return dict(version=1,scale=P,panels=evidence)


if __name__=="__main__":
    obj = build(sys.argv[1])
    if len(sys.argv)>2:
        with Path(sys.argv[2]).open("x",encoding="ascii") as f:
            json.dump(obj,f,sort_keys=True,indent=1)
            f.write("\n")
    else:
        with Path(__file__).with_name("m4_witness.json").open(encoding="ascii") as f:
            existing=json.load(f)
        # The optimizer may choose slightly different dual prices.
        for a,b in zip(obj["panels"],existing["panels"],strict=True):
            assert a["held"]==b["held"] and a["calibration"]==b["calibration"]
        print("Both calibration and held counts match. Identical prices:",obj==existing)
