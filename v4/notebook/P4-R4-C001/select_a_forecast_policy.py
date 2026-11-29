"""Choose the consultation rule on other resolved questions before this question opens."""
import numpy as np
import pandas as pd

from buy_a_second_forecast import infer
from later_forecasts import make_panel, question_dates, votes
from revision_as_evidence import include_crowd

NAMES=("never","always","number","status","old too")


def by_question(data,fee):
    current=(data.free-data.y)**2
    gain=current-(data.paid-data.y)**2-fee
    use={"never":0.,"always":1.,**{k:(data[k]>fee).astype(float) for k in NAMES[2:]}}
    return pd.DataFrame({k:current-use[k]*gain for k in NAMES}).groupby(data.ifp_id).mean()


def validate(train):
    items=train[["date_start","ifp_id"]].drop_duplicates().sort_values(["date_start","ifp_id"])
    fold=train.ifp_id.map(dict(zip(items.ifp_id,np.arange(len(items))%5)))
    return pd.concat([infer(train[fold!=f],train[fold==f],True) for f in range(5)])


def choices(rows):
    best=rows.mean().idxmin()
    gap=rows.subtract(rows[best],axis=0)
    simpler=next(k for k in NAMES if gap[k].mean()<=gap[k].std(ddof=1)/np.sqrt(len(rows))+1e-12)
    return best,simpler


def main():
    dates=question_dates()
    panel=include_crowd(pd.concat([make_panel(votes(y),dates,y) for y in (1,2)],ignore_index=True))
    first=panel[panel.year==1]
    validation={}
    result={c:[] for c in (.02,.04,.08)}
    for day,future in panel[panel.year==2].groupby("date_start"):
        train=first[(first.date_closed<day)&~first.ifp_id.isin(future.ifp_id)]
        history=tuple(sorted(train.ifp_id.unique()))
        if len(history)<3:
            continue
        if history not in validation:
            validation[history]=validate(train)
        new=infer(train,future,True)
        for c,rows in result.items():
            chosen=choices(by_question(validation[history],c))
            scores=by_question(new,c)
            for label,k in zip(("minimum","one SE"),chosen):
                scores[label]=scores[k]
                scores[label+" pick"]=k
            rows.append(scores)
    print("distinct prospective histories",len(validation))
    for c,rows in result.items():
        out=pd.concat(rows)
        print(c,len(out),out[[*NAMES,"minimum","one SE"]].mean().round(7).to_dict())
        print(*[out[k+" pick"].value_counts().to_dict() for k in ("minimum","one SE")])


if __name__=="__main__":
    main()
