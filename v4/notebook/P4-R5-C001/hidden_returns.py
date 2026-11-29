"""Value networks trained on the total return of a fixed stochastic plan."""

import argparse
import json
from pathlib import Path

import atlas
import numpy as np
import torch
from torch import nn


def sample(size, seed):
    rng = np.random.default_rng(seed)
    x = rng.uniform(-1, 1, (size, 6))
    x[:, [2, 5]] = rng.uniform(.25, 1.75, (size, 2))
    p, r, gross, cost = parts(x).T
    realized = x[:, 2] * (rng.random(size) < p) - x[:, 5] * (rng.random(size) < r)
    return x, realized, gross + cost


def parts(x):
    p = .5 + .2 * (x[:, 0] + x[:, 1])
    r = .5 + .2 * (x[:, 3] - x[:, 4])
    return np.column_stack((p, r, x[:, 2] * p, -x[:, 5] * r))


def mixed(base, donor, role):
    row = base.copy()
    region = slice(0, 3) if role == 0 else slice(3, 6)
    row[:, region] = donor[:, region]
    return row


class ValueNet(nn.Module):
    def __init__(self, seed, separate):
        super().__init__()
        torch.manual_seed(seed)
        self.separate = separate
        if separate:
            self.first = nn.ModuleList([nn.Linear(3, 32) for _ in range(2)])
            self.second = nn.ModuleList([nn.Linear(32, 32) for _ in range(2)])
        else:
            self.first = nn.Linear(6, 64)
            self.second = nn.Linear(64, 64)
        self.out = nn.Linear(64, 1)

    def step(self, layer, x):
        if self.separate:
            left, right = x.chunk(2, dim=1)
            return torch.relu(torch.cat((layer[0](left), layer[1](right)), dim=1))
        return torch.relu(layer(x))

    def hidden(self, x, depth):
        h = self.step(self.first, x)
        return h if depth == 1 else self.step(self.second, h)

    def resume(self, h, depth):
        if depth == 1:
            h = self.step(self.second, h)
        return self.out(h)[:, 0]

    def forward(self, x):
        return self.resume(self.hidden(x, 2), 2)


def fitted(inputs, labels, seed, separate, fit):
    model = ValueNet(seed, separate)
    if not fit:
        return model
    x, y = atlas.tensor(inputs), atlas.tensor(labels)
    generator = torch.Generator().manual_seed(seed + 4721)
    opt = torch.optim.Adam(model.parameters(), lr=.002)
    for _ in range(4000):
        idx = torch.randint(len(y), (256,), generator=generator)
        opt.zero_grad(set_to_none=True)
        (model(x[idx]) - y[idx]).square().mean().backward()
        opt.step()
    return model


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--output", default=Path("hidden_returns.json"), type=Path)
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(1)
    x, realized, expected = sample(131072, 283155)
    test, _, true = sample(16384, 637283)
    shuffle = realized[np.random.default_rng(63683).permutation(len(x))]
    rows = []
    for seed in atlas.SEEDS:
        for separate in (False, True):
            conditions = ("realized", "mean") if separate else ("realized", "mean", "initial", "shuffled")
            for condition in conditions:
                labels = {"realized": realized, "initial": realized, "mean": expected,
                          "shuffled": shuffle}[condition]
                model = fitted(x, labels, seed, separate, condition != "initial")
                kind = "separate" if separate else "ordinary"
                torch.save(model.state_dict(), args.cache / f"value-{kind}-{condition}-{seed}.pt")
                with torch.no_grad():
                    prediction = model(atlas.tensor(test)).numpy()
                rows.append(dict(architecture=kind, training=condition, seed=seed,
                                 parameters=sum(p.numel() for p in model.parameters()),
                                 total_value_mae=np.mean(abs(prediction - true)),
                                 total_value_rmse=np.mean((prediction - true)**2)**.5))
    args.output.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
