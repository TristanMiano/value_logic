"""Play of a mathematically winning first move in two rated antichess cohorts."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from pathlib import Path

from chess_archive import OUTCOME, headers


def ordinary_start(row):
    if "FEN" not in row:
        return True
    board, side, _, ep, half, move = row["FEN"].split()
    return (board, side, ep, half, move) == (
        "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR", "w", "-", "0", "1")


def sample(root, month):
    personal = defaultdict(list)
    scores = defaultdict(list)
    exclusions = Counter()
    for row in headers(root, "antichess_rated_" + month, with_move=True):
        if not row["UTCDate"].startswith(month.replace("-", ".") + "."):
            exclusions["outside UTC month"] += 1
            continue
        if not ordinary_start(row) or not row.get("first") or row["Result"] not in OUTCOME:
            exclusions["position/move/result"] += 1
            continue
        e3 = row["first"] == "e3"
        personal[row["White"].casefold()].append(e3)
        score = OUTCOME[row["Result"]]
        scores["all", e3].append(score)
        if abs(int(row["WhiteElo"]) - int(row["BlackElo"])) <= 50:
            scores["near", e3].append(score)
    for kind in ("all", "near"):
        for flag in (False, True):
            group = scores[kind, flag]
            print(month, kind, "e3" if flag else "other", len(group), round(sum(group)/len(group), 6))
    print("exclusions", dict(exclusions))
    return {p: sum(moves)/len(moves) for p, moves in personal.items()}


def main(root):
    old = sample(root, "2015-01")
    new = sample(root, "2017-01")
    common = old.keys() & new.keys()
    print("common White accounts", len(common), "equal-player fractions",
          *(round(sum(src[p] for p in common)/len(common), 6) for src in (old, new)))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archives", type=Path)
    main(parser.parse_args().archives)
