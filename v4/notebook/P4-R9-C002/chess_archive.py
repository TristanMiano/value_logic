"""Forecast antichess with earlier standard-chess records and contemporaneous variant ratings."""

from argparse import ArgumentParser
from collections import Counter
from dataclasses import dataclass
from hashlib import file_digest
from io import BufferedReader
from pathlib import Path
import re

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
import zstandard


ARCHIVES = {
    "standard_rated_2014-11": "7c6266941459c130547bbbb8df227ea8a40a21602b55ead854da44d013d45a22",
    "antichess_rated_2014-12": "9729dc6048798d85afbb1b9f6893ab7022e5260be81f5f5755ecdf514293fc00",
    "antichess_rated_2015-01": "b9e0cbf9581b6df00ca7b15b7d8f6b9a0238926891570fc186d9400c15f3d8be",
    "antichess_rated_2015-02": "4e0acc48b98056d58d31bad5978beac9963a237824958f020e2034a8ac1f1489",
    "antichess_rated_2017-01": "60bff17830929f8c9165988addeaa25e5b95d51abdaa71649a4761da625d535d",
}
OUTCOME = {"1-0": 1.0, "1/2-1/2": 0.5, "0-1": 0.0}
FIELDS = {b"Event", b"Site", b"UTCDate", b"UTCTime", b"White", b"Black", b"Result",
          b"WhiteElo", b"BlackElo", b"Variant", b"FEN"}
HEADER = re.compile(rb'^\[(\w+) "(.*)"\]$')
FIRST_MOVE = re.compile(rb'^\s*1\.\s*([a-hKQRBN][^\s{]*)')


def headers(root, name, with_move=False):
    path = root / f"lichess_db_{name}.pgn.zst"
    with path.open("rb") as raw:
        if file_digest(raw, "sha256").hexdigest() != ARCHIVES[name]:
            raise ValueError(f"Wrong archive digest: {path}")
        raw.seek(0)
        with zstandard.ZstdDecompressor().stream_reader(raw) as stream:
            record = {}
            for line in BufferedReader(stream):
                if line.startswith(b"["):
                    match = HEADER.fullmatch(line.rstrip())
                    if match and match[1] in FIELDS:
                        record[match[1].decode()] = match[2].decode("utf-8")
                elif record and (not with_move or line.strip()):
                    if with_move:
                        first = FIRST_MOVE.match(line)
                        record["first"] = first[1].decode() if first else ""
                        if not first and line.strip() not in (b"1-0", b"0-1", b"1/2-1/2", b"*"):
                            raise ValueError(f"Unrecognized opening: {line[:55]!r}")
                    yield record
                    record = {}
            if record:
                yield record


def timestamp(row):
    return row["UTCDate"], row["UTCTime"], row["Site"]


def blitz_profiles(root):
    profiles = {}
    total = eligible = in_month = 0
    for row in headers(root, "standard_rated_2014-11"):
        total += 1
        if not row["UTCDate"].startswith("2014.11."):
            continue
        in_month += 1
        if "blitz" not in row["Event"].lower().split():
            continue
        eligible += 1
        for side in ("White", "Black"):
            if not row[side + "Elo"].isdigit() or row[side] in ("?", "Anonymous"):
                continue
            player = row[side].casefold()
            stamp = timestamp(row)
            if player not in profiles or stamp > profiles[player][0]:
                profiles[player] = stamp, int(row[side + "Elo"])
    print("November total, in month, blitz, profiles", total, in_month, eligible, len(profiles))
    return {player: value for player, (_, value) in profiles.items()}


@dataclass(frozen=True)
class Game:
    date: str
    time: tuple
    pair: tuple
    score: float
    standard_gap: int
    variant_gap: int


def games(root, month, profiles):
    total = 0
    counts = Counter()
    eligible = []
    for row in headers(root, "antichess_rated_" + month):
        total += 1
        if not row["UTCDate"].startswith(month.replace("-", ".") + "."):
            continue
        assert row["Variant"] == "Antichess"
        counts[row["UTCDate"]] += 1
        white, black = row["White"].casefold(), row["Black"].casefold()
        if white not in profiles or black not in profiles or row["Result"] not in OUTCOME:
            continue
        if not all(row[k].isdigit() for k in ("WhiteElo", "BlackElo")):
            continue
        eligible.append(Game(row["UTCDate"], timestamp(row), tuple(sorted((white, black))),
                             OUTCOME[row["Result"]], profiles[white] - profiles[black],
                             int(row["WhiteElo"]) - int(row["BlackElo"])))
    eligible.sort(key=lambda g: g.time)
    print(month, "file, in month, covered, covered accounts, dates", total, counts.total(),
          len(eligible), len({a for g in eligible for a in g.pair}), len(counts))
    return eligible, counts


MODELS = ((), ("standard_gap",), ("variant_gap",), ("standard_gap", "variant_gap"))


def matrix(rows, fields):
    return np.array([[1., *(getattr(g, f) / 400 for f in fields)] for g in rows])


def train(rows, fields):
    features = matrix(rows, fields)
    y = np.array([g.score for g in rows])

    def objective(weights):
        logits = features @ weights
        penalty = weights.copy()
        penalty[0] = 0.
        loss = np.sum(np.logaddexp(0., logits) - y * logits) + penalty @ penalty / 2
        gradient = features.T @ (expit(logits) - y) + penalty
        return loss, gradient

    fit = minimize(objective, np.zeros(features.shape[1]), jac=True, method="L-BFGS-B",
                   options={"gtol": 1e-9, "ftol": 1e-13})
    if not fit.success:
        raise ValueError(fit.message)
    return fit.x


def first_meetings(rows):
    seen = set()
    result = []
    for game in rows:
        if game.pair not in seen:
            seen.add(game.pair)
            result.append(game)
    return result


def evaluate(rows, fitted):
    y = np.array([g.score for g in rows])
    print("games", len(rows), "higher-rating score standard, variant",
          [round(float(np.mean(.5 + (y - .5) * np.sign(matrix(rows, (f,))[:, 1]))), 5)
           for f in ("standard_gap", "variant_gap")])
    errors = []
    for fields, weights in zip(MODELS, fitted):
        predictions = expit(matrix(rows, fields) @ weights)
        errors.append((predictions - y)**2)
    print("squared errors: color, standard, variant, joint",
          [round(float(np.mean(x)), 6) for x in errors])
    dates = sorted({g.date for g in rows})
    date_array = np.array([g.date for g in rows])
    for j in (0, 2):
        gains = [float(np.mean((errors[j] - errors[j+1])[date_array == day])) for day in dates]
        print("adding standard to", MODELS[j], "daily gain range and positive days",
              round(min(gains), 6), round(max(gains), 6), sum(g > 0 for g in gains), len(gains))


def main(root):
    profiles = blitz_profiles(root)
    december, counts = games(root, "2014-12", profiles)
    january, _ = games(root, "2015-01", profiles)
    fitting_dates = {day for day in counts if int(day[-2:]) <= 15}
    print("planned Dec 1-15 games", sum(counts[d] for d in fitting_dates))
    if not fitting_dates:
        dates = sorted(counts)
        fitting_dates = set(dates[:len(dates)//2])
    print("fitting dates", sorted(fitting_dates))
    training = [g for g in december if g.date in fitting_dates]
    holdout = [g for g in december if g.date not in fitting_dates]
    print("training n", len(training))
    fitted = [train(training, fields) for fields in MODELS]
    print("frozen coefficients", [w.round(5).tolist() for w in fitted])
    for label, rows in (("December test", holdout), ("January external month", january)):
        for group, sample in (("all", rows), ("first per pair", first_meetings(rows))):
            print(label, group)
            evaluate(sample, fitted)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archives", type=Path)
    main(parser.parse_args().archives)
