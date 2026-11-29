"""Legal eight-step options before rejoining the same deployed continuous-control policy."""

import argparse
import json
from pathlib import Path

import atlas
import control_critic as probe
import mountain
import numpy as np


MODES = ("actor", "coast", "left", "right")
TARIFFS = ((1.,1.), (.1,1.), (.05,1.), (.025,1.), (1.,0.), (0.,1.))


def scores(net, x, mode, coeffs):
    prefix, successor, _ = mountain.roll(net, x, horizon=8, mode=mode)
    active = prefix[:, 5] == 0
    truth = np.zeros_like(prefix)
    truth[active] = mountain.roll(net, successor[active], horizon=991)[0]
    result = {"true": prefix[:, :4]+mountain.GAMMA**8*truth[:, :4]}
    for lab, hidden in probe.cues(net, successor, truth).items():
        w, b = coeffs[lab]
        extra = hidden.astype(float)@w+b
        extra[~active] = 0.
        result[lab] = prefix[:, :4]+mountain.GAMMA**8*extra
    native = net.critic(successor)
    native[~active] = 0
    result["native_net"] = prefix[:, 2:4].sum(axis=1)+mountain.GAMMA**8*native
    return result


def quantify(real, choice):
    best = np.max(real, axis=1)
    loss = best - real[np.arange(len(real)), choice]
    return dict(mean_regret=float(loss.mean()), median_regret=float(np.median(loss)),
                within_one_cent=float(np.mean(loss < .0100001)), decline_rate=float(np.mean(choice == 4)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--output", type=Path, default=Path("control_decisions.json"))
    args = parser.parse_args()
    net = mountain.Agent(args.cache)
    cached = np.load(args.cache/"returns-0.npz", allow_pickle=False)
    x, y = cached["x"], cached["y"]
    train, val, test = (cached[k] for k in ("train","val","test"))
    coeffs = {k:probe.ridge_fit(h.astype(float), y[:, :4], train, val) for k, h in probe.cues(net,x,y).items()}
    menus = [scores(net, x[test], mode, coeffs) for mode in MODES]
    values = {}
    for name in menus[0]:
        array = np.stack([z[name] for z in menus], axis=1)
        values[name] = np.concatenate((array, np.zeros_like(array[:, :1])),axis=1)
    kind = cached["kind"][test]
    groups = {"occupied": np.flatnonzero(kind=="occupied"), "field": np.flatnonzero(kind=="field"),
              "held_region": np.flatnonzero((kind=="field")&(x[test, 0]>0)&(x[test, 1]<0))}
    rows = []
    for label, p in groups.items():
        norm = values["true"][p, :, 2:4].sum(axis=2)
        rows.append(dict(group=label, tariff="old_normalized", rows={
            "native":quantify(norm, np.argmax(values["native_net"][p], axis=1)),
            "actor":quantify(norm, np.zeros(len(p), int)),
            "critic_refit":quantify(norm, np.argmax(values["critic_h2"][p, :, 2:4].sum(axis=2), axis=1))}))
        for prize, fee in TARIFFS:
            w = np.array([prize, fee])
            real = values["true"][p, :, :2]@w
            choices = {name:quantify(real, np.argmax(value[p, :, :2]@w, axis=1))
                       for name, value in values.items() if name != "native_net"}
            choices["actor"] = quantify(real, np.zeros(len(p), int))
            choices["decline"] = quantify(real, np.full(len(p), 4, int))
            rows.append(dict(group=label, tariff=(prize, fee), rows=choices))
    # How much sampling variation is expected for the vintage ten-reset evaluation?
    rng = np.random.default_rng(164701)
    initial = np.column_stack((rng.uniform(-.6,-.4,4096), np.zeros(4096)))
    sample = mountain.roll(net, initial)[0][:, 7]
    trial = sample[rng.integers(len(sample), size=(20000,10))]
    check = dict(panel_mean=float(np.mean(sample)), panel_sd=float(np.std(sample)),
                 mean_10_quantiles=np.quantile(trial.mean(axis=1), [.025,.5,.975]).tolist(),
                 source_mean_percentile=float(np.mean(trial.mean(axis=1)<=94.5715237)),
                 source_sd_percentile=float(np.mean(trial.std(axis=1)<=.44687559)))
    out = dict(choices=(*MODES,"decline"), source_comparison=check, rows=rows)
    args.output.write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
