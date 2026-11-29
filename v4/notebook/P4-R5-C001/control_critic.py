"""Report physical rewards, hidden probes and native interventions for a frozen critic."""

import argparse
import json
from pathlib import Path

import atlas
import frozen_boards as board
import mountain
import numpy as np
from value_interchange import coordinate_groups, head_projection


def cues(net, x, y):
    shape = net.features(x)[-1].shape[1]
    rng = np.random.default_rng(96171)
    random_h = net.obs(x).astype(float)
    for _ in range(2):
        random_h = np.tanh(random_h @ rng.normal(0, 1/np.sqrt(random_h.shape[1]), (random_h.shape[1], shape))
                           + rng.normal(0, .3, shape))
    critic = net.features(x)
    actor = net.features(x, "policy")
    return dict(raw=net.obs(x), policy_h1=actor[0], policy_h2=actor[1], critic_h1=critic[0],
                critic_h2=critic[1], untrained_h2=random_h, native_scalar=net.critic(x)[:, None],
                true_old_raw_net=y[:, :2].sum(axis=1, keepdims=True))


def ridge_fit(h, y, train, val):
    mean = h[train].mean(axis=0)
    scale = h[train].std(axis=0)
    scale[scale < 1e-9] = 1.
    z = (h-mean)/scale
    mu = y[train].mean(axis=0)
    gra = z[train].T@z[train]/len(train)
    val0, vec = np.linalg.eigh(gra)
    cross = vec.T@(z[train].T@(y[train]-mu))/len(train)
    weights = [vec@(cross/(val0[:, None]+a)) for a in (1e-9, 1e-7, 1e-5, .001, .01, .1, 1.)]
    scores = np.array([((z[val]@w+mu-y[val])**2).mean(axis=0) for w in weights])
    selected = scores.argmin(axis=0)
    w = np.column_stack([weights[j][:, k] for k, j in enumerate(selected)])/scale[:, None]
    return w, mu-mean@w


def r2(y, p):
    score = 1-np.mean((y-p)**2, axis=0)/np.maximum(y.var(axis=0), 1e-14)
    return [float(v) if var > 1e-12 else None for v, var in zip(score, y.var(axis=0))]


def one_cell(h, target, ids):
    _, indexes = board.single(h, target, ids)
    pred = np.zeros_like(target)
    for j, c in enumerate(indexes):
        w, b = ridge_fit(h[:, [c]], target[:, [j]], *ids[:2])
        pred[:, j] = (h[:, [c]] @ w + b)[:, 0]
    return indexes.tolist(), pred


def value_alias(x, y, test):
    # A pair of almost equal original net prices whose settlement components differ.
    observed = y[test, :2].sum(axis=1)
    order = np.argsort(observed)
    best = (0., 0, 0)
    for k, i in enumerate(order):
        stop = np.searchsorted(observed[order], observed[i]+.02, side="right")
        rival = order[k:stop]
        j = rival[np.abs(y[test[rival], 1]-y[test[i], 1]).argmax()]
        best = max(best, (abs(y[test[j], 1]-y[test[i], 1]), int(i), int(j)))
    keep = test[[best[1], best[2]]]
    return dict(old_net_difference=abs(observed[best[1]]-observed[best[2]]), energy_difference=best[0],
                states=x[keep].tolist(), raw_components=y[keep, :2].tolist())


def analyze(net, x, y, se, ids, kinds, stochastic):
    train, val, test = ids
    target = y[:, [0, 1, 2, 3, 6]]
    groups = {"field": test[kinds[test] == "field"], "occupied": test[kinds[test] == "occupied"]}
    field = groups["field"]
    groups["held_region"] = field[(x[field, 0] > 0) & (x[field, 1] < 0)]
    encodings = cues(net, x, y)
    out = dict(stochastic=stochastic, groups={}, probes={}, interventions={})
    for name, pick in groups.items():
        out["groups"][name] = dict(size=len(pick), mean=y[pick].mean(axis=0).tolist(),
            sd=y[pick].std(axis=0).tolist(), mc_se_mean=se[pick].mean(axis=0).tolist(),
            prize_energy_correlation=float(np.corrcoef(y[pick, 0], y[pick, 1])[0, 1]),
            native_rmse_normalized=board.rmse(net.critic(x[pick])-y[pick, 2:4].sum(axis=1)))
    for name, hidden in encodings.items():
        h = hidden.astype(float)
        w, b = ridge_fit(h, target, train, val)
        pred = h@w+b
        selected, single = one_cell(h, target, ids)
        out["probes"][name] = dict(selected=selected, groups={key:dict(
            R2=r2(target[p], pred[p]), single_R2=r2(target[p], single[p]),
            rmse=np.mean((pred[p]-target[p])**2, axis=0).astype(float).__pow__(.5).tolist())
            for key, p in groups.items()})
    h = encodings["critic_h2"].astype(float)
    w = net.params["value_net.weight"][0].astype(float)
    gross, cost = y[train, 2:4].T
    P = head_projection(h[train], w, gross, cost)
    one, group = coordinate_groups(h[train], w, gross, cost)
    rng = np.random.default_rng(398241)
    for key, p in groups.items():
        donor = rng.permutation(p)
        d = h[donor]-h[p]
        delta = y[donor, 2:4]-y[p, 2:4]
        item = {}
        for label, proj in (("head_space", P), ("one_cell", one), ("selected_cells", group),
                            ("random_cells", np.diag(rng.permutation(np.diag(group))))):
            gain = d @ (proj@w)
            actual = np.column_stack((gain, d@w-gain))
            item[label] = dict(rank=int(round(np.trace(proj))),
                               swap_rmse=np.mean((actual-delta)**2, axis=0).__pow__(.5).tolist(),
                               reference_zero_change_rms=np.mean(delta**2, axis=0).__pow__(.5).tolist())
        out["interventions"][key] = item
    out["old_value_alias"] = value_alias(x, y, test)
    return out


def dataset(net):
    groups, labels, ids = [], [], []
    for seed, sizes in ((651901, (4096, 2048)), (651902, (1024, 512)), (651903, (2048, 1024))):
        x, kind = mountain.starts(net, *sizes, seed)
        begin = sum(len(v) for v in groups)
        ids.append(np.arange(begin, begin+len(x)))
        groups.append(x)
        labels.append(kind)
    x = np.vstack(groups)
    # Omit the same physical quadrant of field from every fitting case. It remains testable.
    tr, va, te = ids
    tr = tr[~((x[tr, 0]>0) & (x[tr, 1]<0))]
    return x, np.concatenate(labels), (tr, va, te)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("control_critic.json"))
    args = parser.parse_args()
    net = mountain.Agent(args.cache)
    check = mountain.gym_check(net)
    reset = np.column_stack((np.random.default_rng(209158).uniform(-.6,-.4,1024), np.zeros(1024)))
    published = mountain.roll(net, reset)[0]
    x, kind, ids = dataset(net)
    out = dict(revision=mountain.REV, columns=mountain.COLUMNS, probe_targets=["raw_prize","raw_energy",
               "normalized_prize","normalized_energy","timely"], simulator=check, gamma=mountain.GAMMA,
               saved_obs_mean=net.obs_mean.tolist(), saved_obs_sd=net.obs_sd.tolist(), saved_reward_sd=net.reward_sd,
               reset_undiscounted_mean=float(published[:, 7].mean()), reset_undiscounted_sd=float(published[:, 7].std()),
               reset_success=float(published[:, 5].mean()), splits=[len(s) for s in ids], rows=[])
    for repeat, stochastic in ((1, False),(12, True)):
        y, se = mountain.cash(net, x, repeat, 873181, stochastic)
        np.savez_compressed(args.cache/f"returns-{int(stochastic)}.npz", x=x, y=y, se=se, kind=kind,
                            train=ids[0], val=ids[1], test=ids[2])
        out["rows"].append(analyze(net, x, y, se, ids, kind, stochastic))
    args.output.write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
