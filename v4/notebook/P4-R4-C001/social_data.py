"""Read the deposited Almaatouq et al. panel. Return anonymous within-game indices."""
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from io import StringIO
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "P4-R3-C001"))
from source_cache import read_source

SOURCE = "https://dataverse.harvard.edu/api/access/datafile/10620361"
DIGEST = "ab9f7a453df54297f4f4db798054ab083294dcb02e687a1fe558b367ea67acd9"
CONDITIONS = ("dynamic", "dynamic_full_feedback", "dynamic_self_feedback", "dynamic_no_feedback")


@dataclass(frozen=True)
class Round:
    truth: float
    private: tuple
    revised: tuple
    peers: tuple


def numeric(entry):
    return float(entry) if entry not in ("", "NA", "NaN", "nan") else None


def panel():
    data = read_source("w4_adaptive_networks.tab", SOURCE, DIGEST, user_agent="ValueLogic research")
    games = defaultdict(lambda: defaultdict(list))
    for row in csv.DictReader(StringIO(data.decode("utf-8-sig")), delimiter="\t"):
        if row["condition"] in CONDITIONS:
            games[row["condition"],row["game_id"]][int(row["round_index"])].append(row)
    result = {}
    for game, rounds in games.items():
        assert set(rounds) == set(range(1,21))
        names = sorted(r["player_id"] for r in rounds[1])
        assert len(names) == len(set(names)) == 12
        index = {name:i for i,name in enumerate(names)}
        view = []
        for number in range(1,21):
            rows = sorted(rounds[number],key=lambda r:index[r["player_id"]])
            assert [r["player_id"] for r in rows] == names
            assert len({r["correct_answer"] for r in rows}) == 1
            peers = []
            for row in rows:
                alters = [row[f"alter_{i}"] for i in (1,2,3)]
                current = tuple(index[a] for a in alters if a not in ("","NA","NaN","nan"))
                assert len(current) == len(set(current)) and index[row["player_id"]] not in current
                peers.append(current)
            counts = Counter(x for peer in peers for x in peer)
            assert [counts[i] for i in range(len(names))] == [int(r["in_degree"]) for r in rows]
            view.append(Round(float(rows[0]["correct_answer"]),
                              tuple(numeric(r["independent_guess"]) for r in rows),
                              tuple(numeric(r["revised_guess"]) for r in rows), tuple(peers)))
        result[game] = view
    return result


if __name__ == "__main__":
    games = panel()
    print("groups", Counter(g[0] for g in games))
    print("network rounds",sum(map(len,games.values())))
    print("outdegrees",Counter(len(row) for game in games.values() for t in game for row in t.peers))
