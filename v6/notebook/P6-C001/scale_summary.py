"""All paired comparisons use the training draw as the independent unit."""
from scale_fit import ARMS
from cross_summary import contrast,csv,sys,np

def report(path):
    with open(path) as f:
        raw=list(csv.DictReader(f))
    assert len(raw)==len(ARMS)*64
    data={}
    for arm in ARMS:
        rows=[x for x in raw if x["name"]==arm]
        assert [int(x["seed"]) for x in rows]==list(range(216501,216565))
        data[arm]={k:np.array([float(x[k]) for x in rows]) for k in rows[0]
                   if k not in ("name","seed") and rows[0][k]}
    a=data["group"]
    for field,other in (("five","pairs"),("five","swap"),("tv","pairs"),
                        ("tv","swap"),("five","both"),("skew","raw")):
        print(field,other,end=" ")
        contrast(data[other][field]-a[field],6)
    for keys in ("old1 old2 old3 tv cause disagree move",
                 "five five_ok five_tv five_contrast five_common five_whole",
                 "skew skew_ok skew_tv skew_contrast skew_common skew_whole"):
        print(keys)
        for arm in ARMS:
            x=data[arm]
            print(arm,*[("%.6f"%x[k].mean()) if k in x else "-" for k in keys.split()])
    for arm,b in data.items():
        print(arm,"n high",int((b["five_ok"]>.9).sum()),"n low",int((b["five_ok"]<.55).sum()))
    for field,arm in (("five","sum"),("five","true"),("skew","sum"),("skew","pairs"),
                      ("five","raw"),("old2","pairs")):
        print("pointwise",field,arm,end=" ")
        contrast(data[arm][field]-a[field],1)
if __name__=="__main__":
    report(sys.argv[1])
