"""Check primitive records, voting, expected pay, and evolutionary accounting."""
from pathlib import Path
import argparse

import numpy as np
import pandas as pd
from reef import (N, J, T, MANDATES, MENU, FEE, ROLES, TARGET, MUT,
                  assigned, seasonal, bank, symbols, policy, payoffs)


def manual():
    rng = np.random.default_rng(309901)
    p, q = rng.random((2, N))
    teacher = bank(rng, p, q)
    pupil = bank(rng, p, q, 512)
    code = symbols(teacher)
    action = policy(code, teacher, pupil)
    rates = payoffs(action, seasonal(p, q))
    for n, obs in (teacher, pupil):
        v, a, b = obs.transpose(2, 0, 1)
        assert np.all((0 <= b) & (b <= v) & (v <= a) & (a <= n))
        assert np.all((b + (v - b) + (a - v) + (n - a)) == n)
    for mandate, threshold in enumerate((2, 1, 3)):
        assert np.array_equal(code[:, J] >= threshold, teacher[1][..., mandate] > 48)
    for i in range(3):
        for j in range(T):
            for s in np.unique(code[i, j]):
                ix = code[i, j] == s
                rule = pupil[1][i, ix].sum(0) > .5 * pupil[0][i, ix].sum()
                assert np.all(action[i, j][:, ix].T == rule)
            for k, stake in enumerate((0, 1, 1, 0)):
                value = np.zeros(3)
                for z in range(N):
                    for sc, prob in enumerate((1 - q[z], q[z])):
                        for win, chance in enumerate((1 - p[z], p[z])):
                            realized = stake if k >= 2 and sc else win
                            value += np.where(action[i, j, :, z], realized, .5) * prob * chance
                np.testing.assert_allclose(value / N, rates[i, j, k], atol=1e-12)
                assert assigned(rates)[i, j, k] == rates[i, j, k, TARGET[k]]
    print("Primitive checks passed")


def tables(src):
    for seed in range(310000, 310128):
        folder = src / str(seed)
        results = pd.read_csv(folder / "primary.csv").iloc[0]
        assert results.seed == seed
        buyers = pd.read_csv(folder / "offers.csv")
        assert np.allclose(buyers[["buy_" + x for x in MANDATES]].sum(axis=1), 1)
        assert np.allclose(buyers.gross - FEE * (1 - buyers.buy_V), buyers.net)
        item = buyers.query("school == 'joint' and budget == 2048").set_index("role")
        scout = item.loc[list(ROLES[2:])]
        assert np.isclose(scout.buy_A.iloc[0] / 2 + scout.buy_B.iloc[1] / 2, results.correct)
        assert np.isclose(scout.net.mean(), results.net)
        assert np.isclose(scout.sacrifice.mean(), results.sacrifice)
        lineage = pd.read_csv(folder / "evolution.csv")
        assert np.allclose(lineage[[*MENU, "archive"]].sum(axis=1), 1)
        assert np.allclose(lineage[["default_" + x for x in MANDATES]].sum(axis=1), 1)
        assert np.all(lineage.query("kind == 'locked'").switch == 0)
        assert np.all(lineage.query("kind == 'extinction' and generation in ('121', '180')").joint == 0)
        lt = lineage.query("generation == 'last24'").groupby("kind").joint.mean()
        assert np.isclose(lt.open - lt.locked, results.release)
        assert np.isclose(lt.open, results.displacement)
    neutral = (1 - (1 - MUT) ** np.arange(216, 240)).mean() / T
    print("Checked 128 paired worlds. Neutral expected joint share", neutral)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", type=Path)
    parser.add_argument("--replay", type=Path)
    args = parser.parse_args()
    manual()
    if args.src:
        tables(args.src)

    if args.replay:
        saved = sorted((Path(__file__).parent / "tables").glob("*.csv"))
        assert saved
        for file in saved:
            replayed = args.replay / file.name
            assert replayed.exists(), file.name
            a, b = pd.read_csv(file), pd.read_csv(replayed)
            pd.testing.assert_frame_equal(a, b, check_exact=False, atol=1e-8, rtol=0)
        print("Reproduced", len(saved), "tables")
