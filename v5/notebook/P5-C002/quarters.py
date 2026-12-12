"""One-bit programs on M4 quarterly forecast judgments. P5-C002, Codex (GPT-6)."""
import os
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"
from pathlib import Path
from itertools import combinations
import csv
import io
import shutil
import subprocess
import sys

import numpy as np

from forecasts import BLOBS, ORDER, blob

BLOBS.update({
    "Dataset/Test/Quarterly-test.csv": "841cd91e32a95756e1d8a639997eafa448de9150",
    "Dataset/Train/Quarterly-train.csv": "94ce474ab74463e3db3edb616b5948be6af5079c"
})
MASKS = ((np.arange(2**15)[:, None] * 2 >> np.arange(16)) & 1).astype(float)
PAIRS = list(combinations(range(4), 2))


def read(data, last=False):
    values = {}
    for row in csv.reader(io.StringIO(data.decode('utf-8-sig'))):
        if not row or row[0][:1] != "Q" or not row[0][1:].isdigit():
            continue
        i = int(row[0][1:])
        assert i not in values
        if last:
            while row[-1].strip() in ("", "NaN", "NA"):
                row.pop()
            v = row[-1:]
        else:
            v = [row[1], row[8]]
        values[i] = [float(s) if s.strip() not in ("", "NA", "NaN") else np.nan for s in v]
    assert set(values) == set(range(1, 24001)), len(values)
    return np.array([values[i] for i in sorted(values)])


def table(folder, all_methods=False):
    last = read(blob(folder, "Dataset/Train/Quarterly-train.csv"), True)
    actual = read(blob(folder, "Dataset/Test/Quarterly-test.csv"))
    pred = []
    for code in (ORDER if all_methods else ORDER[:4]+ORDER[6:]):
        name = "submission-"+code+".rar"
        blob(folder, "Point Forecasts/"+name)
        tar = os.getenv("M4_BSDTAR") or shutil.which("bsdtar") or "tar"
        pred.append(read(subprocess.check_output([tar, "-xOf", str((folder/name).resolve())])))
    pred = np.stack(pred, axis=2)
    good = np.isfinite(np.column_stack((last, actual, pred.reshape(len(last), -1)))).all(axis=1)
    rising = pred[good] > last[good, :, None]
    truth = actual[good] > last[good]
    # The paperwork of one chosen job reconstructs the training label.
    # Check using a different uniformly selected service on each row.
    ix = np.random.default_rng(130613).integers(4, size=truth.shape)
    chosen = np.take_along_axis(rising, ix[:, :, None], 2)[:, :, 0]
    receipt = (chosen == truth)
    inferred = np.where(receipt, chosen, ~chosen)
    assert np.array_equal(inferred, truth)
    code = rising[:, :, :4] @ (1 << np.arange(4))
    hits = (rising == inferred[:, :, None]).astype(float)
    ids = np.random.default_rng(130612).permutation(len(code))
    tr, cal, test = np.split(ids, [len(ids)//2, 7*len(ids)//10])
    print("n, train, calibration, evaluation", len(code), len(tr), len(cal), len(test))
    if all_methods:
        return dict(code=code, hits=hits, tr=tr, cal=cal, test=test, rising=rising)
    return dict(code=code, hits=hits, tr=tr, cal=cal, test=test)


def counted(code, y):
    return np.bincount(code, minlength=16), np.stack(
        [np.bincount(code, weights=v, minlength=16) for v in y.T], axis=1)


def scores(num, sums):
    # Weighted between-group squared distances from constant single and pair bids.
    n = num.sum()
    size = MASKS@num
    contrasts = MASKS@(sums-num[:, None]*sums.sum(0)/n)
    denom = size*(n-size)
    scale = np.divide(1, denom, out=np.zeros(len(size)), where=denom>0)
    single = .5*np.mean(contrasts**2, 1)*scale
    pair = .25*sum((contrasts[:, i]-contrasts[:, j])**2 for i, j in PAIRS)*scale/6
    both = .25*sum(((contrasts[:, i]-contrasts[:, j])**2+
                     (contrasts[:, i]+contrasts[:, j])**2)/2 for i, j in PAIRS)*scale/6
    assert np.max(abs(single-both)) < 1e-12
    return dict(opposed=pair, varied=both, option=.75*pair+.25*single, direct=single)


def prices(num, sums, group):
    membership = np.eye(1+group.max())[group]
    sizes = membership.T@num
    weighted = membership.T@sums
    base = sums.sum(0)/num.sum()
    by_group = np.divide(weighted, sizes[:, None],
                         out=np.tile(base, (len(sizes), 1)), where=(sizes[:, None]>0))
    return by_group[group], base


def service(y, pred, ref):
    return ((pred-ref)*y-(pred**2-ref**2)/2).mean(1)


def pair_gain(y, pred, ref, varied=False):
    # Integrate advantage of the fitted rule over the constant pricing rule.
    total = 0
    for i, j in PAIRS:
        for s in ([1, -1] if varied else [1]):
            def cut(arr):
                return arr[..., i]-.5-s*(arr[..., j]-.5)
            p, q, v = cut(pred), cut(ref), cut(y)
            total += ((v-q)**2-(v-p)**2)/4
    return total/(12 if varied else 6)


def run(code, hits, tr, cal, test):
    learn = counted(code[tr], hits[tr, :4])
    readout = counted(code[cal], hits[cal])
    opts = scores(*learn)
    chosen = {k:int(np.flatnonzero(v >= max(v)-1e-12)[0]) for k, v in opts.items()}
    assert chosen["direct"] == chosen["varied"]
    print("masks", chosen)
    print("opposed peak, varied peak", max(opts["opposed"]), max(opts["varied"]))
    for dl in (1e-12, .0001, .001):
        ids = opts["opposed"] >= max(opts["opposed"])-dl
        print("training tolerance, masks, range on direct", dl, ids.sum(),
              opts["direct"][ids].min(), opts["direct"][ids].max())
    all_results = {}
    for k in ["opposed", "varied", "option", "full"]:
        mask = np.arange(16) if k == "full" else MASKS[chosen[k]].astype(int)
        fitted, base = prices(*learn, mask)
        if k != "full":
            pred = fitted[code[tr]]
            for kind in ("opposed", "varied"):
                gain = pair_gain(hits[tr], pred, base, kind=="varied")
                assert abs(gain.mean() - opts[kind][chosen[k]]) < 1e-12
        w = hits[test]
        old = pair_gain(w, fitted[code[test]], base)
        old_varied = pair_gain(w, fitted[code[test]], base, True)
        reader, constant = prices(*readout, mask)
        pred = reader[code[test]]
        single = service(w[:, :4], pred[:, :4], constant[:4])
        panel = service(w[:, 4:], pred[:, 4:], constant[4:])
        all_results[k] = np.column_stack([old, old_varied, single, panel])
        print(k, "opposed, varied, later, other", all_results[k].mean(0).round(8))
    return all_results


def describe(label, res):
    print(label, "paired vs opposition, then standard errors")
    for k in ["varied", "option", "full"]:
        diff = res[k]-res["opposed"]
        print(k, diff.mean(0).round(8), (diff.std(0, ddof=1)/len(diff)**.5).round(8))


if __name__ == "__main__":
    data = table(Path(sys.argv[1]))
    if len(sys.argv)>2:
        np.savez_compressed(sys.argv[2], **data)
    results = []
    for h in range(2):
        res = run(data["code"][:, h], data["hits"][:, h], data["tr"], data["cal"], data["test"])
        describe([1,8][h], res)
        results.append(res)
    pooled = {k:(results[0][k]+results[1][k])/2 for k in res}
    describe("equal horizons", pooled)
