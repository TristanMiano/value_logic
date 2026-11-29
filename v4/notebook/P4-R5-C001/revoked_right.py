"""Audit nine existing head contributions as contingent prices after a named right is revoked."""

import argparse
from functools import cache
from itertools import permutations
import json
from pathlib import Path

import atlas
import numpy as np
import option_units as op
import torch


ORDERS=list(permutations(range(3)))
TAGS=("shapley","loss_and_shared",*("order_"+"".join(map(str,a)) for a in ORDERS))


def hidden(layers,z):
    x=z@op.ROT
    for w,b in layers[:-1]:
        x=np.maximum(x@w+b,0)
    return x


def panels(layers,z):
    h=hidden(layers,z)
    w,b=layers[-1]
    cash=(h@w+b).ravel()
    s=np.maximum(0,z@op.NORM.T)
    quotes=[]
    physical=[]
    for mask in range(8):
        state=z.copy()
        available=[j for j in range(3) if mask & (1<<j)]
        for i in set(range(3))-set(available):
            state[:,i+3]=state[:,i]
        quotes.append((hidden(layers,state)@w+b).ravel())
        physical.append(.2+(s[:,available].max(1) if available else np.zeros(len(s))))
    return h,w.ravel(),float(b[0]),cash,s,np.array(quotes).T,np.array(physical).T


def roles(q):
    serial={}
    for order in ORDERS:
        data=np.empty((len(q),3))
        mask=0
        for i in order:
            nxt=mask|(1<<i)
            data[:,i]=q[:,nxt]-(q[:,mask] if mask else .2)
            mask=nxt
        serial["order_"+"".join(map(str,order))]=data
    loss=q[:,[7]]-q[:,[6,5,3]]
    shared=q[:,7]-.2-loss.sum(1)
    return dict(shapley=np.mean(list(serial.values()),axis=0),
                loss_and_shared=np.c_[loss,shared],**serial)


@cache
def all_groups(width,roles):
    n=roles**width
    count=np.arange(n)
    groups=np.zeros((n,roles),dtype=np.int32)
    for j in range(width):
        groups[np.arange(n),count%roles]+=1<<j
        count//=roles
    mask=((np.arange(1<<width)[:,None]>>np.arange(width))&1).astype(float)
    return groups,mask


def fit_roles(h,w,b,targets):
    roles=targets.shape[1]
    groups,mask=all_groups(len(w),roles)
    hx=h-h.mean(0)
    y=targets-targets.mean(0)
    cov=hx.T@hx/len(h)
    cross=hx.T@y/len(h)
    var=(y**2).mean(0)
    weights=mask*w
    mse=(np.einsum("ij,jk,ik->i",weights,cov,weights)[:,None]-2*weights@cross+var)
    idx=np.argmin(sum(mse[groups[:,j],j] for j in range(roles)))
    partition=weights[groups[idx]].T
    linear=np.linalg.lstsq(hx,y,rcond=1e-6)[0]
    linear+=(w-linear.sum(1))[:,None]/roles
    out={}
    for name,A in (("native",partition),("distributed",linear)):
        delta=targets.mean(0)-h.mean(0)@A
        delta+=(b-.2-delta.sum())/roles
        assert np.max(abs(A.sum(1)-w))<1e-8 and abs(delta.sum()-(b-.2))<1e-8
        out[name]=(A,delta)
    training_error=float(np.mean((h@partition+out["native"][1]-targets)**2)**.5)
    return out,training_error


def compare(gross,estimate):
    return float(np.mean((gross-estimate)**2)**.5)


def scalar_regression(train_value,targets,test_value,masks=None,query_masks=None):
    if masks is None:
        masks=np.zeros(len(train_value),int)
        query_masks=np.zeros(len(test_value),int)
    out=np.zeros((len(test_value),targets.shape[1]))
    for key in np.unique(masks):
        ids=np.flatnonzero(masks==key)
        chosen=query_masks==key
        ordered=ids[np.argsort(train_value[ids])]
        bins=np.array_split(ordered,min(48,len(ids)))
        cuts=[train_value[a[-1]] for a in bins[:-1]]
        out[chosen]=np.array([targets[a].mean(0) for a in bins])[np.searchsorted(cuts,test_value[chosen])]
    return out


def examine(layers,train,test,competitor):
    h,w,b,cash,s,q,p=panels(layers,train)
    ht,_,_,ct,st,qt,pt=panels(layers,test)
    hc,_,_,_,_,_,pc=panels(layers,competitor)
    train_roles,true_roles=roles(q),roles(pt)
    score={}
    fits={}
    errors={}
    test_scores={}
    for tag in TAGS:
        design,err=fit_roles(h,w,b,train_roles[tag])
        errors[tag]=err
        fits[tag]=design
        test_scores[tag]={}
        for key,(A,d) in design.items():
            recovered=ht@A+d
            assert np.max(abs(recovered.sum(1)+.2-ct))<1e-8
            test_scores[tag][key]=compare(true_roles[tag],recovered)
    best=min([tag for tag in TAGS if tag.startswith("order")],key=errors.get)
    change=roles(pc)["loss_and_shared"][:,0]-true_roles["loss_and_shared"][:,0]
    role0={k:compare(change,(hc-ht)@A[:,0]) for k,(A,d) in fits["loss_and_shared"].items()}
    # Revoke the old winner, identified before physical access ends.
    winner=st.argmax(1)
    winner_tr=s.argmax(1)
    ix=np.arange(len(st))
    backup=pt[ix,7^np.left_shift(1,winner)]-.2
    loss=fits["loss_and_shared"]
    estimates={key:ct-.2-(ht@A+d)[ix,winner] for key,(A,d) in loss.items()}
    estimated_backup=q[np.arange(len(q)),7^np.left_shift(1,winner_tr)]-.2
    estimates.update(legal=qt[ix,7^np.left_shift(1,winner)]-.2,old_total=ct-.2,
                     scalar_calibrated=scalar_regression(cash,estimated_backup[:,None],ct,winner_tr,winner)[:,0])
    # Each public winner selects one fitting chart. The old physical total
    # also has an analytic best backup estimate under this market's i.i.d. law.
    chart_native=np.zeros(len(test))
    chart_linear=np.zeros(len(test))
    masks=all_groups(len(w),3)[1]*w
    for i in range(3):
        rows=winner_tr==i
        check=winner==i
        hz=h[rows]
        yz=estimated_backup[rows]
        hz0=hz-hz.mean(0)
        yz0=yz-yz.mean()
        gram=hz0.T@hz0/len(hz0)
        obj=np.einsum("ij,jk,ik->i",masks,gram,masks)-2*masks@(hz0.T@yz0/len(hz0))
        a=masks[obj.argmin()]
        chart_native[check]=(ht[check]-hz.mean(0))@a+yz.mean()
        linear=np.linalg.lstsq(hz0,yz0,rcond=1e-6)[0]
        chart_linear[check]=(ht[check]-hz.mean(0))@linear+yz.mean()
    m=st.max(1)
    size=.7
    cdf=1-(size-m)**2/(2*size**2)
    integral=m+((size-m)**3-size**3)/(3*size**2)-((size-m)**5-size**5)/(20*size**4)
    estimates.update(winner_chart_native=chart_native,winner_chart_linear=chart_linear,
                     true_scalar_bayes=m-integral/cdf**2)
    score["backup"]={key:dict(rmse=compare(backup,np.clip(a,0,.7)),
                              fee_regret=compare(backup,np.clip(a,0,.7))**2/1.4) for key,a in estimates.items()}
    # These labels are single-option critic prices on legal calibration inputs.
    standalone=q[:,[1,2,4]]-.2
    inputs=np.c_[h,np.ones(len(h))]
    linear=np.linalg.lstsq(inputs,standalone,rcond=1e-6)[0]
    physical_fit=np.linalg.lstsq(inputs,s,rcond=1e-6)[0]
    state_features=np.c_[train,np.ones(len(train))]
    state_fit=np.linalg.lstsq(state_features,s,rcond=1e-6)[0]
    predictions={"hidden_standalone":np.c_[ht,np.ones(len(ht))]@linear,
                 "hidden_with_component_labels":np.c_[ht,np.ones(len(ht))]@physical_fit,
                 "raw_linear_with_component_labels":np.c_[test,np.ones(len(test))]@state_fit,
                 "scalar_and_old_winner":scalar_regression(cash,standalone,ct,winner_tr,winner),
                 "legal_singletons":qt[:,[1,2,4]]-.2,
                 "physical":st.copy()}
    source_loss=(ht@loss["native"][0]+loss["native"][1])[:,:3]
    predictions["old_native_removal_losses"]=source_loss.copy()
    score["next_right"]={}
    for name,v in predictions.items():
        v[ix,winner]=-np.inf
        picked=v.argmax(1)
        regret=backup-st[ix,picked]
        score["next_right"][name]=dict(mean_regret=float(regret.mean()),correct=float((regret<1e-8).mean()),
                                        correct_positive=float((regret[backup>1e-8]<1e-8).mean()))
    score.update(best_serial=best,allocations={k:test_scores[k] for k in ("shapley","loss_and_shared",best)},
                 native_indices=np.argmax(abs(loss["native"][0]),axis=1).tolist(),
                 competitor_only_loss_error=role0,competitor_only_loss_scale=float(np.mean(change**2)**.5))
    return score


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("revoked_right.json"))
    args=ap.parse_args()
    train=op.table(8192,94623,"exclusive")[0]
    test=op.table(16384,14273,"exclusive")[0]
    competitor=op.table(len(test),52983,"exclusive")[0]
    competitor[:,[0,3,6,7]]=test[:,[0,3,6,7]]
    out=[]
    for seed in atlas.SEEDS:
        for condition in op.TARGETS:
            net=atlas.make_model(op.ARCHS["deep"],seed,inputs=8,outputs=1)
            net.load_state_dict(torch.load(args.cache/f"option-exclusive-deep-{seed}-{condition}.pt",weights_only=True))
            out.append(dict(seed=seed,condition=condition,**examine(atlas.affines(net),train,test,competitor)))
    args.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
