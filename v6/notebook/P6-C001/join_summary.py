"""Primary and follow-up contrasts using the run as unit."""
from cross_summary import csv,sys,np,contrast
from joins import NAMES

def data(path):
    rows=list(csv.DictReader(open(path)))
    assert len(rows)==64*len(NAMES)
    out={}
    for name in NAMES:
        group=[r for r in rows if r["name"]==name]
        assert [int(r["seed"]) for r in group]==list(range(173301,173365))
        out[name]={k:np.array([float(r[k]) for r in group]) for k in group[0]
                   if k not in ("seed","name") and group[0][k]!=""}
        assert all(np.isfinite(z).all() for z in out[name].values())
    return out

def report(d):
    for name,other in (("buy_edge","buy_center"),("direct_center","direct_edge")):
        a=d[name]
        b=d[other]
        for label,diff in [("native",a["pair2"]-b["pair2"]),
                           ("both",a["b_both_all"]-a["out_full2"]),
                           ("money",a["w_native"]-a["w_both"]),
                           ("precision",a["w_coarse"]-a["w_right"])]:
            print(name,label,end=" ")
            contrast(diff,8)
    for group in ("pair1 first2 pair2 pair3 yes2 no2 law2 strict2 swap2",
                  "allowed2 blocked2 spill2 loss2 base2 input_full2 out_full2",
                  "b_left b_right b_both b_both_all b_external b_prices b_oracle",
                  "w_native w_left w_right w_both w_coarse w_fixed w_replace w_external w_simple",
                  "w_always w_never w_rmse w_lookup w_logrmse w_native_miss w_both_miss"):
        print(group)
        for name,a in d.items():
            if group.split()[0] not in a:
                continue
            print(name,*["%.5f"%a[k].mean() for k in group.split()])
    for name in ("buy_edge","direct_center"):
        a=d[name]
        print(name,"left vs right",end=" ")
        contrast(a["b_right"]-a["b_left"],1)
        print(name,"fraction of runs with >=.9 total",*[(k,int((a[k]>=.9).sum()))
                         for k in ("pair2","strict2","b_both","b_both_all")])

if __name__=="__main__":
    report(data(sys.argv[1]))
