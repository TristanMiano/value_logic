"""Price the provenance of two archived classifiers under changing downstream demands."""
from argparse import ArgumentParser
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import re
from urllib.request import urlopen


REVISION = "ccd0c01d42c0a8a834e90ec141e7f24fa915dc23"
BASE = f"https://raw.githubusercontent.com/rgeirhos/texture-vs-shape/{REVISION}/raw-data"
PANELS = {"cross":"style-transfer-512-nomask-experiment", "ordinary":"original-experiment"}
MODELS = {"resnet50":"", "alexnet":"_lr0.001", "vgg16":"_lr0.01",
          "squeezenet1_1":"_lr0.001"}
CUES = re.compile(r"_([a-z]+)\d+(?:-([a-z]+)\d+)?\.png$")


def read_pair(directory, arch, panel, hashes, fetch=False):
    prefix = PANELS[panel]
    result = []
    for version in ("","_train_60_epochs"+MODELS[arch]):
        name = f"{prefix}_{arch}{version}_session-1.csv"
        path = directory/name
        if fetch and not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            data = urlopen(f"{BASE}/{prefix}-trained-CNNs/{name}",timeout=20).read()
            if sha256(data).hexdigest() != hashes[name]:
                raise ValueError("Unexpected download: "+name)
            path.write_bytes(data)
        if sha256(path.read_bytes()).hexdigest() != hashes[name]:
            raise ValueError("Unexpected data: "+name)
        entries = {}
        with path.open(newline="", encoding="utf-8") as source:
            for row in csv.DictReader(source):
                key = row["imagename"]
                a,b = CUES.search(key).groups()
                assert row["category"] == a and key not in entries
                answer = row["object_response"]
                if panel == "cross" and a == b:
                    continue
                code = "object" if answer==a else "surface" if answer==b else "other"
                entries[key] = (a,b,code)
        result.append(entries)
    x,y = result
    assert x.keys() == y.keys() and all(x[k][:2]==y[k][:2] for k in x)
    return [(a,b,c,y[key][2]) for key,(a,b,c) in x.items()]


def distribution(rows, model):
    counts = Counter(row[2+model] for row in rows)
    return {o: counts[o]/len(rows) for o in ("object","surface","other")}


def advantages(rows):
    a,b = (distribution(rows,k) for k in (0,1))
    # Original has a surface advantage, second history an object advantage.
    return b["object"]-a["object"], a["surface"]-b["surface"]


def boundary(rows):
    obj,surf = advantages(rows)
    return surf/(obj+surf) if obj>0 and surf>0 else None


def success(train_job, eval_job, train_obs, eval_obs):
    score = 0
    for own in (0,1):
        for cue, mass in eval_obs[own].items():
            if mass==0:
                continue
            post = [z[cue] for z in train_obs]
            if not sum(post):
                post = [1,1]
            for job in ("object","surface"):
                # Estimate A's advantage over B from the audit and training fold.
                advantage = (post[0]-post[1])*(train_job[0][job]-train_job[1][job])
                take_a = 1 if advantage>0 else 0 if advantage<0 else .5
                score += mass/4 * (take_a*eval_job[own][job]+(1-take_a)*eval_job[1-own][job])
    return score


def routing(cross, ordinary):
    cats = sorted({row[0] for row in cross})
    assert len(cats)==16
    final = Counter()
    for fold in (0,1):
        cut = set(cats[fold::2])
        train = [r for r in cross if r[0] not in cut]
        test = [r for r in cross if r[0] in cut]
        target_train, target_test = ([distribution(rows,k) for k in (0,1)] for rows in (train,test))
        options = {"blind": ([{"blank":1}]*2, [{"blank":1}]*2),
                   "tag": ([{0:1,1:0},{0:0,1:1}],[{0:1,1:0},{0:0,1:1}])}
        for key, panel in (("ordinary",ordinary),("crossed",cross)):
            options[key] = ([distribution([r for r in panel if r[0] not in cut],k) for k in (0,1)],
                            [distribution([r for r in panel if r[0] in cut],k) for k in (0,1)])
        out = {key: success(target_train,target_test,a,b) for key,(a,b) in options.items()}
        print("holdout object categories",fold, len(test), {k:round(v,6) for k,v in out.items()})
        for k,v in out.items():
            final[k]+=v*len(test)/len(cross)
    print("pooled", {k:round(v,6) for k,v in final.items()})


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--fetch",action="store_true")
    args=parser.parse_args()
    manifest=Path(__file__).with_name("cue_hashes.txt")
    hashes={name:h for h,name in (line.split() for line in manifest.read_text().splitlines())}
    for arch in MODELS:
        cross=read_pair(args.directory,arch,"cross",hashes,args.fetch)
        print(arch,len(cross),[distribution(cross,k) for k in (0,1)],"crossing",boundary(cross))
        if arch=="resnet50":
            ordinary=read_pair(args.directory,arch,"ordinary",hashes,args.fetch)
            print("ordinary",len(ordinary),[distribution(ordinary,k) for k in (0,1)])
            for i in (0,1):
                omit=[boundary([r for r in cross if r[i]!=c]) for c in {r[i] for r in cross}]
                print("omit one",("shape","surface")[i],"crossings",sum(x is not None for x in omit),
                      "range",min(x for x in omit if x is not None),max(x for x in omit if x is not None))
            routing(cross,ordinary)


if __name__ == "__main__":
    main()
