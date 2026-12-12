"""M4 transfer to four other frequencies. P5-C002, Codex (GPT-6)."""
from quarters import (csv, io, np, os, sys, shutil, subprocess, Path, ORDER,
                      BLOBS, blob, table, counted, scores, MASKS, prices)
from hashlib import sha256

META = {
    "Monthly": ("M", 48000, 18, "d956904cd5991422f70598453571572f5e6ba7f3",
                "c27ca44ca20b15a40da9e96ca1867f1fff7aeecb"),
    "Weekly": ("W", 359, 13, "8760c8b31bba7da2d2e495ccb06909267a4b900a",
               "36cdf6284b397ecef9a054838630f51ffdf5cc1f"),
    "Daily": ("D", 4227, 14, "2393f4c26e7e002b3df8d173d83902ab26596928",
              "141594f92a932b99000c0566d94f0130ee3ec635"),
    "Hourly": ("H", 414, 48, "8c30294d79ac2b2f4c71b2769b74057d86143fbf",
               "34fa4fbedbba8263e12d52f321a01235c23404d3")
}
for name, (_, n, h, train, test) in META.items():
    BLOBS["Dataset/Train/"+name+"-train.csv"] = train
    BLOBS["Dataset/Test/"+name+"-test.csv"] = test


def parse(raw, sets, last=False):
    out = {n:{} for n in sets}
    by_letter = {META[n][0]:n for n in sets}
    for row in csv.reader(io.TextIOWrapper(io.BytesIO(raw), encoding="utf-8-sig", newline="")):
        if not row or row[0][:1] not in by_letter or not row[0][1:].isdigit():
            continue
        name = by_letter[row[0][0]]
        idx = int(row[0][1:])
        assert idx not in out[name]
        if last:
            while row[-1].strip() in ("", "NaN", "NA"):
                row.pop()
            v = row[-1:]
        else:
            v = [row[1], row[META[name][2]]]
        out[name][idx] = [float(z) if z.strip() not in ("", "NA", "NaN") else np.nan for z in v]
    for name in sets:
        ids = sorted(out[name])
        assert ids==list(range(1,META[name][1]+1)), (name,len(ids))
        out[name] = np.array([out[name][j] for j in ids])
    return out


def inputs(folder):
    last, actual = {}, {}
    for name in META:
        last.update(parse(blob(folder, "Dataset/Train/"+name+"-train.csv"), [name], True))
        actual.update(parse(blob(folder, "Dataset/Test/"+name+"-test.csv"), [name]))
        print("observed", name, len(actual[name]), flush=True)
    methods = []
    for code in ORDER[:4]+ORDER[6:]:
        name = "submission-"+code+".rar"
        blob(folder, "Point Forecasts/"+name)
        tar = os.getenv("M4_BSDTAR") or shutil.which("bsdtar") or "tar"
        raw = subprocess.check_output([tar,"-xOf",str((folder/name).resolve())])
        methods.append(parse(raw, META))
    for name in META:
        pred = np.stack([m[name] for m in methods], axis=2)
        data = np.column_stack([pred.reshape(len(pred),-1), last[name], actual[name]])
        good = np.isfinite(data).all(1)
        rise = pred[good] > last[name][good,:,None]
        truth = actual[name][good] > last[name][good]
        hits = (rise==truth[:,:,None]).astype(float)
        code = rise[:,:,:4]@(1 << np.arange(4))
        ix = np.random.default_rng(130614).permutation(len(hits))
        cal, test = np.split(ix, [3*len(ix)//10])
        yield name, dict(hits=hits, code=code, cal=cal, test=test)


def design(data, h):
    tr = data["tr"]
    opts = scores(*counted(data["code"][tr,h], data["hits"][tr,h,:4]))
    masks = {k:int(np.flatnonzero(v>=max(v)-1e-12)[0]) for k,v in opts.items()}
    assert [masks["opposed"], masks["varied"]] == [[8193,16383],[10753,16384]][h]
    assert masks["option"] == masks["varied"]
    return [MASKS[masks[k]].astype(int) for k in ("opposed", "varied", "option")]+[
        np.arange(16), np.array([int(x in (0,15)) for x in range(16)])]


def evaluate(original, target, h):
    def stats(d):
        cal = d["cal"]
        return counted(d["code"][cal,h], d["hits"][cal,h])
    src, local = stats(original), stats(target)
    test = target["test"]
    y = target["hits"][test,h]
    code = target["code"][test,h]
    result = []
    def profit(p):
        return p*y-p*p/2
    for group in design(original,h):
        q, qb = prices(*src, group)
        p, pb = prices(*local, group)
        money = [profit(q[code])-profit(qb), profit(p[code])-profit(pb),
                 profit(q[code])-profit(pb)]
        result.append([[v[:,:4].mean(), v[:,4:].mean()] for v in money])
    return np.array(result)


if __name__=="__main__":
    folder = Path(sys.argv[1])
    quarter = table(folder)
    records = []
    for name,d in inputs(folder):
        print("transfer", name, len(d["test"]))
        for h in (0,1):
            a = evaluate(quarter,d,h)
            records.append(a)
            print(["first","last"][h], "rows opposed varied option full unanimity, columns fixed local fixed-vs-local for each target")
            print(np.column_stack((a[:,:,0],a[:,:,1])).round(7))
    a = np.stack(records)
    assert np.allclose(a[:,1], a[:,2])
    print("mean", a.mean(0).reshape(5,6).round(7))
    print("wins against opposed", (a[:,1]>a[:,0]).sum(0))
    print("repaired", ((a[:,1,2]<0) & (a[:,1,1]>0)).sum(0))
    print("hash of 8-place table", sha256(np.rint(a*1e8).astype("<i8").tobytes()).hexdigest())
