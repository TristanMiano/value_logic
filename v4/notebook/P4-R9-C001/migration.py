"""Paired choice windows on Chimento et al.'s v2 archived puzzle-box solves.

Install rdata==1.0.0 and pandas, then pass the original immigration_solves.rda.
The input is verified against the published download used for this analysis.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import warnings

import pandas as pd


DIGEST = "8d6d929d0d0568e40009f543280d303943ffe26806561b3aca2bdd9591b97b9b"


def load(path):
    import rdata
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Expected the v2.0 archive file with Edmond ID 261614")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        frame = rdata.read_rda(path)["df_solves"]
    assert len(frame) == 200129
    assert (frame.post_immigration == (frame.exp_day_post_immigration >= 0)).all()
    assert (frame.res_solve == (frame.Event.astype(str) == frame.resident_side.astype(str))).all()
    return frame


def unique(part, field):
    values = part[field].unique()
    assert len(values) == 1, field
    return values[0]


def paired(frame, days=14):
    rows = []
    migrants = frame[(frame.immigrant == "Immigrant") & (frame.tutor == 0)]
    for _, bird in migrants.groupby("ID", observed=True):
        bird = bird.sort_values("full_timestamp")
        assert not bird.full_timestamp.duplicated().any()
        before = bird[~bird.post_immigration]
        after = bird[bird.post_immigration & (bird.exp_day_post_immigration < days)]
        if before.empty or after.empty:
            continue
        old, new = (unique(p,"resident_side") for p in (before, after))
        assert old != new
        assert unique(before,"condition_payoff") == unique(after,"condition_payoff")
        source, dest = (int(unique(p,"population")) for p in (before, after))
        physical_change = unique(before,"resident_color") != unique(after,"resident_color")
        source_label, dest_label = (str(unique(p,"condition_environment"))[0] for p in (before, after))
        env = "A" if physical_change else "S"
        p = str(unique(after,"condition_payoff"))[0]
        take = before.tail(10)
        prior = (take.Event == old).mean()
        row = dict(pair=tuple(sorted((source,dest))), dest=dest, payoff=p, env=dest_label,
                   physical=env, crossed=dest_label!=source_label, early_n=len(after),
                   pre_n=len(before), lifetime=len(bird), old_majority=prior, local_side=new)
        for key, window in (("early",after.iloc[:10]), ("late",after.iloc[40:50]),
                            ("days7",after[after.exp_day_post_immigration.between(7,13)].iloc[:10]),
                            ("days10",after[after.exp_day_post_immigration.between(10,13)].iloc[:10]),
                            ("all",after)):
            if key != "all" and len(window)!=10:
                continue
            dest_share = (window.Event == new).mean()
            row[key] = dest_share
            row[key+"_personal"] = (1-dest_share if prior > .5 else dest_share if prior < .5 else .5)
        rows.append(row)
    return pd.DataFrame(rows)


def advice(migrants):
    """Follow-up: hold out both endpoint aviaries when learning which tutor to use."""
    subset=migrants[(migrants.pre_n>=10) & migrants.early.notna() & migrants.late.notna()]
    for key in ("early","late","days7","days10"):
        cohort=subset.dropna(subset=[key])
        print("forecast",key,"n",len(cohort))
        out=[]
        for bird in cohort.itertuples():
            # Two routes share aviary 14. Exclude all birds exposed to either test aviary.
            training=cohort[cohort.pair.map(lambda p: not set(p).intersection(bird.pair))]
            peers=training[training.payoff==bird.payoff]
            rate=peers[key].mean() if len(peers) else training[key].mean()
            pred=(1 if rate>.5 else 0 if rate<.5 else .5)
            y=getattr(bird,key)
            out.append((bird.payoff,1-y,y,pred*y+(1-pred)*(1-y),getattr(bird,key+"_personal")))
        results=pd.DataFrame(out,columns=["payoff","source","dest","learned","personal"])
        print(results.groupby("payoff").agg(n=("dest","size"),dest=("dest","mean"),
                                              learned=("learned","mean")).round(4).to_string())
        print(" all",results.drop(columns="payoff").mean().round(4).to_dict())
    common=subset.dropna(subset=["days10"])
    print("fixed late-calendar cohort",len(common))
    print(common.groupby("payoff")[["early","late","days10"]].mean().round(4).to_string())


def resident_table(frame, dests, days):
    rows = []
    base = frame[(frame.immigrant == "Resident") & (frame.tutor == 0)
                 & frame.post_immigration & (frame.exp_day_post_immigration < days)
                 & frame.population.isin(dests)]
    for _, bird in base.groupby("ID", observed=True):
        bird = bird.sort_values("full_timestamp")
        if len(bird) < 50:
            continue
        rows.append(dict(payoff=str(unique(bird,"condition_payoff"))[0],
                         env=str(unique(bird,"condition_environment"))[0],
                         early=bird.res_solve.iloc[:10].mean(), late=bird.res_solve.iloc[40:50].mean()))
    return pd.DataFrame(rows)


def describe(frame, days):
    m = paired(frame, days)
    experienced = m[m.pre_n>=10]
    early = experienced.dropna(subset=["early"])
    late = early.dropna(subset=["late"])
    print("Horizon days", days, "post-recorded", len(m), "10 prior", len(experienced),
          "paired early",len(early),"paired late",len(late), "exchange pairs", late.pair.nunique())
    print("All archive migrants with a destination solve, no requirement on source solves")
    for key,g in m.groupby(["payoff","env"]):
        print(key,len(g),round(g["all"].mean(),4),
              round((g["all"]*g.early_n).sum()/g.early_n.sum(),4))
    print("Five lifetime solves, as in the authors' Fig. 3 script")
    print(m[m.lifetime>=5].groupby(["payoff","env"])["all"].agg(["size","mean"]).round(4).to_string())
    print("Complete early/late windows, stratified by destination code")
    for key,g in early.groupby(["payoff","env"]):
        z = g.dropna(subset=["late"])
        print(key, "n early paired",len(g),len(z),"exchange pairs",z.pair.nunique(),
              "early full, paired early, paired late",
              *(round(a,4) for a in (g.early.mean(),z.early.mean(),z.late.mean())))
    for label,group in (("early",early),("late",late)):
        g = group.copy()
        g["src_seed"] = 1-g[label]
        g["personal"] = g[label+"_personal"]
        g["dst_seed"] = g[label]
        cols = ["src_seed","personal","dst_seed"]
        print(label,"source majority disagrees/ties",int((g.old_majority<=.5).sum()),
              "accuracy",g[cols].mean().round(4).to_dict(),
              "by pair",g.groupby("pair")[cols].mean().mean().round(4).to_dict())
    print("Resident reference (late-complete non-tutor solvers in same destinations)")
    res = resident_table(frame,set(late.dest),days)
    print(res.groupby(["payoff","env"]).agg(n=("early","size"),early=("early","mean"),
                                              late=("late","mean")).round(4).to_string())
    print("Cross-condition records",m[m.crossed][["pair","env","physical","pre_n","early_n"]].to_string(index=False))
    print("Sensitivity, paired means grouped by actual door-color change")
    print(late.groupby(["payoff","physical"])[["early","late"]].mean().round(4).to_string())
    print("Sensitivity excluding exchanges crossing environment labels")
    print(late[~late.crossed].groupby(["payoff","env"])[["early","late"]].mean().round(4).to_string())
    print("Leave-one-exchange-pair-out range of asymmetric minus symmetric payoff (late)")
    gaps=[]
    for pair in late.pair.unique():
        z = late[late.pair.map(lambda x: x!=pair)].groupby("payoff").late.mean()
        gaps.append(z["A"]-z["S"])
    print(round(min(gaps),4),round(max(gaps),4))
    return m


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rda",type=Path)
    args = parser.parse_args()
    frame = load(args.rda)
    primary=describe(frame,14)
    advice(primary)
    describe(frame,100)


if __name__ == "__main__":
    main()
