"""After the frequency transfer test. Same pinned inputs and split. P5-C002."""
from move_prices import (Path, sys, np, table, inputs, counted, prices, design)
from hashlib import sha256


def diag(src, d, h):
    tr = d["cal"]
    test = d["test"]


    def tab(a, ids):
        return counted(a["code"][ids, h], a["hits"][ids, h])
    num, target = tab(d, test)
    cal_num, cal_sum = tab(d, tr)
    actuals = []
    for g in design(src, h):
        q, qb = prices(*tab(src, src["cal"]), g)
        p, pb = prices(cal_num, cal_sum, g)
        r, rb = prices(num, target, g)
        # Keep the old differences, adjust each level to the local mean,
        # with the frequencies of states in the calibration set.
        centered = np.clip(q+pb-cal_num@q/len(tr), 0, 1)
        def score(bid):
            cash = (bid*target-.5*num[:,None]*bid**2)/num.sum()
            return np.array([cash[:,:4].sum(0).mean(),cash[:,4:].sum(0).mean()])
        local = score(pb)
        # Use one direction label per complete file to measure the value of
        # a state; subtract finite-group noise in each empirical oracle.
        def corrected(grp):
            v = np.zeros(10)
            small = False
            for i in np.unique(grp):
                n = num[grp==i].sum()
                s = target[grp==i].sum(0)
                if n==0:
                    continue
                if n==1:
                    small = True
                    break
                v += s*(s-1)/(n-1)
            if small:
                return np.full(2,np.nan)
            v /= 2*num.sum()
            return np.array([v[:4].mean(), v[4:].mean()])
        oracle = corrected(g)-corrected(np.zeros_like(g))
        actuals.append([score(q)-local,score(centered)-local,score(p)-local,
                        score(r)-score(rb),oracle,score(q)-score(qb)])
    return np.array(actuals)


if __name__=="__main__":
    folder = Path(sys.argv[1])
    src = table(folder)
    res = []
    for name,d in inputs(folder):
        for h in [0,1]:
            a=diag(src,d,h)
            res.append(a)
            print(name, h, "full readout of varied, also opposed corrected")
            print(np.vstack([a[1],a[0,4]]).T.round(6))
    a=np.stack(res)
    main=a[:,:,[5,2,0]]
    token=sha256(np.rint(main*1e8).astype("<i8").tobytes()).hexdigest()
    print(token)
    assert token=="37005b8d5205b67f1af3f4d8b7c9899ead08267fd77b74012395bdce7bb2b728"
    print("varied averages, positives")
    print(a[:,1].mean(0).T.round(7), (a[:,1]>0).sum(0).T)
    print("wins over opposite, per method")
    print((a[:,1]>a[:,0]).sum(0).T)
