"""Human predictions of their own later wish to know, and the price of eliciting them."""
from io import BytesIO
from pathlib import Path
import sys

import numpy as np
import pandas as pd

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"P4-R3-C001"))
from source_cache import read_source

SOURCES={
    "1":("wh49e","8244a166c97d27884666a282e5b1ed9b83a029e2806c519522018144b2055e93"),
    "2":("pnmfd","d4223f597175f35c194215053afe723f936367c0e4231c4786d1eef0a1989790"),
}
CELLS=["Cost","Reward","Win"]
KEY=["Exp","subject ID",*CELLS]


def original(name):
    identifier,digest=SOURCES[name]
    data=read_source("w4_curiosity_"+name+".csv","https://osf.io/download/"+identifier+"/",digest)
    return pd.read_csv(BytesIO(data))


def paired_cells():
    data=original("1")
    data["condition"]=data.condition.str.lower()
    g=data.groupby(KEY+["condition"]).Response
    counts=g.size().unstack(fill_value=0)
    rates=g.mean().unstack()/100.
    keep=(counts.prediction==1)&(counts.reveal==1)
    assert (counts.prediction>1).sum()==138 and (counts.prediction==0).sum()==138
    pairs=rates[keep].reset_index()
    pairs["person"]=pairs.Exp.astype(str)+"-"+pairs["subject ID"].astype(str)
    rng=np.random.default_rng(17465)
    fold={}
    for _,part in pairs.groupby("Exp"):
        names=sorted(part.person.unique())
        for i,x in enumerate(rng.permutation(names)):
            fold[x]=i%4
    pairs["fold"]=pairs.person.map(fold)
    print("deposit sizes, usable pairs, people and pairs by experiment",len(data),len(pairs),
          pairs.groupby("Exp").person.agg(["nunique","size"]).to_dict())
    return pairs


def weighted_values(data,columns):
    return data.groupby("person")[columns].mean().mean()


def forecast(train,test,groups):
    base=train.groupby(groups)[["prediction","reveal"]].mean().rename(
        columns={"prediction":"mean_p","reveal":"mean_y"})
    fitted=train.join(base,on=groups)
    x=fitted.prediction-fitted.mean_p
    y=fitted.reveal-fitted.mean_y
    b=float(x@y/(x@x)) if x@x>0 else 0.
    held=test.join(base,on=groups).copy()
    assert held.mean_y.notna().all()
    held["external"]=held.mean_y
    held["personalized"]=(held.mean_y+b*(held.prediction-held.mean_p)).clip(0.,1.)
    return held


def scores(data):
    out=data.copy()
    for name in ("prediction","external","personalized"):
        f=out[name]
        out[name+"_mse"]=(f-out.reveal)**2
        out[name+"_value"]=out.reveal*f-f*f/2
        for price in (.25,.50,.75):
            out[f"{name}_{price}"]=(f>=price)*(out.reveal-price)
    return out


def fit_people(d):
    return scores(pd.concat([forecast(d[d.fold!=k],d[d.fold==k],["Exp",*CELLS]) for k in range(4)]))


def fit_experiments(d):
    return scores(pd.concat([forecast(d[d.Exp!=e],d[d.Exp==e],CELLS) for e in sorted(d.Exp.unique())]))


def boot_diff(scored,a,b):
    diffs=(scored.groupby(["Exp","person"])[a].mean()-scored.groupby(["Exp","person"])[b].mean())
    rng=np.random.default_rng(95427)
    totals=np.zeros(5000)
    for _,values in diffs.groupby(level=0):
        x=values.to_numpy()
        totals+=rng.choice(x,(5000,len(x))).sum(axis=1)
    return np.quantile(totals/len(diffs),[.025,.975])


def report(tag,data):
    cols=[x+"_"+suffix for x in ("prediction","external","personalized")
          for suffix in ("mse","value","0.25","0.5","0.75")]
    stats=weighted_values(data,cols).to_numpy().reshape(3,5)
    print(tag,"MSE, integrated return, returns at .25/.50/.75 for self, peers, calibrated",
          np.round(stats,5).tolist())
    print("calibrated minus self/peers integrated return intervals",
          boot_diff(data,"personalized_value","prediction_value"),
          boot_diff(data,"personalized_value","external_value"))


def experiment_one():
    all_pairs=paired_cells()
    own=all_pairs[(all_pairs.Exp<5)&(all_pairs.Cost<=10)]
    for cost in (0,10,20):
        d=all_pairs[(all_pairs.Exp<5)&(all_pairs.Cost==cost)]
        print("price, number of people, mean predicted and actual reveal",cost,d.person.nunique(),
              weighted_values(d,["prediction","reveal"]).to_numpy())
    person=fit_people(own)
    report("held-out people A-D",person)
    report("held-out experiments A-D",fit_experiments(own))
    report("clean files A and D",person[person.Exp.isin([1,4])])
    report("common low reward",person[person.Reward==50])
    report("similar other, E only",fit_people(all_pairs[(all_pairs.Exp==5)&(all_pairs.Cost<=10)]))


def empirical_extreme(y,a,upper):
    """E[Y 1_A] for the best or worst coupling with P(A)=a; fractional boundary mass."""
    vals=np.sort(y)
    if upper:
        vals=vals[::-1]
    mass=a*len(vals)
    k=int(np.floor(mass))
    tail=(mass-k)*vals[k] if k<len(vals) else 0.
    return (vals[:k].sum()+tail)/len(vals)


def experiment_two():
    d=original("2")
    d.columns=["f","y","group"]
    d[["f","y"]]/=100.
    yes=d[d.group==1].copy()
    no=d[d.group==2].copy()
    rng=np.random.default_rng(44398)
    for arm in (yes,no):
        arm["fold"]=rng.permutation(len(arm))%4
    chunks=[]
    for k in range(4):
        t,h=yes[yes.fold!=k],yes[yes.fold==k].copy()
        ctrl=no[no.fold!=k].y.mean()
        slope=np.cov(t.f,t.y,ddof=0)[0,1]/np.var(t.f)
        h["cal"]=(t.y.mean()+slope*(h.f-t.f.mean())).clip(0.,1.)
        h["base"]=t.y.mean()
        c=no[no.fold==k].copy()
        c["base"]=ctrl
        chunks.append((h,c))
    yes=pd.concat([a for a,_ in chunks]).sort_index()
    no=pd.concat([a for _,a in chunks]).sort_index()
    n1,n0=len(yes),len(no)
    yp,yn=yes.y.to_numpy(),no.y.to_numpy()
    gap=yp-yes.f.to_numpy()
    boot_gap=rng.choice(gap,(6000,n1)).mean(axis=1)
    boot_treat=rng.choice(yp,(6000,n1)).mean(axis=1)-rng.choice(yn,(6000,n0)).mean(axis=1)
    print("second study: predicted, actual when prompted, actual unprompted",
          yes.f.mean(),yp.mean(),yn.mean(),"paired and group-difference 95% intervals",
          np.quantile(boot_gap,[.025,.975]),np.quantile(boot_treat,[.025,.975]))
    for t in (.25,.50,.75):
        def earn(h,model):
            return ((h[model]>=t)*(h.y-t)).mean()
        actual_no=earn(no,"base")
        data_value=earn(yes,"cal")-earn(yes,"base")
        behavior=earn(yes,"base")-actual_no
        buy=(yes.f>=t).mean()
        low=empirical_extreme(yn,buy,False)-t*buy
        high=empirical_extreme(yn,buy,True)-t*buy
        print("price",t,"unprompted base, prompted base, raw personal, calibrated personal",
              actual_no,earn(yes,"base"),earn(yes,"f"),earn(yes,"cal"),
              "within-prompt information and change of regime",data_value,behavior,
              "share opened on raw forecast and possible unprompted transported return",buy,(low,high))


if __name__=="__main__":
    experiment_one()
    experiment_two()
