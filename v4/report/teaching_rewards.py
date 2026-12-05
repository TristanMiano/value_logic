"""Reproduce Tables 2 and 3 from the companion Phase IX earned-prize records."""

import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.stats import t


FAMILIES = ("connected", "opposite", "pattern", "mixture", "prize", "spatial")
TEACHERS = ("win", "lose")
GAMES = ("tictactoe", "connect4", "reversi4")


def compare_families(archive_path):
    with np.load(archive_path, allow_pickle=False) as archive:
        methods = archive["teachers"].tolist()
        targets = archive["targets"].tolist()
        population = archive["populations"].tolist().index("held_nonempty")
        # Average the two board partitions and two initializations within each group.
        scores = archive["raw_return"][..., population].mean(axis=1, dtype=np.float64)

    cells = scores[:, methods.index("cells"), :]
    for family in FAMILIES:
        # The named fresh draws exclude fixed development jobs from the same family.
        jobs = [targets.index(f"{family}_{draw}") for draw in (0, 1)]
        for teacher in TEACHERS:
            paired = (scores[:, methods.index(teacher), :] - cells)[:, jobs].mean(axis=1)
            yield family, teacher, "cells", paired


def group_record(extension, game, group):
    member = f"b{group:03d}/sampled/group.npz"
    unpacked = extension / game / member
    if unpacked.is_file():
        return np.load(unpacked, allow_pickle=False)
    first = 100 + 16 * ((group - 100) // 16)
    shard = extension / "records" / game / f"{first:03d}-{first + 15:03d}.zip"
    with ZipFile(shard) as archive:
        return np.load(BytesIO(archive.read(member)), allow_pickle=False)


def compare_games(extension):
    for game in GAMES:
        group_scores = []
        for group in range(100, 372):
            with group_record(extension, game, group) as archive:
                methods = archive["sources"].tolist()
                direct = archive["direct"]
                # The 44 jobs are the 32 teacher objectives in order, then 12 fresh draws.
                if methods[:2] != list(TEACHERS) or direct.shape[1:] != (44, 8, 5):
                    raise ValueError(f"Unexpected Phase IX layout for {game} group {group}")
                selected = [methods.index(name) for name in (*TEACHERS, "cells", "random")]
                # Leave both original goals out. Each of the first six seat/stage strata
                # holds 16 games. The first outcome column sums actual earned prizes.
                prizes = direct[selected, 2:, :6, 0].sum(axis=-1, dtype=np.float64) / 96
                group_scores.append(prizes.mean(axis=1))
        scores = np.asarray(group_scores)
        for teacher_index, teacher in enumerate(TEACHERS):
            for control_index, control in enumerate(("cells", "random"), start=2):
                yield game, teacher, control, scores[:, teacher_index] - scores[:, control_index]


def print_comparisons(rows):
    rows = list(rows)
    for population, teacher, control, paired in rows:
        n = len(paired)
        critical = t.ppf(1 - 0.05 / (2 * len(rows)), df=n - 1)
        mean = paired.mean()
        margin = critical * paired.std(ddof=1) / np.sqrt(n)
        print(f"{population}\t{teacher}\t{control}\t{mean:+.6f}\t"
              f"{mean - margin:+.6f}\t{mean + margin:+.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiments", type=Path, help="the companion checkout's experiments directory")
    args = parser.parse_args()
    print("population\tteacher\tcontrol\tmean_gain\tlower_95_simultaneous\tupper_95_simultaneous")
    print_comparisons(compare_families(args.experiments / "phase_ix/checkpoint_j/fit_returns.npz"))
    print_comparisons(compare_games(args.experiments / "phase_ix_extension"))


if __name__ == "__main__":
    main()
