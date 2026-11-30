# Reproduce the selection-of-goals results

From the repository root, the first command runs seven finite checks. The second adds all three archival studies. The tested environment used Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3 and zstandard 0.25.0. Only the archival programs need zstandard.

```text
python v4/notebook/P4-R9-C002/reproduce.py
python v4/notebook/P4-R9-C002/reproduce.py --archives /path/to/lichess-files
python v4/notebook/clock.py v4/notebook/P4-R9-C002/timing.jsonl --sum
```

The clock reports 34.404704955 engaged research minutes. Its generic `floor_remaining_min` field computes 240 minus the observed total for every cycle. The author's explicit no-floor override applies to C002.

| Study | Inputs and output |
| --- | --- |
| [Board games](board_rules.py) and [choosing a contest](choosing_a_contest.py) | Exact fractions over the stopped game tree, rule choice, training and audit incentives. |
| [Rule complexity](selecting_rules.py), [paid diagnostics](workshop.py), [learning from play](played_workshop.py) | Enumerate all 256 elementary automata, all eligible initial states, both controls and all disclosed outcomes. External fixtures and costs are in the [design](workshop_design.md). |
| [Networks of goals](orientations.py) | All 1,024 undirected four-vertex graph/anchor menus, a five-holder adaptive revision example, a priced trip and the leaky-sensor calculation. |
| [Abstract properties](abstract_patterns.py) | Finite checks of local counts, minimal periods, first separating width and two-point inspection for scales 1–16. The [proof](../../results/R9_preferences_for_properties.md) covers all positive scales. |
| [Ratings](chess_archive.py), [a paid old file](cold_start.py), [opening choice](known_opening.py) | Full dated archives. Each reader checks the publisher's SHA-256 before decoding. Numerical output gives all denominators, fitted coefficients, errors, purchases and first-move frequencies used in the text. |

### Game archives

Download the following five unmodified compressed files into one directory using their original names. No player-level files are distributed with this research. Lichess publishes the PGNs and monthly checksums under CC0. [Lichess archive](https://database.lichess.org/) · [Standard checksums](https://database.lichess.org/standard/sha256sums.txt) · [Antichess checksums](https://database.lichess.org/antichess/sha256sums.txt)

- [Standard, November 2014](https://database.lichess.org/standard/lichess_db_standard_rated_2014-11.pgn.zst)
- [Antichess, December 2014](https://database.lichess.org/antichess/lichess_db_antichess_rated_2014-12.pgn.zst)
- [Antichess, January 2015](https://database.lichess.org/antichess/lichess_db_antichess_rated_2015-01.pgn.zst)
- [Antichess, February 2015](https://database.lichess.org/antichess/lichess_db_antichess_rated_2015-02.pgn.zst)
- [Antichess, January 2017](https://database.lichess.org/antichess/lichess_db_antichess_rated_2017-01.pgn.zst)

The [original design](design.md) precedes scores. The [calendar repair](archive_split.md) followed inspection of the first date. The [February follow-up](cold_start.md) came after the December/January aggregate forecast comparison, and the [opening comparison](known_opening.md) followed the proof literature but preceded reading first moves. The historical trials and the losing-chess proof cited in the results are independently published sources. This reproduction calculates the new archive and model comparisons.
