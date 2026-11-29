"""Semantic leakage and chart-aware replacements in learned monetary judgments."""

import argparse
import json
from pathlib import Path

import atlas
from hidden_returns import ValueNet, mixed, parts, sample
import numpy as np
import torch
import value_interchange as swap


def differential(net, base, donor, depth):
    h = swap.features(net, base, depth)
    return [swap.features(net, mixed(base, donor, k), depth)-h for k in range(2)]


def oblique_head(a, w):
    # For row activations, T=a u^T; then T w=a and T^2=T.
    if np.linalg.norm(a) < 1e-10:
        return np.zeros((len(a), len(a)))
    constraint = np.vstack((w, a))
    u = np.linalg.lstsq(constraint, [1., 1.], rcond=1e-10)[0]
    if np.max(abs(constraint@u - 1)) > 1e-6:
        raise ValueError("Requested oblique functional is collinear with the head at a different scale.")
    return np.outer(a, u)


def discover(net, x, z, depth):
    dx, dc = differential(net, x, z, depth)
    cov = (dx.T@dx+dc.T@dc) / len(x)
    eig, vec = np.linalg.eigh(cov)
    active = eig > 1e-9*eig[-1]
    white = vec[:, active] / eig[active]**.5
    unwhite = (vec[:, active]*eig[active]**.5).T
    whitened = dx @ white
    vals, axes = np.linalg.eigh(whitened.T@whitened / len(x))
    occupied = axes[:, vals > .5]
    methods = {"whitened_physical": white@occupied@occupied.T@unwhite,
               "orthogonal_physical": swap.physical_projection(net,x,z,depth)}
    ranks = dict(combined=int(active.sum()), physical=int((vals>.5).sum()),
                 mixed_axes=int(np.sum((vals>.05)&(vals<.95))))
    if depth == 2:
        w = net.out.weight.numpy().flatten().astype(float)
        # Both sign directions enforce exact centering without monetary labels.
        h = np.vstack((dc, -dc, dx, -dx))
        t = np.r_[np.zeros(2*len(dc)), dx@w, -dx@w]
        methods["orthogonal_leakage"] = swap.head_projection(h,w,t,h@w-t)
        a = np.linalg.lstsq(h,t,rcond=1e-6)[0]
        methods["oblique_leakage"] = oblique_head(a, w)
        _, group = swap.coordinate_groups(h,w,t,h@w-t)
        methods["coordinate_leakage"] = group
        hx = swap.features(net,x,2)
        phi = parts(x)
        target = (phi[:, 2] + hx@w-phi[:, 3])/2
        external = np.linalg.lstsq(hx-hx.mean(axis=0),target-target.mean(),rcond=1e-6)[0]
        methods["oblique_labeled"] = oblique_head(external,w)
        methods["orthogonal_labeled"] = swap.head_projection(hx,w,*phi[:, 2:].T)
    return methods, ranks


def empirical_bound(net, T, test, k):
    # Evaluate every cell of a finite product law, including off-diagonal legal combinations.
    h = swap.features(net,test,2)
    w = net.out.weight.numpy().flatten().astype(float)
    f = (h@(T@w)).reshape(k,k)
    g = (h@(w-T@w)).reshape(k,k)
    phi = parts(test)[:, 2:].reshape(k,k,2)
    total_error = f+g-phi.sum(axis=2)
    total_error -= total_error.mean()
    leak = f.var(axis=1).mean()+g.var(axis=0).mean()
    main = total_error.mean(axis=1).var()+total_error.mean(axis=0).var()
    achieved = ((f-phi[:,:,0]).var()+(g-phi[:,:,1]).var())**.5
    bound = ((main**.5+leak**.5)**2+leak)**.5
    assert achieved <= bound+1e-8
    return dict(observed_error=achieved, leakage_rms=leak**.5,
                aggregate_error_sd=total_error.std(), guaranteed_upper=bound)


def inverse_charts(net, x):
    h = swap.features(net,x,1)
    if net.separate:
        W = np.zeros((64, 6))
        W[:32, :3] = net.first[0].weight.numpy()
        W[32:, 3:] = net.first[1].weight.numpy()
        b = np.r_[net.first[0].bias.numpy(), net.first[1].bias.numpy()]
    else:
        W, b = net.first.weight.numpy().astype(float), net.first.bias.numpy().astype(float)
    recovered, ranks, cond = [], [], []
    for row in h:
        active = row > 1e-6
        arr = W[active]
        value, _, rank, singular = np.linalg.lstsq(arr,row[active]-b[active],rcond=1e-8)
        recovered.append(value)
        ranks.append(rank)
        cond.append(singular[0]/singular[-1] if rank==6 else np.inf)
    return np.array(recovered), np.array(ranks), np.array(cond)


def chart_test(net, x, z):
    xx, rx, cx = inverse_charts(net,x)
    zz, rz, cz = inverse_charts(net,z)
    valid = (rx==6)&(rz==6)
    errors = []
    for role in range(2):
        legal = swap.features(net,mixed(x,z,role),1)
        reencoded = swap.features(net,mixed(xx,zz,role),1)
        actual = swap.continuation(net,legal,1)
        patched = swap.continuation(net,reencoded,1)
        shift = parts(z)[:,role+2]-parts(x)[:,role+2]
        base = swap.continuation(net,swap.features(net,x,1),1)
        errors.append(dict(max_hidden_error=float(np.max(abs(reencoded[valid]-legal[valid]))),
                           max_verdict_error=float(np.max(abs(actual[valid]-patched[valid]))),
                           economic_delta_rmse=swap.rmse(patched[valid]-base[valid]-shift[valid])))
    return dict(pairs=len(x), full_rank_pairs=int(valid.sum()),
                max_input_error=float(np.max(abs(xx[valid]-x[valid]))),
                condition95=float(np.quantile(np.r_[cx[valid],cz[valid]],.95)), roles=errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("interchange_geometry.json"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    fit, fz = (sample(8192,s)[0] for s in (319871,647318))
    x, z = (sample(4096,s)[0] for s in (41580,96051))
    k = 64
    grid = np.column_stack((np.repeat(x[:k,:3],k,axis=0),np.tile(z[:k,3:],(k,1))))
    rows = []
    with torch.no_grad():
        for seed in atlas.SEEDS:
            for kind, condition in (("ordinary","realized"),("ordinary","mean"),("separate","realized"),
                                    ("ordinary","initial")):
                net = ValueNet(seed,kind=="separate")
                net.load_state_dict(torch.load(args.cache/f"value-{kind}-{condition}-{seed}.pt",weights_only=True))
                row = dict(seed=seed,architecture=kind,training=condition,depths={},
                           chart=chart_test(net,x[:1024],z[:1024]))
                for depth in (1,2):
                    methods, ranks = discover(net,fit,fz,depth)
                    data = swap.role_network(net,x,z,depth)
                    result = {}
                    for label,T in methods.items():
                        assert np.max(abs(T@T-T)) < 2e-5
                        result[label] = dict(norm=float(np.linalg.norm(T,ord=2)), rank=int(round(np.trace(T))),
                                             roles=swap.diagnostic(net,data,x,z,T,depth))
                        if depth==2:
                            result[label]["certificate"] = empirical_bound(net,T,grid,k)
                    row["depths"][depth] = dict(span=ranks,methods=result)
                rows.append(row)
    args.output.write_text(json.dumps(dict(grid_side=k,rows=rows),separators=(",",":"))+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
