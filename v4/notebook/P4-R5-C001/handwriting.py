"""Learn whether to buy another view of a digit, from frozen readers' outcomes.

Data: Alpaydin and Kaynak, UCI Optical Recognition of Handwritten Digits,
DOI 10.24432/C50P49. Only the aggregate scores and data hashes are tracked.
See field_design.md for the prospective test.
"""

import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import gettempdir
from urllib.request import urlopen
from zipfile import ZipFile

import atlas
import numpy as np
import sklearn
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
import torch
from torch.nn.functional import binary_cross_entropy_with_logits


URL = "https://archive.ics.uci.edu/static/public/80/optical+recognition+of+handwritten+digits.zip"
HASH = {
    "optdigits.tra": "e1b683cc211604fe8fd8c4417e6a69f31380e0c61d4af22e93cc21e9257ffedd",
    "optdigits.tes": "6ebb3d2fee246a4e99363262ddf8a00a3c41bee6014c373ed9d9216ba7f651b8",
}
CEILING = .4
TARIFF = .15


def source(path):
    if not path.exists():
        with urlopen(URL, timeout=30) as response:
            archive = response.read()
        path.write_bytes(archive)
    rows = []
    with ZipFile(path) as bundle:
        for name, digest in HASH.items():
            data = bundle.read(name)
            if sha256(data).hexdigest() != digest:
                raise ValueError(f"Printed-digit source mismatch: {name}")
            table = np.loadtxt(BytesIO(data), delimiter=",", dtype=int)
            rows.append((table[:, :-1].reshape(-1, 8, 8) / 16., table[:, -1]))
    return rows


def views(images):
    preview = images.reshape(-1, 2, 4, 2, 4).mean(axis=(2, 4)).reshape(-1, 4)
    top, bottom = (block.reshape(len(images), 32) for block in np.split(images, 2, axis=1))
    return [preview, np.column_stack((preview, top)), np.column_stack((preview, bottom))]


def make_panel(source_path):
    (train, labels), (test, answers) = source(source_path)
    base, judge = train_test_split(np.arange(len(labels)), train_size=.60,
                                   stratify=labels, random_state=23091)
    training, testing = views(train), views(test)
    correct_train, correct_test = [], []
    for idx, (x, z) in enumerate(zip(training, testing)):
        reader = SVC(C=10, gamma="scale", probability=True, random_state=23092)
        reader.fit(x[base], labels[base])
        correct_train.append(reader.predict(x[judge]) == labels[judge])
        correct_test.append(reader.predict(z) == answers)
        if idx == 0:
            train_probs, test_probs = reader.predict_proba(x[judge]), reader.predict_proba(z)
    features = (np.column_stack((training[0][judge], train_probs)),
                np.column_stack((testing[0], test_probs)))
    return (features, np.array(correct_train).T.astype(float), np.array(correct_test).T.astype(float),
            {"reader_fit": len(base), "judge_fit": len(judge), "test": len(test)})


def net_judge(features, rewards, condition, seed):
    x, z = features
    if condition == "confidence":
        x, z = (a[:, 4:].max(axis=1, keepdims=True) for a in (x, z))
    scale = StandardScaler().fit(x)
    x, z = (atlas.tensor(scale.transform(a)) for a in (x, z))
    model = atlas.make_model((32, 32), seed, inputs=x.shape[1], outputs=3)
    gen = torch.Generator().manual_seed(seed + 707)
    mask = np.ones_like(rewards)
    if condition == "single":
        chosen = np.random.default_rng(23491).integers(3, size=len(x))
        mask = 3 * np.eye(3)[chosen]
    if condition == "shuffled":
        rewards = rewards[np.random.default_rng(49213).permutation(len(x))]
    y, weights = atlas.tensor(rewards), atlas.tensor(mask)
    opt = torch.optim.AdamW(model.parameters(), lr=.001, weight_decay=.003)
    for _ in range(600):
        batch = torch.randint(len(x), (128,), generator=gen)
        loss = binary_cross_entropy_with_logits(model(x[batch]), y[batch], reduction="none")
        opt.zero_grad(set_to_none=True)
        (loss * weights[batch]).mean().backward()
        opt.step()
    with torch.no_grad():
        return model(z).sigmoid().numpy().astype(float)


def summary(correct, best, threshold, fixed_reader):
    row = np.arange(len(correct))
    current = correct[:, 0]
    updated = correct[row, best]
    rate = threshold / CEILING
    acc = current + rate * (updated - current)
    fee = threshold ** 2 / (2 * CEILING)
    buy = threshold > TARIFF
    fixed_acc = np.where(buy, updated, current)
    group = np.where(buy, best, 0)
    directional = correct[:, 1] - correct[:, 2]
    split = np.bincount(group, minlength=3).tolist()
    return {"integrated_accuracy": acc.mean(), "integrated_read_rate": rate.mean(),
            "integrated_fee": fee.mean(), "integrated_net": (acc - fee).mean(),
            "gain_from_routing_given_read": (rate * (updated - correct[:, fixed_reader])).mean(),
            "fixed_accuracy": fixed_acc.mean(), "fixed_net": (fixed_acc - TARIFF * buy).mean(),
            "fixed_counts_stop_top_bottom": split,
            "fixed_top_minus_bottom": [float(directional[group == i].mean()) if split[i] else None
                                       for i in (1, 2)]}


def evaluate(prediction, correct, fixed_reader):
    best = 1 + prediction[:, 1:].argmax(axis=1)
    threshold = np.clip(prediction[np.arange(len(best)), best] - prediction[:, 0], 0, CEILING)
    return summary(correct, best, threshold, fixed_reader)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(gettempdir()) / "value_logic_w5_optdigits.zip")
    parser.add_argument("--output", type=Path, default=Path("handwriting.json"))
    parser.add_argument("--predictions", type=Path, help="optional untracked archive for follow-up checks")
    args = parser.parse_args()
    torch.set_num_threads(1)
    features, r, correct, sizes = make_panel(args.data)
    constant = np.tile(r.mean(axis=0), (len(correct), 1))
    best_fixed = 1 + np.argmax(r.mean(axis=0)[1:])
    data = {"sklearn": sklearn.__version__, "torch": str(torch.__version__), "sha256": HASH,
            "sizes": sizes, "train_success": r.mean(axis=0).tolist(),
            "test_success": correct.mean(axis=0).tolist(), "rows": {}}
    forecasts = {"constant_payoffs": constant}
    forest = RandomForestRegressor(n_estimators=256, min_samples_leaf=25, random_state=23093, n_jobs=1)
    forest.fit(features[0], r)
    forecasts["forest"] = forest.predict(features[1])
    for seed in atlas.SEEDS:
        for condition in ("full", "confidence", "single", "shuffled"):
            forecasts[f"{condition}_{seed}"] = net_judge(features, r, condition, seed)
    for name, predictions in forecasts.items():
        data["rows"][name] = evaluate(predictions, correct, best_fixed)
    for index, name in enumerate(("always_stop", "always_top", "always_bottom")):
        best = np.full(len(correct), max(1, index))
        threshold = np.full(len(correct), CEILING if index else 0.)
        data["rows"][name] = summary(correct, best, threshold, best_fixed)
    data["rows"]["hindsight_ceiling"] = evaluate(correct, correct, best_fixed)
    if args.predictions:
        np.savez_compressed(args.predictions, correct=correct, features=features[1], **forecasts)
    args.output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
