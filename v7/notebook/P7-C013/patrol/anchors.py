"""Which last-date error can sustain a purchase? Codex (GPT-6), P7-C013.

Run from the patrol directory after train.py. One process retrains only
the two plain branches needed here. No fresh learners or new outcomes.
"""
import csv
from pathlib import Path
import numpy as np
from route import COST, P, R, sample, history, develop

ROOT = Path(__file__).resolve().parent
GROUP = 4
PAIRS = ((0, 0), (0, 1), (1, 0), (1, 1))
JOBS = ("W", "C", "both")
FIELDS = ["n" + format(i, "03b") for i in range(8)]


def replay(start):
    # Match train.group's seed keys, order, batch size and reset of Adam.
    blocks = range(start, start + GROUP)
    order = [(b, j, x, d) for b in blocks for j in range(2) for x, d in PAIRS]
    keys = [[136101, b, j, x, 0] for b, j, x, d in order]
    net = None
    for era, mode in enumerate(("before", "allow")):
        logs = {(b, j, d): sample([136101, b, j, d, 1, era])
                for b in blocks for j in range(2) for d in range(2)}
        data = [history(logs[b, j, d], j, mode) for b, j, x, d in order]
        stage, net = develop(data, keys, False, old=net, ages=(2048,))
    # Last date, no report in hand. Columns are two unpaid and two paid moves.
    return stage[2048][2][:, 0, 0].reshape(GROUP, 2, 4, 4)


def classify(q):
    # Replace both scores within just one option by the true mean for
    # each lane, holding the other option and the .10 fee fixed.
    gross = P.sum(0) @ R
    assert np.allclose(gross.max(-1), [.5488, .3972])
    base = gross.max(-1)[None, :, None]
    wait = q[..., :2].max(-1)
    buy = q[..., 2:].max(-1)
    trials = np.stack((buy - COST > wait, buy - COST > base,
                       base - COST > wait), axis=-1)
    pair = trials.all(axis=1, keepdims=True)
    codes = np.concatenate((trials, pair), axis=1) @ np.array([4, 2, 1])
    assert not (codes == 3).any()  # Both errors alone suffice only for an existing buyer.
    return codes, wait, buy


def verify(codes, wait, buy):
    # Verify all paired events and both mean scores against the original panel.
    with (ROOT / "panel" / "individual.csv").open(newline="") as f:
        records = list(csv.DictReader(f))
    assert len(records) == 256
    for r in records:
        z = codes[int(r["block"]), 2, int(r["pair"])] >= 4
        assert int(z) == float(r["mistake"])
    with (ROOT / "panel" / "actions.csv").open(newline="") as f:
        published = {(r["job"], r["kind"]): float(r["mean"])
                     for r in csv.DictReader(f)
                     if (r["model"], r["step"], r["mode"], r["n"])
                     == ("plain", "2048", "allow", "1")}
    for i, role in enumerate(JOBS[:2]):
        for name, arr in (("now", buy), ("wait", wait), ("buy", codes >= 4)):
            assert abs(published[role, name] - arr[:, i].mean()) < 1e-8


def main():
    q = np.concatenate([replay(b) for b in range(0, 64, GROUP)])
    codes, wait, buy = classify(q)
    verify(codes, wait, buy)
    with (ROOT / "anchors.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["block", "job", *FIELDS, "s0h0", "s0h1", "s1h0", "s1h1"])
        for b, groups in enumerate(codes):
            for role, values in zip(JOBS, groups):
                out.writerow([b, role, *np.bincount(values, minlength=8), *values])
    print(*FIELDS)
    for i, role in enumerate(JOBS):
        counts = np.bincount(codes[:, i].ravel(), minlength=8)
        print(role, *counts, "original, refusal corrected, purchase corrected:",
              *(np.count_nonzero(codes[:, i] & k) for k in (4, 2, 1)))

    linked = np.zeros((8, 8), int)
    np.add.at(linked, (codes[:, 0], codes[:, 1]), 1)
    print("Original joint buyers by code 4 through 7, W rows, C columns")
    print(linked[4:, 4:])


if __name__ == "__main__":
    main()
