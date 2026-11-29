"""Two fixed decision dates in the Good Judgment Project's first two survey years."""
from io import BytesIO
from pathlib import Path
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "P4-R3-C001"))
from source_cache import read_source

SOURCES = {
    "items.csv": (2917330,"1f64e5483741e656ddc667b310799e9aec8a8c5dbb7e12f9af5c5a60fd146286"),
    "year1.tab": (2917351,"a070cc0e87eda8aba63058669308b41022b38f4030e421ee34173528cbb9e2b2"),
    "year2.tab": (2917352,"00b7556e82a80c130d187daea77aa7e1ef56e21a5b34075205c5610161157363"),
}
KEY = ["ifp_id","user_id"]
MODELS = ("early","late","calibrated","combined")
COSTS = (.25,.50,.75)


def source(name):
    i,digest = SOURCES[name]
    return BytesIO(read_source("w4_gjp_"+name,"https://dataverse.harvard.edu/api/access/datafile/"+str(i),digest))


def question_dates():
    cols = ["ifp_id","q_type","n_opts","q_status","date_start","date_suspend","date_closed","outcome"]
    q = pd.read_csv(source("items.csv"),usecols=cols,encoding="latin-1")
    q = q[(q.q_type==0)&(q.n_opts==2)&(q.q_status=="closed")&q.outcome.isin(["a","b"])].copy()
    for key in ("date_start","date_suspend","date_closed"):
        q[key] = pd.to_datetime(q[key],format="mixed",errors="coerce")
    q["end"] = q[["date_suspend","date_closed"]].min(axis=1,skipna=False)
    q["y"] = (q.outcome=="a").astype(int)
    assert q.ifp_id.is_unique
    return q.set_index("ifp_id")


def votes(year):
    cols = ["ifp_id","user_id","forecast_id","fcast_type","answer_option","value","timestamp"]
    f = pd.read_csv(source(f"year{year}.tab"),sep="\t",usecols=cols)
    f = f[(f.answer_option=="a") & f.fcast_type.isin([0,1,2,4]) & f.value.between(0,1)].copy()
    f["timestamp"] = pd.to_datetime(f.timestamp,format="mixed",errors="coerce")
    return f


def make_panel(f,q,year,allow_previous=True,first=7,last=21):
    q = q.copy()
    q["early_cut"] = q.date_start+pd.Timedelta(days=first)
    q["late_cut"] = q.date_start+pd.Timedelta(days=last)
    q = q[q.end>=q.late_cut]
    g = f.merge(q[["date_start","early_cut","late_cut","date_closed","y"]],on="ifp_id")
    begin = g.date_start-pd.Timedelta(days=int(allow_previous))
    g = g[(g.timestamp >= begin) & (g.timestamp < g.late_cut)].sort_values(
        KEY+["timestamp","forecast_id"],kind="stable")
    early = g[g.timestamp<g.early_cut].drop_duplicates(KEY,keep="last").set_index(KEY)
    late = g.drop_duplicates(KEY,keep="last").set_index(KEY)
    withdrawn = len(early[early.fcast_type==4])
    x = early[early.fcast_type!=4][["value","timestamp","forecast_id"]].rename(
        columns={"value":"early","timestamp":"early_date","forecast_id":"old_id"}).join(
            late[["value","timestamp","forecast_id","fcast_type","date_start","date_closed","y"]])
    withdrawn += int((x.fcast_type==4).sum())
    x = x[x.fcast_type!=4].rename(columns={"value":"late"})
    x["year"] = year
    x["posted"] = (x.old_id!=x.forecast_id)
    x["changed"] = abs(x.early-x.late)>1e-12
    assert (x.timestamp>=x.early_date).all() and (x.posted|~x.changed).all()
    print("year, landmarks, allow pre-opening, eligible questions, people-question pairs, posted, changed, latest early forecast predates start, withdrew",
          year,(first,last),allow_previous,x.index.get_level_values(0).nunique(),len(x),x.posted.sum(),
          x.changed.sum(),(x.early_date<x.date_start).sum(),withdrawn)
    return x.reset_index()


def design(x, combine):
    columns = [np.ones(len(x)),x.late]
    if combine:
        columns.append(x.early-x.late)
    return np.column_stack(columns)


def fit(train, test):
    if train.ifp_id.nunique()<3:
        raise ValueError("too few distinct resolved training questions")
    weights = 1/np.sqrt(train.groupby("ifp_id").y.transform("size").to_numpy())
    out = test.copy()
    coeff = []
    for name,combine in [("calibrated",False),("combined",True)]:
        d = design(train,combine)
        beta = np.linalg.lstsq(d*weights[:,None],train.y*weights,rcond=None)[0]
        out[name] = np.clip(design(out,combine)@beta,0,1)
        coeff.append(beta)
    return out,coeff


def cross_fit(panel):
    order = panel[["ifp_id","date_start"]].drop_duplicates().sort_values(["date_start","ifp_id"])
    assert order.ifp_id.is_unique
    folds = dict(zip(order.ifp_id,np.arange(len(order))%5))
    which = panel.ifp_id.map(folds)
    return pd.concat([fit(panel[which!=k],panel[which==k])[0] for k in range(5)],ignore_index=True)


def transfer(panel):
    train = panel[panel.year==1]
    test = panel[panel.year==2]
    groups = []
    history = []
    for start,g in test.groupby("date_start"):
        seen = train[(train.date_closed<start)&~train.ifp_id.isin(g.ifp_id)]
        if seen.ifp_id.nunique()<3:
            continue
        result,coeff = fit(seen,g)
        groups.append(result)
        history.append((seen.ifp_id.nunique(),coeff[1][-1]))
    consumed = pd.concat(groups,ignore_index=True)
    print("year-2 issuance groups, training questions range, old-minus-new coefficient range, tasks covered",
          len(history),np.min(history,axis=0),np.max(history,axis=0),consumed.ifp_id.nunique(),test.ifp_id.nunique())
    return consumed


def run_scores(x):
    out = x[["ifp_id","posted","changed"]].copy()
    for name in MODELS:
        v = x[name].to_numpy()
        out[name+"_brier"] = (x.y-v)**2
        for c in COSTS:
            out[name+f"_{c}"] = (v>=c)*(x.y-c)
    return out


def report(label,x,verbose=True):
    s = run_scores(x)
    rng = np.random.default_rng(411727)
    for tag,rows in (("all",s),("posted",s[s.posted]),("changed",s[s.changed])):
        if not verbose and tag!="all":
            continue
        q = rows.groupby("ifp_id").mean()
        scores = q[[m+"_brier" for m in MODELS]]
        gain = scores.calibrated_brier-scores.combined_brier
        raw = scores.early_brier-scores.late_brier
        def interval(seq):
            seq = seq.to_numpy()
            means = seq[rng.integers(len(seq),size=(4000,len(seq)))].mean(axis=1)
            return np.round(np.quantile(means,[.025,.975]),6)
        print(label,tag,len(rows),len(q),"Brier (old,new,calibrated,combined)",scores.mean().round(6).tolist(),
              "old-new CI",interval(raw),"old receipt gain CI",interval(gain))
        if verbose:
            for c in COSTS:
                print(c,"net",q[[m+f"_{c}" for m in MODELS]].mean().round(6).tolist())


def main():
    q = question_dates()
    files = {y:votes(y) for y in (1,2)}
    for allow in (True,False):
        panel = pd.concat([make_panel(f,q,y,allow) for y,f in files.items()],ignore_index=True)
        report("held-out questions",cross_fit(panel),allow)
        report("new tournament year",transfer(panel),allow)


if __name__ == "__main__":
    main()
