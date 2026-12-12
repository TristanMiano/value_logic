"""Exploratory tests of T100 transfer, including simple rivals. P5-C002, Codex (GPT-6)."""
from quarters import (np, counted, MASKS, PAIRS, scores, prices, service, table, sys,
                      Path, combinations)
from fractions import Fraction as F
from itertools import groupby


def exact(num, sums):
    # Enumerate all two-partitions again with exact integer sufficient counts.
    total = int(sum(num))
    h = [list(map(int, v)) for v in sums]
    hits = list(map(int, sums.sum(0)))
    def values(mask):
        selected = [i for i in range(1, 16) if mask >> (i-1) & 1]
        size = sum(int(num[i]) for i in selected)
        if size in (0, total):
            return (F(0), F(0))
        b = [sum(h[i][j] for i in selected)*total - size*hits[j] for j in range(4)]
        denom = 24*total**2*size*(total-size)
        return (F(sum((b[i]-b[j])**2 for i, j in PAIRS), denom),
                F(3*sum(x*x for x in b), denom))
    pairs = [values(z) for z in range(2**15)]
    o, v = (max(range(len(pairs)), key=lambda x:pairs[x][i]) for i in (0,1))
    assert pairs.count(pairs[o]) == 1 and pairs.count(pairs[v]) == 1
    assert sum(p[0]==pairs[o][0] for p in pairs) == 1
    assert sum(p[1]==pairs[v][1] for p in pairs) == 1
    low = min((pairs[o][0]-x)/(pairs[o][0]-x+y-pairs[o][1]) for x,y in pairs if y>pairs[o][1])
    high = max((x-pairs[v][0])/(x-pairs[v][0]+pairs[v][1]-y) for x,y in pairs if x>pairs[v][0])
    print("exact opposite, varied masks", o, v)
    print("shares where first leaves, final reached", low, high, float(low), float(high))
    print("exact old loss and direct gain", float(pairs[o][0]-pairs[v][0]),
          float(pairs[v][1]-pairs[o][1]))
    assert high < F(1,4)


def mask(rank):
    return MASKS[rank].astype(int)


def run(d, group, h, detail):
    tr,cal,test = (d[q] for q in ("tr","cal","test"))
    group = list(group)
    others = [i for i in range(12) if i not in group]
    if detail:
        others = list(range(6, 12))
    y = d["hits"][:, h][:, group+others]
    code = d["rising"][:, h][:, group] @ (1 << np.arange(4))
    train = counted(code[tr], y[tr,:4])
    if detail:
        exact(*train)
    opts = scores(*train)
    chosen = {k:int(np.flatnonzero(v >= max(v)-1e-12)[0]) for k, v in opts.items()}
    assert chosen["direct"] == chosen["varied"]
    readout = counted(code[cal], y[cal])
    wt, sy = counted(code[test], y[test])
    n = wt.sum()
    votes = np.array([i.bit_count() for i in range(16)])
    simple = {"unanimous":(votes%4==0).astype(int), "all up":(votes==4).astype(int),
              "majority":(votes>=3).astype(int)}
    rules = {"opposed": mask(chosen["opposed"]), "varied":mask(chosen["varied"]),
             "option":mask(chosen["option"]), "full":np.arange(16), **simple}
    gains = {}
    for k,g in rules.items():
        price, base = prices(*readout, g)
        units = ((price-base)*sy-(price**2-base**2)*wt[:,None]/2).sum(0)/n
        gains[k] = np.array([units[:4].mean(), units[4:].mean()])
        if detail:
            direct = service(y[test,:4], price[code[test],:4], base[:4]).mean()
            assert abs(direct-gains[k][0])<1e-12
            print(k, "main and other", gains[k].round(7))
    if detail:
        m = rules["varied"]
        for ix in [0, 1]:
            print("varied group", ix, "members", np.where(m==ix)[0],
                  "test cases", wt[m==ix].sum(), "accuracy",
                  round(sy[m==ix,:4].sum()/(4*wt[m==ix].sum()), 5))
    matches = np.array([np.all(g==rules["varied"]) or np.all(1-g==rules["varied"])
                        for g in simple.values()])
    return (np.vstack(list(gains.values())), matches)


if __name__=="__main__":
    d = table(Path(sys.argv[1]), True)
    if len(sys.argv)>2:
        np.savez_compressed(sys.argv[2], **d)
    for h in range(2):
        print("main horizon", [1,8][h])
        run(d, range(4), h, True)
    res = []
    matches = []
    for group in combinations(range(12), 4):
        a = [run(d, group, h, False) for h in range(2)]
        res.append([x[0] for x in a])
        matches.append([x[1] for x in a])
    print("pairs of panels, overlaps", len(res))
    print("unanimous, all up, majority mask counts", np.array(matches).sum(0))
    res = np.array(res)
    for label, v in [("one",res[:,0]), ("eight",res[:,1]), ("both",res.mean(1))]:
        print(label, "mean gains")
        print(v.mean(0).round(6))
        improvement = v[:,1]-v[:,0]
        print("wins over opposed, mean, min", (improvement>1e-10).sum(0),
              improvement.mean(0).round(6), improvement.min(0).round(6))
        print("option mask score same in both uses", (abs(v[:,1]-v[:,2])<1e-10).all(1).sum())
