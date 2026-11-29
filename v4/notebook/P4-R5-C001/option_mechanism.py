"""Trace native shallow units on a physically grounded three-option market."""

import argparse
import json
from pathlib import Path

import atlas
import numpy as np
import option_units as op
import torch


def rms(x):
    return float(np.mean(x*x)**.5)


def select(phys,bias,cosine,offset):
    norm = np.linalg.norm(phys,axis=0)
    align = (op.NORM@phys)/(np.linalg.norm(op.NORM,axis=1)[:,None]*norm)
    nearest = np.argmax(abs(align),axis=0)
    match = (abs(align[nearest,np.arange(len(nearest))])>=cosine)&(abs(bias)/norm<=offset)
    return align,[np.flatnonzero(match&(nearest==i)) for i in range(3)]


def moments(phys,bias,head,market,rng,cosine=.93,offset=.15):
    base = rng.uniform(-1,1,(4096,8))
    donor = rng.uniform(-1,1,base.shape)
    signs,groups = select(phys,bias,cosine,offset)
    zb,zd = base@phys+bias,donor@phys+bias
    hb,hd = np.maximum(0.,zb),np.maximum(0.,zd)
    true_b = op.economic(base,market)[-1]
    rows = []
    for i,js in enumerate(groups):
        middle = base.copy()
        middle[:,[i,i+3]] = donor[:,[i,i+3]]
        mh = np.maximum(0.,middle@phys+bias)
        nuisance = donor.copy()
        nuisance[:,[i,i+3]] = base[:,[i,i+3]]
        nh = np.maximum(0.,nuisance@phys+bias)
        true = op.economic(middle,market)[-1]-true_b
        physical = (mh-hb)@head
        change = (hd[:,js]-hb[:,js])@head[js]
        pure_change = (mh[:,js]-hb[:,js])@head[js]
        nuisance_change = (nh[:,js]-hb[:,js])@head[js]
        oriented = np.sign(signs[i,js])
        adjusted = (np.maximum(0.,zd[:,js]*oriented)-np.maximum(0.,zb[:,js]*oriented))@head[js]
        hidden_edits = mh-hb
        errors = -hidden_edits.copy()
        errors[:,js] += hd[:,js]-hb[:,js]
        random_loss = []
        for _ in range(20):
            use = rng.choice(len(head),len(js),replace=False)
            random_loss.append(rms((hd[:,use]-hb[:,use])@head[use]-true))
        weight = head[js]*np.linalg.norm(phys[:,js],axis=0)/np.linalg.norm(op.NORM[i])
        stand_alone = np.maximum(0.,donor@op.NORM[i])-np.maximum(0.,base@op.NORM[i])
        rows.append(dict(option=i,units=len(js),positively_oriented=int(sum(oriented>0)),
                         curvature_ratio=float(sum(weight)),positive_orientation_ratio=float(sum(weight[oriented>0])),
                         native_swap=rms(change-true),native_pure=rms(pure_change-true),
                         canonical_swap=rms(adjusted-true),canonical_standalone=rms(adjusted-stand_alone),
                         change_rms=rms(true),whole_legal_swap=rms(physical-true),
                         swap_vs_frozen=rms(change-physical),unrelated_leakage=rms(nuisance_change),
                         hidden_relative_error=float(np.linalg.norm(errors)/np.linalg.norm(hidden_edits)),
                         random_same_size=float(np.mean(random_loss))))
    return rows


def normals(phys,bias,head,market,rng):
    sample = rng.uniform(-.75,.75,(4096,8))
    rows = []
    for i,n in enumerate(op.NORM):
        n = n/np.linalg.norm(n)
        center = sample-(sample@n)[:,None]*n
        for radius in (.10,.25):
            plus,minus = center+radius*n,center-radius*n
            target = (op.economic(plus,market)[-1]+op.economic(minus,market)[-1]
                      -2*op.economic(center,market)[-1])
            def h(z):
                return np.maximum(0.,z@phys+bias)
            actual = (h(plus)+h(minus)-2*h(center))@head
            nominal = radius*np.linalg.norm(op.NORM[i])
            for label,group in (("full_kink",target>.999*nominal),("flat",target<1e-8)):
                if np.any(group):
                    rows.append(dict(option=i,radius=radius,region=label,n=int(group.sum()),
                                     mean_normalized=float(np.mean(actual[group])/nominal),
                                     curvature_mae=float(np.mean(abs(actual[group]-target[group]))/nominal),
                                     kink_fraction=float(np.mean(actual[group]>.5*nominal))))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("option_mechanism.json"))
    args = ap.parse_args()
    out = []
    for market in op.MARKETS:
        for seed in atlas.SEEDS:
            for training in op.TARGETS:
                model = atlas.make_model((24,),seed,inputs=8,outputs=1)
                model.load_state_dict(torch.load(args.cache/f"option-{market}-shallow-{seed}-{training}.pt",
                                                 weights_only=True))
                (w,b),(a,_) = atlas.affines(model)
                phys = op.ROT@w
                rows = []
                for cosine,offset in ((.85,.25),(.93,.15),(.98,.075)):
                    rows.append(dict(cosine=cosine,offset=offset,
                                     results=moments(phys,b,a[:,0],market,np.random.default_rng(68171),cosine,offset)))
                out.append(dict(market=market,seed=seed,training=training,groups=rows,
                                cross_sections=normals(phys,b,a[:,0],market,np.random.default_rng(67483))))
    args.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
