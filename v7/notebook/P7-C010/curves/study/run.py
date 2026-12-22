"""Reproduce predeclared Hex teaching results. Write only under the scratch folder."""

import os

for name in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[name] = "1"

import argparse
import hashlib
import json
import sys
from collections import Counter
from dataclasses import asdict
from pathlib import Path

import numpy as np
import sklearn
from sklearn.ensemble import HistGradientBoostingClassifier

from decide import features, fingerprint, hit, observe
from teach import COUNT, N, accuracy_on_pair, demonstrate, draw, openings

SCRATCH = Path(os.environ.get("TEMP", "/tmp")) / "vl7c10" / "curves"
ARMS = ("shared", "opposed")
START = {5: 70211000, 6: 70212000, 7: 70213000}
GROUPS = 384


def boardgroup(side, group):
    return draw(START[side] + group, side, side != 7)


def histories(side, group, j):
    rng = np.random.default_rng([117, START[side] + group, j])
    return rng.integers(COUNT, size=(2, 128))


def train(groups):
    data = {arm: [] for arm in ARMS}
    labels = []
    signatures = set()
    tables = set()
    boards = []
    for u in range(groups):
        for j, h in enumerate(boardgroup(5, u)[0]):
            boards.append(asdict(h))
            signatures.add(fingerprint(h.f))
            tables.add(h.f)
            records = [demonstrate(h.f, k) for k in range(2)]
            for stream in histories(5, u, j):
                for arm, rec in zip(ARMS, records):
                    data[arm].append(features(rec, stream[:16])[1])
                labels.append((openings(h.f) >> np.arange(N)) & 1)
    models = {}
    for arm in ARMS:
        models[arm] = HistGradientBoostingClassifier(
            max_iter=80, max_depth=4, max_leaf_nodes=15, learning_rate=.1,
            l2_regularization=1, early_stopping=False, random_state=928
        ).fit(np.vstack(data[arm]), np.concatenate(labels))
    return models, tables, signatures, boards


def test(side, groups, models, tables, signatures):
    data = {arm: [] for arm in ARMS}
    rows = []
    boards = []
    for u in range(groups):
        worlds, blank_count, tries = boardgroup(side, u)
        boards.extend(map(asdict, worlds))
        sig = [fingerprint(h.f) for h in worlds]
        group = {"blanks": blank_count, "tries": tries,
                 "train_overlap": np.mean([h.f in tables for h in worlds]),
                 "unseen_profile": int(all(s not in signatures for s in sig))}
        if side == 6:
            assert worlds[0].f.bit_count() == worlds[1].f.bit_count()
            assert not openings(worlds[0].f) & openings(worlds[1].f)
        for k, arm in enumerate(ARMS):
            records = [demonstrate(h.f, k) for h in worlds]
            if side == 6:
                probs = accuracy_on_pair(*records)
                assert probs["winner"] == .5
                probs["label"] = probs["both"] - probs["color"]
                group.update({arm + "_bayes_" + key: val for key, val in probs.items()})
            armstats = Counter()
            for j, (h, rec) in enumerate(zip(worlds, records)):
                summary, x, allow, win = observe(h, rec, histories(side, u, j)[0])
                data[arm].append((x, allow, win, u))
                armstats.update(summary)
            group.update({arm + "_" + key: v / len(worlds) for key, v in armstats.items()})
        rows.append(group)
    for arm, items in data.items():
        inputs = np.vstack([t[0] for t in items])
        for trained, model in models.items():
            scores = model.predict_proba(inputs)[:, 1].reshape(-1, N)
            label = "native" if trained == arm else "cross"
            for (_, _, win, u), score in zip(items, scores):
                key = arm + "_" + label
                rows[u][key] = rows[u].get(key, 0.) + hit(score, win) / (2 if side == 6 else 1)
    return rows, boards


def receipt(out, name, obj):
    text = json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n"
    (out / (name + ".json")).write_bytes(text.encode())
    return hashlib.sha256(text.encode()).hexdigest()


def interval(x):
    mean = x.mean()
    half = 1.96 * x.std(ddof=1) / np.sqrt(len(x))
    return [round(float(y), 6) for y in (mean, mean - half, mean + half)]


def aggregate(rows, side):
    values = {key: np.array([r[key] for r in rows]) for key in sorted(rows[0])}
    output = {"groups": len(rows)}
    for key in values:
        if key.startswith("shared_"):
            k = key[7:]
            a, b = values[key], values["opposed_" + k]
            output[k] = [interval(a), interval(b), interval(a - b)]
        elif not key.startswith("opposed_"):
            output[key] = sum(int(x) for x in values[key]) if key in ("tries", "blanks") else values[key].mean()
    x = values
    delta = {
        "learn_opposed": x["opposed_native"] - x["opposed_16_direct"],
        "learn_shared": x["shared_native"] - x["shared_16_direct"],
        "arm_specific": x["opposed_native"] - x["opposed_cross"],
        "opposed_lift": x["opposed_128_lift_cert"] - x["opposed_128_stop_cert"],
        "opposed_limit": x["opposed_all_lift_cert"] - x["opposed_all_stop_cert"],
        "shared_stop": x["shared_16_stop_cert"] - x["shared_16_pad_cert"],
        "opposed_guard": x["opposed_16_guard"] - x["opposed_16_direct"],
        "shared_guard": x["shared_16_guard"] - x["shared_16_direct"],
    }
    output["changes"] = {k: interval(v) for k, v in delta.items()}
    new = x["unseen_profile"] == 1
    output["unseen_groups"] = int(new.sum())
    if new.sum() >= 30:
        output["unseen"] = {k: [interval(x[a + "_" + k][new]) for a in ARMS]
                            for k in ("native", "16_direct", "16_guard", "16_stop_cert")}
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke", action="store_true", help="8 groups at unrelated development seeds")
    args = parser.parse_args()
    groups = GROUPS
    if args.smoke:
        START.update({5: 961000, 6: 962000, 7: 963000})
        groups = 8
    path = SCRATCH / ("smoke" if args.smoke else "study")
    path.mkdir(parents=True, exist_ok=True)
    receipt_hashes = {}
    result = {"versions": [sys.version.split()[0], np.__version__, sklearn.__version__],
              "seeds": START, "sha256": receipt_hashes}
    models, tables, signatures, boards = train(groups)
    receipt_hashes["train"] = receipt(path, "train", boards)
    result["train_distinct_tables"] = len(tables)
    result["train_distinct_profiles"] = len(signatures)
    print("Fitted both classifiers.", flush=True)
    for side in (6, 7):
        rows, boards = test(side, groups, models, tables, signatures)
        for name, obj in [("groups", rows), ("boards", boards)]:
            key = f"{name}{side}"
            receipt_hashes[key] = receipt(path, key, obj)
        summary = aggregate(rows, side)
        result[side] = summary
        print("Side", side, "finished.", flush=True)
    (path / "summary.json").write_bytes((json.dumps(result, indent=2) + "\n").encode())
    print(path / "summary.json")


if __name__ == "__main__":
    main()
