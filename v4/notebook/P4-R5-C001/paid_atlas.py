"""Choose paid physical trajectories to certify survival offers for a later observer."""

import argparse
import json
from pathlib import Path

import atlas
import cart_critic as cc
from control_critic import ridge_fit
import numpy as np
import physical_atlas as physical
from sklearn.ensemble import ExtraTreesRegressor
import torch


DEADLINES=physical.HORIZONS
STEPS=DEADLINES-1
BUDGETS=(160,600,1600)
WINDOW=17


def tables(tariff):
    yes,no=np.indices((WINDOW+2,WINDOW+2))
    lo=yes/WINDOW
    hi=1-no/WINDOW
    width=np.maximum(0.,hi-lo)
    if tariff=="uniform":
        return width**2/8
    fee=float(tariff)
    risk=np.maximum(fee-lo,0)*np.maximum(hi-fee,0)/np.maximum(width,1e-30)
    return np.where(width>0,risk,0.)


def window_sum(values):
    return np.array([np.convolve(v,np.ones(WINDOW,dtype=int),"valid") for v in values])


def incidence(values):
    return np.array([np.convolve(v,np.ones(WINDOW),"full") for v in values])


def test_population(net,data,x):
    tr,va=np.arange(1024),np.arange(1024,1536)
    yi=(data["length"][:,None]>=DEADLINES)
    trained=[(w.astype(float),b.astype(float)) for w,b in net]
    random=atlas.affines(atlas.make_model((120,84),91891,inputs=4,outputs=202))
    forest=ExtraTreesRegressor(n_estimators=160,min_samples_leaf=2,random_state=44077,n_jobs=1)
    forest.fit(data["state"][tr],yi[tr].astype(float))
    estimates={"forest":forest.predict(x),
               "prior":np.broadcast_to(yi[tr].mean(0),(len(x),3))}
    for name,layers in (("hidden",trained),("random_hidden",random)):
        features=physical.hidden(layers,data["state"])
        w,b=ridge_fit(features,yi.astype(float),tr,va)
        estimates[name]=physical.hidden(layers,x)@w+b
    return {name:np.minimum.accumulate(np.clip(a,.01,.99),axis=1).reshape(48,257,3)
            for name,a in estimates.items()}


def score(yes,no,truth,tariff):
    lo=yes/WINDOW
    hi=1-no/WINDOW
    width=np.maximum(0.,hi-lo)
    assert np.all(lo<=truth+1e-12) and np.all(hi+1e-12>=truth)
    if tariff=="uniform":
        bound=width**2/8
        experienced=(truth-(lo+hi)/2)**2/2
    else:
        fee=float(tariff)
        deploy=np.clip((hi-fee)/np.maximum(width,1e-30),0,1)
        deploy=np.where(width<1e-12,lo>=fee,deploy)
        bound=np.maximum(fee-lo,0)*np.maximum(hi-fee,0)/np.maximum(width,1e-30)
        experienced=np.maximum(truth-fee,0)*(1-deploy)+np.maximum(fee-truth,0)*deploy
    assert (experienced<=bound+1e-10).all()
    return dict(guaranteed=float(np.mean(bound)),experienced=float(experienced.mean()),
                exact_fraction=float((width<1e-12).mean()),mean_width=float(width.mean()),
                by_horizon=[float(x) for x in bound.mean(1)])


def local_estimates(prior,known_yes,known_no):
    kernel=np.maximum(0,1-np.abs(np.arange(-16,17))/17)
    success=np.array([np.convolve(v,kernel,"same") for v in known_yes])
    known=np.array([np.convolve(v,kernel,"same") for v in known_yes|known_no])
    posterior=(3*prior+success)/(3+known)
    return np.minimum.accumulate(np.clip(posterior,.005,.995),axis=0)


def next_test(stage,prefix,pred,yes,no,tbl,ky,kn,name):
    positive=incidence(tbl[yes,no]-tbl[yes+1,no])
    negative=incidence(tbl[yes,no]-tbl[yes,no+1])
    if name.endswith("_neighbors"):
        pred=local_estimates(pred,ky,kn)
    survive=pred/np.vstack((np.ones(pred.shape[1]),pred[:-1]))
    neg_all=negative[::-1].cumsum(0)[::-1]
    benefit=survive*positive+(1-survive)*neg_all
    effort=STEPS[:,None]-prefix
    # Fixed upper cost avoids spending a held-out trajectory length before its audit.
    score=benefit/np.maximum(effort,1)
    score=np.where(stage==np.arange(len(STEPS))[:,None],score,-np.inf)
    return np.unravel_index(np.argmax(score),score.shape)


def run_line(length,capped,est,method,tariff,seed):
    n=len(length)
    order=np.random.default_rng(seed).permutation(n)
    prefix=np.zeros(n,int)
    dead=np.zeros(n,bool)
    stage=np.zeros(n,int)
    true=window_sum(length[None,:]>=DEADLINES[:,None])/WINDOW
    tbl=tables(tariff)
    paid=0
    results=[]
    pending=None
    distinct=set()
    for target in BUDGETS:
        while paid<target and np.any(stage<3):
            ky=prefix>=STEPS[:,None]
            kn=dead & (length<DEADLINES[:,None])
            ky &= ~kn
            yes,no=window_sum(ky),window_sum(kn)
            if pending is None:
                if method=="full_random":
                    idx=next(i for i in order if stage[i]<3)
                    h=2
                elif method=="breadth":
                    first=min(stage)
                    idx=next(i for i in order if stage[i]==first)
                    h=first
                else:
                    h,idx=next_test(stage,prefix,est,yes,no,tbl,ky,kn,method)
                pending=(h,idx)
            h,idx=pending
            until=min(STEPS[h],length[idx])
            gain=min(until-prefix[idx],target-paid)
            assert gain>0
            prefix[idx]+=gain
            paid+=gain
            distinct.add(idx)
            if prefix[idx]==length[idx] and not capped[idx]:
                dead[idx]=True
                stage[idx]=3
            else:
                stage[idx]=np.searchsorted(STEPS,prefix[idx],side="right")
            if prefix[idx]==until:
                pending=None
        ky=prefix>=STEPS[:,None]
        kn=dead & (length<DEADLINES[:,None])
        ky &= ~kn
        row=score(window_sum(ky),window_sum(kn),true,tariff)
        row.update(steps=paid,visited=len(distinct))
        results.append(row)
    return results


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("paid_atlas.json"))
    args=ap.parse_args()
    torch.set_num_threads(1)
    net,_=cc.load(args.cache)
    base,x=physical.make_lines()
    length,capped=cc.rollout(net,x,60)
    recorded=np.load(args.cache/"cart_atlas_lines.npz")["labels"]
    assert np.array_equal(length[:,None]>=DEADLINES,recorded)
    estimates=test_population(net,np.load(args.cache/"cart_paths.npz"),x)
    length,capped=length.reshape(48,257),capped.reshape(48,257)
    rows={}
    for tariff in ("uniform",".8"):
        rows[tariff]={}
        for method in ("full_random","breadth","prior","prior_neighbors","random_hidden","hidden","hidden_neighbors","forest"):
            series=[]
            source=method.split("_neighbors")[0]
            if source not in estimates:
                source="prior"
            for i in range(len(base)):
                series.append(run_line(length[i],capped[i],estimates[source][i].T,method,tariff,41491+i))
            mean=[]
            for j in range(len(BUDGETS)):
                mean.append({k:np.mean([case[j][k] for case in series],axis=0).tolist()
                             for k in series[0][j]})
            rows[tariff][method]=dict(mean=mean,final_line_bounds=[a[-1]["guaranteed"] for a in series])
    args.output.write_text(json.dumps(dict(budgets=BUDGETS,window=WINDOW,lines=48,results=rows),indent=2)+"\n",
                           encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
