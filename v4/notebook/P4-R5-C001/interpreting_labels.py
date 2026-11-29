"""Price and use a successor's label under a one-, two- or zero-bit receipt dictionary."""

import argparse
import json
from itertools import product
from pathlib import Path
from tempfile import gettempdir

import atlas
import inherited_digits as study
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
import torch


PAIRS=((2,5),(6,9))
KEYS=list(product((0,1),repeat=2))


def receipt_alphabets():
    codes=[]
    for key in KEYS:
        swap=np.arange(10)
        for flag,(a,b) in zip(key,PAIRS):
            if flag:
                swap[a],swap[b]=b,a
        codes.append(swap)
    return np.array(codes)


CODES=receipt_alphabets()


def views(table):
    original=table["likelihood"][:,0]
    local=np.stack([original[:,:,code] for code in CODES],axis=1)
    n=len(local)
    prior=np.full((n,4,1),.5)
    uncertainty=1-local.mean(2).max(-1,keepdims=True)
    tv=abs(local[:,:,0]-local[:,:,1]).sum(-1,keepdims=True)/2
    feat=np.concatenate((prior,local.reshape(n,4,20),uncertainty,tv,tv,np.ones((n,4,1))),axis=2)
    delta=np.stack([local[:,:,0,a]-local[:,:,0,b] for a,b in PAIRS],axis=2)
    np.testing.assert_allclose(abs(delta).sum(2),tv[:,:,0],rtol=1e-10,atol=1e-14)
    return feat,delta


def nonnegative_clamp(hidden,w,goal):
    """Closest nonnegative hidden state with the requested native affine price."""
    def quote(shift):
        return np.maximum(hidden+shift[:,:,None]*w,0)@w
    lo=np.full(goal.shape,-1.)
    hi=-lo
    for _ in range(16):
        if (quote(lo)<=goal+1e-12).all() and (quote(hi)>=goal-1e-12).all():
            break
        lo*=2
        hi*=2
    for _ in range(45):
        mid=(lo+hi)/2
        down=quote(mid)<goal
        lo=np.where(down,mid,lo)
        hi=np.where(down,hi,mid)
    out=np.maximum(hidden+((lo+hi)/2)[:,:,None]*w,0)
    np.testing.assert_allclose(out@w,goal,atol=5e-9)
    return out


def representations(net,scale,features,amount):
    n=len(features)
    with torch.no_grad():
        x=atlas.tensor(scale.transform(features.reshape(n*4,-1)))
        hidden=net[:-1](x).numpy().reshape(n,4,-1)
        scalar=net(x).numpy().reshape(n,4,1)
    # Repeating the same computed mean removes floating-point order as an incidental code.
    invariant=np.repeat(hidden.mean(1,keepdims=True),4,axis=1)
    w=net[-1].weight.detach().numpy().ravel().astype(float)
    hidden=hidden.astype(float)
    affine=hidden@w
    normal=w/(w@w)
    residual=hidden-affine[:,:,None]*normal
    clamped=hidden+(affine[:,0:1]-affine)[:,:,None]*normal
    np.testing.assert_allclose(clamped@w,np.broadcast_to(affine[:,0:1],affine.shape),atol=2e-10)
    positive=nonnegative_clamp(hidden,w,np.broadcast_to(affine[:,0:1],affine.shape))
    return dict(quote=amount[:,:1,None].repeat(4,axis=1),scalar=scalar,hidden=hidden,pooled_hidden=invariant,
                positive_clamp=positive,
                null_hidden=residual,clamped=clamped,
                **{f"price_step_{s}":s*np.round(scalar/s) for s in (.001,.01,.05,.1)})


def decode(train,test,target,private,seed):
    k=4 if private else 1
    feat=train[:,:k]
    lab=target[:,:k]
    shape=test.shape
    train_x=feat.reshape(-1,feat.shape[-1])
    train_y=lab.reshape(-1,2)
    test_x=test.reshape(-1,shape[-1])
    if shape[-1]==1:
        # A nonlinear amount-only reader can exploit real correlations in a common dictionary.
        decoder=RandomForestRegressor(n_estimators=64,min_samples_leaf=max(6,4*k),random_state=seed,n_jobs=1)
        prediction=decoder.fit(train_x,train_y).predict(test_x)
    else:
        scaler=StandardScaler().fit(train_x)
        decoder=Ridge(alpha=2.).fit(scaler.transform(train_x),train_y)
        prediction=decoder.predict(scaler.transform(test_x))
    return prediction.reshape(shape[0],shape[1],2)


def signed_roles(train,test,target):
    # Four public renamings separate invariant and pair-specific components.
    out=[]
    for j in range(2):
        char=1-2*np.array([g[j] for g in KEYS])
        tr=(train*char[None,:,None]).mean(1)
        te=(test*char[None,:,None]).mean(1)
        fit=Ridge(alpha=.02,fit_intercept=False).fit(tr,target[:,0,j])
        out.append(fit.predict(te)[:,None]*char[None,:])
    return np.stack(out,axis=2)


def market(t,pkt,delta,price,private,fee):
    ids=pkt["old"]
    mode=pkt["hidden"]
    rows=np.arange(len(ids))
    true_value=price*abs(delta[:,0]).sum(1)/2
    strength=abs(delta[:,0]).max(1) if private else abs(delta[:,0].sum(1))
    one_value=price*strength/2
    picks={}
    for name,value in (("full",true_value),("one",one_value)):
        which=value[ids].argmax(1)
        img=ids[rows,which]
        buys=value[img]>fee
        picks[name]=(img,buys)
    key=np.random.default_rng(14039).integers(4,size=len(rows)) if private else np.zeros(len(rows),int)
    old=t["label"]
    potentials=t["correct"][pkt["new"],mode[:,None]].mean(1)
    def evaluate(bits,choice):
        img,buy=picks[choice]
        label=CODES[key,old[img,mode]]
        reader=np.zeros(len(rows),int)
        for idx,(a,b) in enumerate(PAIRS):
            signal=bits[img,key,idx]>=0
            reader=np.where(label==a,~signal,np.where(label==b,signal,reader))
        reader=np.where(buy,reader,0)
        score=potentials[rows,reader]-fee*buy
        return dict(net=float(score.mean()),buy=float(buy.mean()),gain_above_stop=float((score-potentials[:,0]).mean()))
    d=dict(stop=float(potentials[:,0].mean()),paid_without_dictionary=float(np.mean(potentials[:,0]-fee*picks["full"][1])))
    one=np.repeat(delta.sum(2,keepdims=True),2,axis=2)
    d["one_bit"]=evaluate(one,"one")
    d["one_bit_full_prices"]=evaluate(one,"full")
    d["two_bits"]=evaluate(delta,"full")
    d["gross_one_vs_full"]=float(np.mean(one_value[ids].max(1))/np.mean(true_value[ids].max(1)))
    return d,evaluate


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data",type=Path,default=Path(gettempdir())/"value_logic_w5_optdigits.zip")
    ap.add_argument("--output",type=Path,default=Path("interpreting_labels.json"))
    args=ap.parse_args()
    torch.set_num_threads(1)
    tabs=study.tables(args.data)
    cal,train,valid,test=[study.marketplace(t,np.zeros((len(t["label"]),2)),"codebook") for t in tabs]
    M=study.price_table(cal)
    gap=M[0,0]-M[0,1]
    logged=study.packets(train,49152,19633)
    future=study.packets(test,16000,93669)
    data=study.assess(train,logged,M,0)
    fit_feat,fit_delta=views(train)
    check_feat,check_delta=views(test)
    np.testing.assert_allclose(fit_feat[logged["old"][:50,0],0],data["feature"][:50,1])
    result={}
    for private in (False,True):
        tag="local" if private else "shared"
        base,evaluate=market(test,future,check_delta,gap,private,.03)
        seeds=[]
        for seed in atlas.SEEDS:
            fit,scale=study.fit_critic(data,logged,seed)
            initial=atlas.make_model((32,32),seed,inputs=fit_feat.shape[2],outputs=1)
            def encode(net,f,d):
                return representations(net,scale,f,gap*abs(d).sum(2)/2)
            tr=encode(fit,fit_feat,fit_delta)
            te=encode(fit,check_feat,check_delta)
            tr["initial_hidden"]=encode(initial,fit_feat,fit_delta)["hidden"]
            te["initial_hidden"]=encode(initial,check_feat,check_delta)["hidden"]
            row=dict(seed=seed)
            dh=te["hidden"]-te["hidden"].mean(1,keepdims=True)
            ds=te["scalar"]-te["scalar"].mean(1,keepdims=True)
            w=fit[-1].weight.detach().numpy().ravel()
            magnitude=np.mean(np.sum(dh**2,axis=2))
            row["orbit"]=dict(cash_rms=float(np.mean(ds**2)**.5),hidden_squared=float(magnitude),
                              fraction_parallel=float(np.mean(ds**2)/((w@w)*magnitude)),
                              clamped_negative=float(np.mean(te["clamped"]< -1e-6)),
                              positive_change_rms=float(np.mean((te["positive_clamp"]-te["hidden"])**2)**.5))
            for name in tr:
                # The clamped intervention is read by a decoder fit only on lawful states.
                lawful=tr["hidden"] if name in ("clamped","positive_clamp") else tr[name]
                learned=decode(lawful,te[name],fit_delta,private,seed)
                row[name]=evaluate(learned,"full")
                row[name]["mean_squared_signed_weight_error"]=float(np.mean((learned[:,:4 if private else 1]-
                                                                            check_delta[:,:4 if private else 1])**2))
            if private:
                for name in ("hidden","initial_hidden"):
                    with_key=signed_roles(tr[name],te[name],fit_delta)
                    row[name+"_character"]=evaluate(with_key,"full")
                    canonical=decode(tr[name],te[name],fit_delta,False,seed)
                    row[name+"_shared_training"]=evaluate(canonical,"full")
            seeds.append(row)
        result[tag]=dict(reference=base,probes=seeds)
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
