"""When should a successor actually buy the contemporaneous crowd's assessment?"""
import numpy as np
import pandas as pd

from later_forecasts import make_panel, question_dates, votes
from revision_as_evidence import include_crowd


def features(df, key):
    q = df.late.to_numpy()
    r = df.posted.to_numpy().astype(float)
    basic=[np.ones(len(df)),q,q*q]
    if key!="number":
        basic.extend([r,r*q,r*q*q])
    if key=="old too":
        basic.append((df.early-df.late).to_numpy())
    return np.column_stack(basic)


def calibrated(training,testing):
    weight=1/np.sqrt(training.groupby('ifp_id').y.transform('size').to_numpy())
    def covariates(data,paid):
        cols=[np.ones(len(data)),data.late]
        if paid:
            cols.append(data.crowd)
        return np.column_stack(cols)
    predictions=[]
    for paid in (False,True):
        beta=np.linalg.lstsq(weight[:,None]*covariates(training,paid),weight*training.y,rcond=None)[0]
        predictions.append(np.clip(covariates(testing,paid)@beta,0,1))
    return predictions


def infer(training,testing,adjust):
    w=1/np.sqrt(training.groupby("ifp_id").y.transform("size").to_numpy())
    gain=(training.late-training.y)**2-(training.crowd-training.y)**2
    out=testing.copy()
    if adjust:
        ordering=training[['date_start','ifp_id']].drop_duplicates().sort_values(['date_start','ifp_id'])
        fold=training.ifp_id.map(dict(zip(ordering.ifp_id,np.arange(len(ordering))%5)))
        for f in range(5):
            subset=training[fold==f]
            free,paid=calibrated(training[fold!=f],subset)
            gain.loc[fold==f]=(free-subset.y)**2-(paid-subset.y)**2
        out['free'],out['paid']=calibrated(training,testing)
    else:
        out['free'],out['paid']=out.late,out.crowd
    for name in ("number","status","old too"):
        beta=np.linalg.lstsq(w[:,None]*features(training,name),w*gain,rcond=None)[0]
        out[name]=features(testing,name)@beta
    return out


def matched(out, buy, cols):
    return (out.weight*buy).groupby([out[c] for c in cols]).transform("sum") / (
        out.weight.groupby([out[c] for c in cols]).transform("sum"))


def experiment(panel,adjust):
    print('calibrated inputs',adjust)
    first=panel[panel.year==1]
    held=[]
    for day,next_group in panel[panel.year==2].groupby("date_start"):
        seen=first[(first.date_closed<day)&~first.ifp_id.isin(next_group.ifp_id)]
        if seen.ifp_id.nunique()>=3:
            held.append(infer(seen,next_group,adjust))
    out=pd.concat(held).reset_index(drop=True)
    out["weight"]=1/out.groupby("ifp_id").y.transform("size")
    current=(out.free-out.y)**2
    gross=current-(out.paid-out.y)**2
    print("people-questions, questions, exact current probabilities",len(out),out.ifp_id.nunique(),out.late.nunique())
    for fee in (.02,.04,.08):
        use=(out.status>fee).astype(float)
        plans={name:(out[name]>fee).astype(float) for name in ("number","status","old too")}
        plans.update({"always":np.ones(len(out)),"never":np.zeros(len(out)),
                      "same number":matched(out,use,["late"]),"same question and number":matched(out,use,["ifp_id","late"])})
        costs={}
        for name,rule in plans.items():
            cost=(current-rule*(gross-fee)).groupby(out.ifp_id).mean()
            costs[name]=cost
            print(fee,name,"fraction purchased and loss plus fees",
                  round(np.average(rule,weights=out.weight),6),round(cost.mean(),7))
        assert np.max(np.abs(costs["status"]-costs["same question and number"]))<1e-11
        if fee==.04:
            for key in ("number","same number","always","old too"):
                d=(costs[key]-costs["status"]).to_numpy()
                rng=np.random.default_rng(70593)
                boot=d[rng.integers(len(d),size=(5000,len(d)))].mean(axis=1)
                print("paired gain status vs",key,d.mean(),np.quantile(boot,[.025,.975]))


if __name__=="__main__":
    dates=question_dates()
    panel=include_crowd(pd.concat([make_panel(votes(y),dates,y) for y in (1,2)],ignore_index=True))
    for adjust in (False,True):
        experiment(panel,adjust)
