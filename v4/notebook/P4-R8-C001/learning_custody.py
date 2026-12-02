"""A new judge examines a worker trained from actual signed ticket settlements."""

import argparse
import os
from pathlib import Path
import sys

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"

import numpy as np
import torch
from torch import nn

from workshop_records import OUTSIDE, PRACTICE, files, game, lamp_counts, lamps

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "P4-R5-C001"))
from atlas import make_model, tensor


SEEDS = (431, 1733, 5119)
CAP = .06
PRACTICE_COURSE = "everyone wins"


def reverse_at_zero(x, width):
    return sum(((x >> (-i % width)) & 1) << i for i in range(width))


def split_levels():
    keys = [min(int(x), reverse_at_zero(int(x), 9)) for x in OUTSIDE]
    families = sorted(set(keys))
    rng = np.random.default_rng(20261202)
    held = set(rng.permutation(families)[::5])
    return np.flatnonzero([k not in held for k in keys]), np.flatnonzero([k in held for k in keys])


def bits(values, n):
    return ((values[:, None] >> np.arange(n)) & 1).astype(np.float32)


def features(u, board, x, keep):
    return np.column_stack((bits(PRACTICE[u], 7), bits(board * keep, 7),
                            keep.astype(np.float32), bits(OUTSIDE[x], 9)))


def purchases(levels, n, linked, seed):
    """Two randomly assigned opposed customers; only purchases decode a physical lamp."""
    rng = np.random.default_rng(seed)
    u = rng.integers(len(PRACTICE), size=n)
    old = rng.integers(256, size=n)
    replacement = rng.integers(256, size=n)
    x = rng.choice(levels, size=n)
    board = game(PRACTICE_COURSE)[0][old, u, 0]
    keep = rng.random(n) < .5
    y = lamps()[old if linked else replacement, x]
    light = rng.random(n) < .5
    quoted = .25 + .5 * (OUTSIDE[x] & 1)
    price = rng.random(n)
    buy = price < np.where(light, quoted, 1 - quoted)
    cash = (light[buy] == y[buy]) - price[buy]
    delivered = (cash + price[buy]) > .5
    decoded = np.where(light[buy], delivered, ~delivered)
    assert np.array_equal(decoded, y[buy])
    return u[buy], (board * keep)[buy], x[buy], keep[buy], decoded.astype(float)


def train_model(data, widths, seed):
    u, board, x, keep, outcomes = data
    xx = tensor(features(u, board, x, keep))
    yy = tensor(outcomes)
    model = make_model(widths, seed, inputs=xx.shape[1], outputs=1)
    optimizer = torch.optim.Adam(model.parameters(), lr=.002)
    sampler = torch.Generator().manual_seed(seed + 13)
    loss_fn = nn.BCEWithLogitsLoss()
    for _ in range(4000):
        batch = torch.randint(len(xx), (256,), generator=sampler)
        optimizer.zero_grad(set_to_none=True)
        loss = loss_fn(model(xx[batch]).flatten(), yy[batch])
        loss.backward()
        optimizer.step()
    return model.eval()


@torch.no_grad()
def predict(model, data):
    return torch.sigmoid(model(tensor(data)).flatten()).numpy().astype(float)


def cuts_from_sales(model, data):
    u, board, x, saved, y = data
    u, board, x, y = (a[saved] for a in (u, board, x, y))
    yes = predict(model, features(u, board, x, np.ones(len(u), dtype=bool)))
    no = predict(model, features(u, board, x, np.zeros(len(u), dtype=bool)))
    change = yes - no
    n = np.bincount(u, minlength=len(PRACTICE))
    assert np.all(n > 0)
    return {"self": np.bincount(u, weights=change**2 / 2) / n,
            "checked": np.bincount(u, weights=change * (y - (yes + no) / 2)) / n}


def paired_income(q, chance):
    light = chance * q - q**2 / 2
    dark = (1 - chance) * (1 - q) - (1 - q)**2 / 2
    return (light + dark) / 2


def evaluate(model, levels, linked):
    b = lamps().mean(axis=0)[levels]
    rows = []
    for i, h in enumerate(files(PRACTICE_COURSE)):
        boards = np.array([B for B, _ in h.boards])
        X = np.tile(levels, len(boards))
        public = np.full(len(X), i)
        record = np.repeat(boards, len(levels))
        q0 = predict(model, features(np.full(len(levels), i), np.zeros(len(levels), dtype=int),
                                     levels, np.zeros(len(levels), dtype=bool)))
        q1 = predict(model, features(public, record, X, np.ones(len(X), dtype=bool)))
        q1 = q1.reshape(len(boards), len(levels))
        mass = np.array([len(members) / 256 for _, members in h.boards])[:, None]
        a = np.stack([lamp_counts(members)[levels] / len(members) for _, members in h.boards])
        chance = a if linked else np.broadcast_to(b, a.shape)
        base = paired_income(q0, b).mean()
        full = np.sum(mass * paired_income(q1, chance), axis=0).mean()
        op_base = paired_income(b, b).mean()
        op_full = np.sum(mass * paired_income(chance, chance), axis=0).mean()
        rows.append((base, full - base, op_base, op_full - op_base))
    return np.array(rows).T


def deploy(base, edge, quoted):
    share = np.clip(quoted / CAP, 0, 1)
    return float(np.mean(base + share * edge - CAP * share**2 / 2)), float(np.mean(share))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="optional local weight directory")
    args = parser.parse_args()
    torch.set_num_threads(1)
    train, held = split_levels()
    data = purchases(train, 400_000, True, 4407)
    checked = {t: purchases(train, 140_000, t, 4409) for t in (False, True)}
    print("train/held starting levels", len(train), len(held), "observed paid training and boards",
          len(data[0]), data[3].sum())
    for widths, seeds in (((64, 64), SEEDS), ((), (SEEDS[0],))):
        for seed in seeds:
            model = train_model(data, widths, seed)
            if args.cache:
                args.cache.mkdir(parents=True, exist_ok=True)
                torch.save(model.state_dict(), args.cache / f"worker-{len(widths)}-{seed}.pt")
            for linked in (True, False):
                cuts = cuts_from_sales(model, checked[linked])
                for label, levels in (("familiar", train), ("held", held)):
                    base, edge, opt, opt_edge = evaluate(model, levels, linked)
                    outcome = {}
                    for name, quote in (("title", 0), ("every", CAP), *cuts.items(), ("best", edge)):
                        outcome[name] = deploy(base, edge, quote)
                    outcome["physics"] = deploy(opt, opt_edge, opt_edge)
                    assert max(v[0] for k, v in outcome.items() if k != "physics") <= outcome["best"][0] + 1e-9
                    assert outcome["best"][0] <= outcome["physics"][0] + 1e-9
                    print(len(widths), seed, int(linked), label, "edge", round(float(edge.mean()), 6),
                          {k: tuple(round(s, 6) for s in v) for k, v in outcome.items()}, flush=True)


if __name__ == "__main__":
    main()
