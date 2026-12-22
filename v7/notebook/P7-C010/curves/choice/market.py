"""Capacity and the price of a second witness. No fitting, exact Bayes actions."""

import os
for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

from dataclasses import asdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from statistics import mean, stdev
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "study"))
from teach import COUNT, N, SITES, demonstrate, draw, openings


OUT = Path(os.environ.get("TEMP", "/tmp")) / "vl7c10" / "curves" / "choice"
RUNS = ((6, 84016000, 384), (7, 84017000, 256))
# Cells in order 00, 01, 10, 11. A code lists its disjoint pairs of merged cells.
X, Y = ((0, 1), (2, 3)), ((0, 2), (1, 3))
SUM, DIFF = ((1, 2),), ((0, 3),)
CODES = (X, Y, SUM, DIFF)


def claims(f, opposed):
    """Counts include the actual last claim. Never use padding."""
    rec = demonstrate(f, opposed)
    taken = [[0] * N for _ in (0, 1)]
    for history in rec.actions.tolist():
        while history:
            history, action = divmod(history, 20)
            if action >= 10:
                taken[0][action - 10] += 1
            else:
                taken[1][action - 1] += 1
    if not opposed:
        assert taken[0] == taken[1]
    return list(zip(*taken))


def counts(x, y, together):
    if together:
        assert x + y <= COUNT
        return (COUNT - x - y, y, x, 0)
    return ((COUNT - x) * (COUNT - y), (COUNT - x) * y, x * (COUNT - y), x * y)


def evaluate(a, b):
    """Return each code's optimal payout at equal stakes and under a delayed fee."""
    denominator = sum(a) + sum(b)
    w = [Q(x + y, denominator) for x, y in zip(a, b)]
    post = [Q(x, x + y) if x + y else Q(0) for x, y in zip(a, b)]
    direct = Q(sum(map(max, a, b)), denominator)
    late = Q(1, 2) + sum(t * m * m for t, m in zip(w, post))
    loss, gap = {}, {}
    for i, j in combinations(range(4), 2):
        loss[i, j] = Q(max(a[i], b[i]) + max(a[j], b[j]) -
                       max(a[i] + a[j], b[i] + b[j]), denominator)
        same = w[i] + w[j]
        gap[i, j] = w[i] * w[j] / same * (post[i] - post[j]) ** 2 if same else Q(0)
    single = [direct - sum(loss[p] for p in code) for code in CODES]
    delayed = [late - sum(gap[p] for p in code) for code in CODES]
    unrestricted = late - min(gap.values())
    assert max(single) == direct
    assert max(delayed) <= unrestricted <= late
    x, y, total, diff = single
    if total < x < direct:
        assert (a[2] + a[3] - b[2] - b[3]) * (a[1] + a[3] - b[1] - b[3]) < 0
        assert diff >= (x + direct) / 2
        assert direct == y or direct == diff

    # A single advance bit about the fee. Test whether all aliases whose
    # decisions disagree fall inside the interval or entirely outside it.
    if all(w):
        _, lo, hi, _ = sorted(post)
        def outside(code):
            return all(post[i] == post[j] or
                       lo <= min(post[i], post[j]) <= max(post[i], post[j]) <= hi
                       for i, j in code)
        def inside(code):
            return all(min(post[i], post[j]) >= hi or max(post[i], post[j]) <= lo
                       or post[i] == post[j] or lo == hi for i, j in code)
        assert outside(SUM) or outside(DIFF)
        assert inside(X) or inside(Y)
    else:
        assert max(delayed) == late
    return dict(x=x, y=y, pool=total, signed=diff, full=direct, future=late,
                future_simple=max(delayed), future_any=unrestricted, future_pool=delayed[2])


def solve(f, g, opposed=True, together=False):
    cases = []
    for u, v in zip(claims(f, opposed), claims(g, opposed)):
        p, q = counts(*u, together), counts(*v, together)
        case = evaluate(p, q)
        if not opposed or together:
            keep = "signed" if together else "pool"
            assert case[keep] == case["full"] and case["future_simple"] == case["future"]
        case["red_A"], case["blue_A"] = u
        case["red_B"], case["blue_B"] = v
        cases.append(case)
    return cases


def trade(rows):
    def best(key):
        return max(v[key] for v in rows)

    def sites(key):
        return {j for j, v in enumerate(rows) if v[key] == best(key)}

    pairs = [v for v in rows if v["pool"] < v["x"] < v["full"]]
    return dict(
        reverse=bool(pairs),
        reverse_site=Q(len(pairs), N),
        reverse_big=any(min(v["x"] - v["pool"], v["full"] - v["x"]) > Q(1, 100)
                        for v in pairs),
        both_essential=any(v["full"] > v["y"] for v in pairs),
        erase_at_best_x=all(rows[j]["pool"] < best("x") for j in sites("x")),
        reverse_at_best_x=all(rows[j]["pool"] < rows[j]["x"] < rows[j]["full"]
                              for j in sites("x")),
        erase_active=best("pool") < best("x"),
        # Descriptive checks added after inspecting the separate active rates.
        reverse_active=best("pool") < best("x") < best("full"),
        reverse_active_big=min(best("x") - best("pool"), best("full") - best("x")) > Q(1, 100),
        buy_active=best("full") > best("x"),
        switch=sites("x").isdisjoint(sites("full")),
        switch_from_pool=sites("pool").isdisjoint(sites("full")),
        buy_gain=best("full") - best("x"),
        default_gap=best("full") - best("pool"),
        mean_site_gap=mean(v["full"] - v["pool"] for v in rows),
        average_simple=mean(v["future"] - v["future_simple"] for v in rows),
        average_any=mean(v["future"] - v["future_any"] for v in rows),
        premium_simple=best("future") - best("future_simple"),
        premium_any=best("future") - best("future_any"),
        need_simple=best("future") > best("future_simple"),
        need_any=best("future") > best("future_any"),
        need_any_site=Q(sum(v["future"] > v["future_any"] for v in rows), N),
        late_switch=sites("future").isdisjoint(sites("full")),
        fee_sensitive=best("future") - best("future_any") > Q(1, 1000),
        **{key: best(key) for key in
           ("x", "y", "pool", "signed", "full", "future", "future_simple", "future_any")})


def summarize(items):
    def band(v):
        values = list(map(float, v))
        m = mean(values)
        err = 1.96 * stdev(values) / len(values) ** .5
        return [round(z, 9) for z in (m, m - err, m + err)]
    return {k: band(item[k] for item in items) for k in items[0]}


def pack(v):
    return str(v) if isinstance(v, Q) else v


def population(side, first, n):
    digest = sha256()
    groups = []
    selected = {}
    highs = {}
    for seed in range(first, first + n):
        boards, _, _ = draw(seed, side, True)
        f, g = (h.f for h in boards)
        assert openings(f) and openings(g) and not openings(f) & openings(g)
        assert f.bit_count() == g.bit_count()
        rows = solve(f, g)
        solve(f, g, opposed=False)
        solve(f, g, together=True)
        result = trade(rows)
        groups.append(result)
        record = dict(seed=seed, boards=list(map(asdict, boards)), sites=rows, result=result)
        line = json.dumps(record, sort_keys=True, default=pack, separators=(",", ":")) + "\n"
        digest.update(line.encode())
        if seed == first:
            (OUT / f"market{side}.jsonl").write_bytes(b"")
        with (OUT / f"market{side}.jsonl").open("ab") as out:
            out.write(line.encode())
        if result["reverse_active"]:
            paid = min(result["x"] - result["pool"], result["full"] - result["x"])
            if paid > highs.get("active", 0):
                selected["active"] = dict(seed=seed, results=result,
                                          best_sites={k: [i for i in SITES if rows[i][k] == result[k]]
                                                      for k in ("x", "pool", "full", "y")})
                highs["active"] = paid
        for j, v in enumerate(rows):
            for tag, rating in {
                "reversal": min(v["x"] - v["pool"], v["full"] - max(v["x"], v["y"])),
                "advance": v["future"] - v["future_any"],
            }.items():
                if rating > highs.get(tag, 0):
                    selected[tag] = dict(seed=seed, site=j, values=v)
                    highs[tag] = rating
    return dict(groups=n, first_seed=first, sha256=digest.hexdigest(),
                results=summarize(groups), exploratory_examples=selected)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    result = {}
    for side, first, n in RUNS:
        result[side] = population(side, first, n)
        print("Finished grid width", side, flush=True)
    target = OUT / "summary.json"
    target.write_bytes((json.dumps(result, indent=2, default=pack) + "\n").encode())
    print(target)
