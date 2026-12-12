"""M4 findings after scoring. Finite distribution and calibration checks. P5-C002."""
import csv
import io
import sys
from pathlib import Path
from m4_transfer import np, SIGN, fit_rates, classes, prep, bid, markets, earn, logistic, solve
from forecasts import blob


def held(vals,h,k):
    tr,te = vals["tr"],vals["test"]
    idx,future,_,_ = prep(vals,h)
    y = future[:,k]
    q,v = fit_rates(idx,y,tr)
    mu = q@v
    counts = np.bincount(idx[te],minlength=64)
    keep = counts>0
    Q = counts[keep]/len(te)
    V = np.bincount(idx[te],weights=y[te],minlength=64)[keep]/counts[keep]
    baseline = (Q@V-mu)**2/2
    ideal = Q@((V-Q@V)**2)
    print("h,target, #files, centered ideal, uncertainty penalty",h,k,
          keep.sum(),ideal/2,baseline)
    for name,s,w in markets():
        D = .1*w@((s*s)@q-(s@q)**2)
        S = s[:,keep]
        low,high = solve(Q,w[:,None]*Q,S,V,D,common=True)[:2]
        assert abs(low-high)<5e-6
        adaptive = (ideal-high)/2
        prices = solve(q,w[:,None]*q,s,v,D,common=True)
        bills,lam = prices[-2:]
        B = Q@bills[keep]+lam*D
        delta = np.sqrt(Q@((V-v[keep])**2))
        universal = (ideal-(np.sqrt(B)+delta)**2)/2
        fixed = .5*(ideal-Q@((V-bid(q,v,classes(s))[keep])**2))
        print(name,"allowed old loss; shifted minimum, with frozen decoder >=,",
              "frozen perfect, estimate RMS",np.round([D/2,adaptive,universal,fixed,delta],8))


def bygroup(vals,domain):
    tr,te=vals["tr"],vals["test"]
    yout=[]
    for h in range(2):
        idx,fut,raw,mom = prep(vals,h)
        y = fut[:,1]
        mu = y[tr].mean()
        q,v = fit_rates(idx,y,tr)
        anchor = v[idx]
        count = bid(q,v,SIGN.sum(1).astype(int))[idx]
        agree = bid(q,v,classes(next(markets())[1]))[idx]
        other = fut[:,0]
        qb,vb = fit_rates(idx,other,tr)
        panel = vb[idx]
        lr = logistic(raw,y,tr)
        yout.append(np.array([earn(y[te],z[te])-earn(y[te],mu) for z in
                        [agree,anchor,count,lr,panel,SIGN[idx].mean(1)]]))
    scores = np.mean(yout,axis=0)
    print("Held case mix: agreement, anchor, vote count, change, calibrated to others, raw")
    print("overall",np.round(scores.mean(1),7))
    for k in sorted(set(domain)):
        which = domain[te]==k
        print(k,which.sum(),np.round(scores[:,which].mean(1),7))
    print("Transfer calibration by number voting up")
    for h in (0,1):
        idx,fut,_,_=prep(vals,h)
        vote = SIGN[idx[te]].sum(1)
        for i in range(7):
            print(h,i,np.sum(vote==i),np.round(fut[te[vote==i]].mean(0),5))


def main(root):
    d = dict(np.load(root/"table.npz"))
    rows = csv.DictReader(io.StringIO(blob(root,"Dataset/M4-info.csv").decode("utf-8-sig")))
    meta = {r["M4id"]:r["category"] for r in rows}
    dom = np.array([meta["Y"+str(i+1)] for i in range(23000)])
    bygroup(d,dom)
    for k in range(2):
        for h in range(2):
            held(d,h,k)


if __name__=="__main__":
    main(Path(sys.argv[1]))
