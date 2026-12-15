"""One unit per training run, including each entire battery per run."""
from gates import GATES, np, csv, NAMES
from cross_summary import contrast
import sys

def summary(path):
    with open(path) as f:
        raw=list(csv.DictReader(f))
    assert len(raw)==64*len(NAMES)*5
    def group(name,mode='single',code='middle'):
        r=[v for v in raw if v["name"]==name and v["mode"]==mode and v["code"]==code]
        assert [int(v["seed"]) for v in r]==list(range(183501,183565))
        return {k:np.array([float(x[k]) for x in r]) for k in list(r[0])[4:]}
    a=group("buy_edge")
    b=group("direct_center")
    for label,z in [
        ("one decision",a["xor"]-b["xor"]),
        ("codes too wide",a["or_full"]-group("buy_edge",code="wide")["or_full"]),
        ("codes too close",a["xor_full"]-group("buy_edge",code="close")["xor_full"]),
        ("exposure",a["full"]-group("buy_center")["full"]),
        ("real pairs",group("buy_edge","joined")["xor"]-group("direct_center","joined")["xor"]),
        ("issue again",group("buy_edge","return")["full"]-group("buy_edge","joined")["full"])
    ]:
        print(label,end=" ")
        contrast(z,6)
    keys="and or xor outside and_full or_full xor_full fraction full center".split()
    print(" ".join(keys))
    for mode in ("single","joined","return"):
        for tag in NAMES:
            g=group(tag,mode)
            print(mode,tag,*["%.5f"%g[k].mean() for k in keys])
    for alt in ("wide","close"):
        for tag in ("buy_edge","add"):
            g=group(tag,code=alt)
            print(alt,tag,*["%.5f"%g[k].mean() for k in keys])
    contrast(a["xor"]-b["outside"],1)
    contrast(a["xor"]-group("buy_plain")["xor"],1)
    for tag in NAMES:
        scores=group(tag,"joined")
        print(tag,*(int((scores[k]>=.9).sum()) for k in ("xor","fraction","full")))

if __name__=="__main__":
    summary(sys.argv[1])
