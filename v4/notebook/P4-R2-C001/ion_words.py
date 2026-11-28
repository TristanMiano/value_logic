"""Short operational calibration and held-out pulse contracts in six ion data runs."""
import argparse
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re
from urllib.request import urlopen

import numpy as np

REVISION = "fc939f90f7a2b32a20aec34f36465259f38837a3"
BASE = ("https://raw.githubusercontent.com/pyGSTio/supplemental-info-arXiv-1605.07674/"
        + REVISION + "/ExperimentalData/")
FILES = {
    "2014_04_17-compensatedTraining.txt": "77d0da7bba7c9a54f5e79fb8e2c00f962d5ea75be72b770f08c7c5d729656d99",
    "2014_12_02-GSTCompensatedDrift_randomized_condensed.txt": "2a3536a2078373e4808d83fed147a3f8eff140d2ee866a1a9fcda2cc36801910",
    "2015_02_09-GSTCompensatedDrift_condensed.txt": "d76439b88c30559421c7170a0706b0f1afed2be50fe9d2056c449dcf6bb7897c",
    "2015_03_02-GST_condensed.txt": "3a03ba695f57f4e098d350b61659d3ca1804e90407e0ccd10764efd701bdd4c1",
    "2015_03_19-GSTBest_condensed.txt": "4f2053233f282cabe65bd587d64688f7c16d4e7d52357da8ee66edd419178be1",
    "2015_03_30-GST_BB1_XYXY_8192_condensed.txt": "5ca509cb8e6cfe8996b8a1339457bc7f96d4efe0a3bdb8b550c3c496ce53f686",
}
A = ("", "x", "y", "xx")
B = ("yyy", "xx", "", "xxx")
TOKEN = re.compile(r"\((?:G[ixy])+\)\^[0-9]+|G[ixy]")


def short_word(spec, max_length=24, alphabet="xy"):
    if spec == "{}":
        return ""
    chunks = TOKEN.findall(spec)
    if "".join(chunks) != spec:
        raise ValueError("unknown pulse syntax: " + spec)
    parts = []
    total = 0
    for chunk in chunks:
        base = "".join(re.findall("G([ixy])",chunk))
        count = int(chunk.split("^")[1]) if "^" in chunk else 1
        total += len(base)*count
        if total > max_length or any(ch not in alphabet for ch in base):
            return None
        parts.append(base*count)
    return "".join(parts)


def load_runs(directory, fetch=False, max_length=24, alphabet="xy"):
    if fetch:
        directory.mkdir(parents=True,exist_ok=True)
    runs = []
    for name, expected in FILES.items():
        path = directory/name
        if fetch and not path.exists():
            with urlopen(BASE+name,timeout=45) as response:
                data = response.read()
            if sha256(data).hexdigest() != expected:
                raise ValueError("download disagrees with pinned data: "+name)
            path.write_bytes(data)
        data = path.read_bytes()
        assert sha256(data).hexdigest() == expected
        counts = defaultdict(lambda: np.zeros(2,dtype=int))
        for row in data.decode("ascii").splitlines():
            if not row.strip() or row.startswith("#"):
                continue
            circuit, success, total, *_ = row.split()
            word = short_word(circuit, max_length, alphabet)
            if word is None:
                continue
            k,n = float(success),float(total)
            assert k.is_integer() and n.is_integer() and 0 <= k <= n and n > 0
            counts[word] += int(k),int(n)
        runs.append((name[:10],dict(counts)))
    return runs


def circuits(left, middle, right):
    return [p+middle+s for p in left for s in right]


def design():
    return set(sum((circuits(a,w,b) for a,w,b in [
        (A,"",A),(A,"x",A),(A,"y",A),(B,"",B),(B,"y",B),(A,"",B)]),[]))


def fit(counts):
    def table(a,w,b):
        names = circuits(a,w,b)
        return np.array([counts[v][0]/counts[v][1] for v in names]).reshape(4,4)
    ca, cb = table(A,"",A), table(B,"",B)
    tx = table(A,"x",A) @ np.linalg.inv(ca)
    ty = table(A,"y",A) @ np.linalg.inv(ca)
    local_y = table(B,"y",B) @ np.linalg.inv(cb)
    bridge = table(A,"",B) @ np.linalg.inv(cb)
    models = {"one chart":(tx,ty), "two bridged":(tx,bridge@local_y@np.linalg.inv(bridge)),
              "two verbatim":(tx,local_y)}
    return models, ca, [np.linalg.cond(v) for v in (ca,cb,bridge)]


def predict_model(model,ca,word):
    state = np.eye(4)[0]
    for gate in word:
        state = state @ model[gate=="y"]
    return state @ ca[:,0]


def nominal(word):
    x,y,z = 0,0,1
    for gate in word:
        if gate == "x":
            y,z = -z,y
        elif gate == "y":
            x,z = z,-x
    return (1-z)/2


def scoring(y,p):
    # Expected missed receipts per 1000 uniform-price jobs, relative to
    # optimizing separately against each finite held-out empirical frequency.
    return 500*np.mean((y-np.clip(p,0,1))**2)


def main(directory,fetch=False):
    runs = load_runs(directory,fetch)
    train = design()
    previous = None
    all_rows = []
    for date, counts in runs:
        missing = train - counts.keys()
        if missing:
            print(date,"incomplete design",len(missing),sorted(missing))
            previous = counts
            continue
        models,ca,condition = fit(counts)
        words = sorted(counts.keys()-train,key=lambda s:(len(s),s))
        # Allow reversed detector polarity, chosen on the empty calibration only.
        invert = counts[""][0]/counts[""][1]>.5
        predictions = {k:np.array([predict_model(m,ca,w) for w in words]) for k,m in models.items()}
        ideal = np.array([nominal(w) for w in words])
        predictions["nominal"] = 1-ideal if invert else ideal
        p = np.array([counts[w][0]/counts[w][1] for w in words])
        n = np.array([counts[w][1] for w in words])
        lengths = np.array([len(w) for w in words])
        print(date,len(train),"unique fit circuits",sum(counts[w][1] for w in train),"fit shots",
              len(words),"holdouts",sum(n),"holdout shots","conditions",np.round(condition,2))
        for low,high in ((1,8),(9,16),(17,24)):
            mask = (lengths>=low)&(lengths<=high)
            if not np.any(mask):
                continue
            values = {k:round(scoring(p[mask],v[mask]),3) for k,v in predictions.items()}
            print("  lengths",low,high,"circuits",int(mask.sum()),values)
        for i,w in enumerate(words):
            all_rows.append([p[i],*(v[i] for v in predictions.values())])
        if previous:
            matched = [i for i,w in enumerate(words) if w in previous]
            if matched:
                prior = np.array([previous[words[i]][0]/previous[words[i]][1] for i in matched])
                print("  previous-run direct",len(matched),round(scoring(p[matched],prior),3),
                      "current-run bridged",round(scoring(p[matched],predictions["two bridged"][matched]),3))
        previous = counts
    rows = np.array(all_rows)
    if len(rows):
        print("all eligible run-circuits",len(rows),"mean regret/1000",
              {k:round(scoring(rows[:,0],rows[:,j+1]),3) for j,k in enumerate(predictions)})


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--fetch",action="store_true",help="download missing pinned source files")
    args=parser.parse_args()
    main(args.directory,args.fetch)
