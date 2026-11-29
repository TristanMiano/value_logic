"""Withdraw two exercise rights and choose which of three to retain."""

import argparse
import json
from pathlib import Path

import atlas
import numpy as np
import option_mechanism as mech
import option_units as op
import torch


def amount(q, w, b, a):
    return np.maximum(0.,q@w+b)@a


def evaluate(w,b,a,seed):
    rng = np.random.default_rng(143761)
    z = rng.uniform(-1.,1.,(32768,8))
    train = rng.uniform(-1.,1.,z.shape)
    vals = np.maximum(0.,z@op.NORM.T)
    train_values = np.maximum(0.,train@op.NORM.T)
    angles,groups = mech.select(w,b,.93,.15)
    u = z@w+b
    h = np.maximum(0.,u)
    total = h@a
    raw = np.zeros_like(vals)
    fixed = raw.copy()
    random = raw.copy()
    legal = raw.copy()
    flipped = np.zeros(len(a),dtype=bool)
    for i,js in enumerate(groups):
        raw[:,i] = h[:,js]@a[js]
        s = np.sign(angles[i,js])
        fixed[:,i] = np.maximum(0.,u[:,js]*s)@a[js]
        equivalent = rng.choice(len(a),len(js),replace=False)
        random[:,i] = h[:,equivalent]@a[equivalent]
        flipped[js[s<0]] = True
        disabled = z.copy()
        disabled[:,i+3] = disabled[:,i]
        legal[:,i] = total - amount(disabled,w,b,a)
    # An equivalent economic orientation plus one always-on gate on the cube.
    correction_w = w[:,flipped]@a[flipped]
    correction_b = b[flipped]@a[flipped]
    floor = abs(correction_w).sum()+abs(correction_b)
    signs = np.where(flipped,-1,1)
    rewritten = np.maximum(0.,u*signs)@a + np.maximum(0.,z@correction_w+correction_b+floor)-floor
    err = abs(rewritten-total).max()
    assert err < 2e-11
    order = np.argsort(amount(train,w,b,a))
    bins = np.array_split(order,128)
    thresholds = np.array([max(amount(train[ids],w,b,a)) for ids in bins[:-1]])
    fitted = np.array([np.mean(train_values[ids],axis=0) for ids in bins])[np.searchsorted(thresholds,total)]
    deriv = -((u>0)*a)@w[3:6].T/.35
    naive = rng.random(vals.shape)
    best = vals.max(1)
    metrics = {}
    for name,scores in (("original_groups",raw),("oriented_groups",fixed),("random_groups",random),
                        ("four_legal_passes",legal),("fitted_scalar",fitted),("random",naive),
                        ("learned_signs",(deriv>.5)+1e-6*naive),("exact_signs",(vals>0)+1e-6*naive)):
        chosen = scores.argmax(1)
        loss = best-vals[np.arange(len(z)),chosen]
        metrics[name] = dict(regret=float(loss.mean()),correct=float(np.mean(loss<1e-9)),
                             component_rmse=float(np.mean((scores-vals)**2)**.5) if name in
                             ("original_groups","oriented_groups","four_legal_passes","fitted_scalar") else None)
    return dict(seed=seed,flipped_units=int(flipped.sum()),identity_error=err,methods=metrics)


def main():
    pr = argparse.ArgumentParser(description=__doc__)
    pr.add_argument("--cache",type=Path,required=True)
    pr.add_argument("--output",type=Path,default=Path("option_rights.json"))
    args = pr.parse_args()
    result = []
    for seed in atlas.SEEDS:
        for training in op.TARGETS:
            model = atlas.make_model((24,),seed,inputs=8,outputs=1)
            model.load_state_dict(torch.load(args.cache/f"option-separate-shallow-{seed}-{training}.pt",
                                             weights_only=True))
            (w,b),(a,_) = atlas.affines(model)
            result.append(dict(training=training,**evaluate(op.ROT@w,b,a[:,0],seed)))
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
