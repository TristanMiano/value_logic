"""The contemporaneous act of updating, one's old number, and other people's evidence."""
import numpy as np
import pandas as pd

from later_forecasts import COSTS, make_panel, question_dates, votes


def include_crowd(d):
    group = d.groupby(["year","ifp_id"]).late
    count = group.transform("size")
    assert (count>1).all()
    out = d.copy()
    out["crowd"] = (group.transform("sum")-out.late)/(count-1)
    return out


def factors(data):
    q,p,r,g = data.late, data.early, data.posted.astype(int), data.crowd
    one = np.ones(len(data))
    return {
        "late calibrated":[one,q],
        "old number":[one,q,p-q],
        "posted":[one,q,r,q*r],
        "both":[one,q,r,q*r,p-q],
        "crowd calibrated":[one,g],
        "crowd and personal":[one,g,q,r,q*r],
    }


def predict(train,test):
    weight = 1/np.sqrt(train.groupby("ifp_id").y.transform("size").to_numpy())
    X,Z = factors(train),factors(test)
    out = test[["ifp_id","year","posted","y"]].rename(columns={"posted":"posted_status"}).copy()
    for name, cols in X.items():
        theta = np.linalg.lstsq(np.column_stack(cols)*weight[:,None],train.y*weight,rcond=None)[0]
        out[name] = np.clip(np.column_stack(Z[name])@theta,0,1)
    out["raw late"] = test.late
    out["raw crowd"] = test.crowd
    return out


def summarize(label,data):
    models = [c for c in data if c not in ("ifp_id","year","posted_status","y")]
    for desc,d in [("all",data),("revised",data[data.posted_status])]:
        s = pd.DataFrame(index=d.index)
        for name in models:
            s[name] = (d.y-d[name])**2
        q = s.groupby(d.ifp_id).mean()
        print(label,desc,"Brier",q.mean().round(6).to_dict())
        for a,b in [("late calibrated","posted"),("posted","both"),
                    ("posted","crowd and personal"),("crowd calibrated","crowd and personal")]:
            diff = (q[a]-q[b]).to_numpy()
            rng = np.random.default_rng(52774)
            boot = diff[rng.integers(len(q),size=(4000,len(q)))].mean(axis=1)
            print(a,"minus",b,round(diff.mean(),6),np.quantile(boot,[.025,.975]).round(6))
        for c in COSTS:
            net = {name:round(((d.y-c)*(d[name]>=c)).groupby(d.ifp_id).mean().mean(),5)
                   for name in ("raw late","posted","both","raw crowd","crowd calibrated","crowd and personal")}
            print("price",c,net)


def main():
    dates = question_dates()
    panel = include_crowd(pd.concat([make_panel(votes(y),dates,y) for y in (1,2)],ignore_index=True))
    order = panel[["ifp_id","date_start"]].drop_duplicates().sort_values(["date_start","ifp_id"])
    which = panel.ifp_id.map(dict(zip(order.ifp_id,np.arange(len(order))%5)))
    summarize("held-out questions",pd.concat([predict(panel[which!=j],panel[which==j]) for j in range(5)]))
    transferred = []
    first = panel[panel.year==1]
    for day,future in panel[panel.year==2].groupby("date_start"):
        seen = first[(first.date_closed<day)&~first.ifp_id.isin(future.ifp_id)]
        if seen.ifp_id.nunique()>=3:
            transferred.append(predict(seen,future))
    summarize("new tournament year",pd.concat(transferred))


if __name__ == "__main__":
    main()
