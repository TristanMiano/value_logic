"""Choose an earlier real digit to label for a successor on a fresh packet."""

import argparse
import json
from pathlib import Path
from tempfile import gettempdir

import atlas
from handwriting import source
import numpy as np
from scipy.special import expit,logit
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
import torch


PERM = np.array([0,1,5,3,4,2,9,7,8,6])
PRICES = (.01,.03,.08)


def tables(path):
    (x,y),(z,l) = source(path)
    base,meta = train_test_split(np.arange(len(y)),train_size=.60,stratify=y,random_state=23091)
    cal,rest = train_test_split(meta,train_size=.35,stratify=y[meta],random_state=85409)
    fit,val = train_test_split(rest,train_size=.69,stratify=y[rest],random_state=48739)
    svc=SVC(C=10,gamma="scale",probability=True,random_state=73937)
    svc.fit(x[base].reshape(len(base),-1),y[base])
    def make(img,label):
        raw=img.reshape(len(img),-1)
        rot=img[:,::-1,::-1].reshape(len(img),-1)
        pred=np.stack((svc.predict_proba(raw),svc.predict_proba(rot)),axis=1)
        return dict(raw=np.stack((raw,rot),axis=1),p=pred,label=label)
    return [make(x[i],y[i]) for i in (cal,fit,val)]+[make(z,l)]


def orientation(tabs):
    def inputs(t):
        x,p=t["raw"],t["p"]
        return np.stack([np.c_[x[:,a],p[:,a],p[:,1-a]] for a in range(2)],axis=1)
    train=inputs(tabs[0]).reshape(-1,84)
    y=np.tile([0,1],len(tabs[0]["label"]))
    choices=[LogisticRegression(max_iter=1200,C=1.,random_state=6301),
             RandomForestClassifier(n_estimators=180,min_samples_leaf=3,n_jobs=1,random_state=6299)]
    result=[]
    for alg in choices:
        alg.fit(train,y)
        scores=[logit(np.clip(alg.predict_proba(inputs(t).reshape(-1,84))[:,1],.002,.998)).reshape(-1,2)
                for t in tabs]
        result.append(scores)
    err=[-np.mean(np.log(np.clip(np.column_stack((1-expit(s[2][:,0]),expit(s[2][:,1]))),1e-12,1))) for s in result]
    selected=int(np.argmin(err))
    return result[selected],dict(models=("logistic","forest"),validation_logloss=err,selected=selected)


def marketplace(t,signal,kind):
    base=t["p"]
    n=len(base)
    if kind=="rotation":
        hypotheses=np.stack((base,base[:,::-1]),axis=1)
        labels=np.tile(t["label"][:,None],(1,2))
    else:
        predict=np.stack((base[:,0],base[:,0,PERM]),axis=1)
        hypotheses=np.stack((predict,predict),axis=1)
        labels=np.column_stack((t["label"],PERM[t["label"]]))
        signal=np.zeros_like(signal)
    # Use a public likelihood floor before ever looking at a future label.
    likelihood=.99*hypotheses+.001
    best=hypotheses.argmax(-1)
    correct=best==labels[:,:,None]
    return dict(n=n,likelihood=likelihood,label=labels,correct=correct,signal=signal)


def packets(t,size,seed):
    rng=np.random.default_rng(seed)
    # Distinct image IDs within a packet prevent direct copying of purchased labels.
    ids=np.array([rng.choice(t["n"],12,replace=False) for _ in range(size)])
    return dict(old=ids[:,:4],new=ids[:,4:],hidden=rng.integers(0,2,size),reroll=rng.random(size),
                other=rng.integers(0,2,size),log_arm=rng.integers(0,5,size),random=rng.integers(0,4,size))


def price_table(t):
    observed=t["correct"].mean(0)
    same=(observed[0,0]+observed[1,1])/2
    wrong=(observed[0,1]+observed[1,0])/2
    return np.array([[same,wrong],[wrong,same]])


def choose_temperature(t,pkt):
    h=pkt["hidden"]
    signal=t["signal"][pkt["old"],h[:,None]].sum(1)
    vals=(.15,.25,.40,.60,.80,1.,1.4,2.)
    loss=[np.logaddexp(0,-(2*h-1)*s*signal).mean() for s in vals]
    return float(vals[np.argmin(loss)])


def assess(t,pkt,M,temp,renew=0.):
    h=pkt["hidden"]
    follow=np.where(pkt["reroll"]<renew,pkt["other"],h)
    ids=pkt["old"]
    prior=expit(temp*t["signal"][ids,h[:,None]].sum(1))
    q=np.column_stack((1-prior,prior))
    L=t["likelihood"][ids,h[:,None]]
    # Joint distribution of convention and a possible professional label.
    joint=q[:,None,:,None]*L
    effective=(1-renew)*M+renew*M.mean(0)
    before=q@effective
    stop=before.argmax(1)
    posterior_scores=np.einsum("nqhy,ha->nqya",joint,effective)
    voi=posterior_scores.max(3).sum(2)-before.max(1)[:,None]
    reported=t["label"][ids,h[:,None]]
    ix=np.arange(len(h))[:,None]
    slots=np.arange(4)
    next_reader=posterior_scores[ix,slots,reported].argmax(2)
    potential=t["correct"][pkt["new"],follow[:,None]].mean(1)
    after=potential[ix,next_reader]
    current=joint.sum(2)
    first_order=1-current.max(2)
    totalvar=abs(L[:,:,0]-L[:,:,1]).sum(2)/2
    # Functional disagreement and the two competing readings are visible; the
    # learned critic does not receive the computed value of information.
    shared=np.broadcast_to(prior[:,None,None],(len(h),4,1))
    feat=np.concatenate((shared,L.reshape(len(h),4,20),first_order[:,:,None],totalvar[:,:,None],
                         np.maximum(0,(1-2*abs(prior-.5)))[:,None,None]*totalvar[:,:,None]),axis=2)
    stop_feature=np.zeros((len(h),1,feat.shape[-1]))
    stop_feature[:,:,0]=prior[:,None]
    allfeat=np.concatenate((stop_feature,feat),axis=1)
    feature=np.concatenate((allfeat,np.broadcast_to(np.array([0,1,1,1,1])[None,:,None],
                                                   (len(h),5,1))),axis=2)
    pre_acc=potential[np.arange(len(h)),stop]
    outcomes=np.c_[pre_acc,after]
    oracle=potential[np.arange(len(h)),follow]
    # An alternative successor may inspect its entire unlabeled future batch.
    future_prior=(1-renew)*prior+renew/2
    adaptive=expit(logit(np.clip(future_prior,1e-15,1-1e-15))+temp*t["signal"][pkt["new"],follow[:,None]].sum(1))
    flexible=potential[np.arange(len(h)),(adaptive>.5).astype(int)]
    return dict(feature=feature,outcomes=outcomes,voi=voi,first=first_order,tv=totalvar,oracle=oracle,
                flexible=flexible,prior=prior,mode_accuracy=float(np.mean((prior>.5)==h)))


def fit_critic(train,pkt,seed):
    torch.set_num_threads(1)
    arm=pkt["log_arm"]
    idx=np.arange(len(arm))
    raw=train["feature"][idx,arm]

    scale=StandardScaler().fit(raw)
    x=atlas.tensor(scale.transform(raw))
    model=atlas.make_model((32,32),seed,inputs=x.shape[1],outputs=1)
    atlas.fit(model,x,atlas.tensor(train["outcomes"][idx,arm,None]),seed,steps=2500)
    return model,scale


def learn(train,pkt,test,seed):
    model,scale=fit_critic(train,pkt,seed)
    with torch.no_grad():
        score=model(atlas.tensor(scale.transform(test["feature"].reshape(-1,test["feature"].shape[-1])))).numpy().reshape(-1,5)
    return score[:,1:]-score[:,:1]


def measured(data,pkt,proposals,fee):
    ix=np.arange(len(pkt["hidden"]))
    r=data["outcomes"]
    ans={}
    for name,adv in proposals.items():
        q=adv.argmax(1)
        buy=adv[ix,q]>fee
        result=r[ix,np.where(buy,1+q,0)]-fee*buy
        ans[name]=dict(net=float(result.mean()),buy=float(buy.mean()),gain_over_stop=float((result-r[:,0]).mean()))
    for name,row in (("stop",r[:,0]),("random_always",r[ix,1+pkt["random"]]-fee),
                     ("current_uncertainty_always",r[ix,1+data["first"].argmax(1)]-fee),
                     ("always_best_model_query",r[ix,1+data["voi"].argmax(1)]-fee),
                     ("clairvoyant_mode",data["oracle"]),("future_batch_unlabeled",data["flexible"])):
        ans[name]=dict(net=float(row.mean()),gain_over_stop=float((row-r[:,0]).mean()))
    return ans


def integrated(data,pkt,proposals,width=.10):
    """Integrate the actual paid receipt over an independent uniform price."""
    ix=np.arange(len(pkt["hidden"]))
    r=data["outcomes"]
    ans={}
    for name,adv in proposals.items():
        choice=adv.argmax(1)
        rate=np.clip(adv[ix,choice]/width,0,1)
        gross=rate*(r[ix,choice+1]-r[:,0])
        spend=width*rate**2/2
        ans[name]=dict(net=float(np.mean(r[:,0]+gross-spend)),buy=float(rate.mean()),
                       expected_spend=float(spend.mean()))
    return ans


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data",type=Path,default=Path(gettempdir())/"value_logic_w5_optdigits.zip")
    ap.add_argument("--output",type=Path,default=Path("inherited_digits.json"))
    args=ap.parse_args()
    tabs=tables(args.data)
    sig,orient=orientation(tabs)
    res={}
    for kind in ("rotation","codebook"):
        cal,tr,va,te=[marketplace(t,s,kind) for t,s in zip(tabs,sig)]
        train=packets(tr,49152,19633)
        valid=packets(va,6000,85729)
        test=packets(te,16000,93669)
        temp=choose_temperature(va,valid)
        M=price_table(cal)
        train_data=assess(tr,train,M,temp)
        stable=assess(te,test,M,temp)
        pred=[learn(train_data,train,stable,seed) for seed in atlas.SEEDS]
        out=[]
        spread=[]
        for renew in (0.,.5,1.):
            d=stable if renew==0 else assess(te,test,M,temp,renew)
            prior=d["prior"]
            # With symmetric conditional payoffs, inquiry can never be worth
            # more than resolving the mode perfectly. Disagreement offers a cheap proxy.
            ceiling=((1-renew)*min(M[0,0]-M[0,1],1.)*np.minimum(prior,1-prior))[:,None]
            proposals=dict(bayes=d["voi"],disagreement=d["tv"]*ceiling,
                           **{f"learned_{s}":(1-renew)*p for s,p in zip(atlas.SEEDS,pred)})
            for seed,p in zip(atlas.SEEDS,pred):
                proposals[f"bounded_learned_{seed}"]=np.minimum((1-renew)*p,ceiling)
            spread.append(dict(renew=renew, methods=integrated(d,test,proposals)))
            for fee in PRICES:
                out.append(dict(renew=renew,fee=fee,methods=measured(d,test,proposals,fee)))
        res[kind]=dict(orientation_temperature=temp,mode_accuracy=stable["mode_accuracy"],conditional_payoffs=M.tolist(),
                       cases=16000,uniform_price_zero_to_point_one=spread,mean_max_voi=float(stable["voi"].max(1).mean()),rows=out)
    info=dict(split={"reader_fit":2293,"calibration":len(tabs[0]["label"]),"logged_image_pool":len(tabs[1]["label"]),
                     "validation_images":len(tabs[2]["label"]),"test_images":len(tabs[3]["label"])},
              orientation_fit=orient,markets=res)
    args.output.write_text(json.dumps(info,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
