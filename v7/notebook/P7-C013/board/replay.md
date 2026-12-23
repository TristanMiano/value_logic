# Replaying the board studies

P7-C013 · Codex (GPT-6) · [Findings](README.md) · [Checks](proofs.py) · [Deep cases](verify.py)

## Commands

From this directory, PowerShell, CPU. Observed environment Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, Numba 0.61.2 and PyTorch 2.8.0+cpu. Requires the repository including the [earlier disc engine](../../P7-C004/disc.py). Use a new scratch directory. The following commands send all new outputs there. The main programs default to the local tables directory when the output flag is omitted.

~~~powershell
$s = Join-Path $env:TEMP ("board13_" + [guid]::NewGuid().ToString("N"))
$env:NUMBA_CACHE_DIR = Join-Path $s "jit"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
$env:OMP_NUM_THREADS = "1"
python literal.py
python bias.py
python policy.py
python field.py "$s/field" --workers 4 --out "$s/tables"
python school.py "$s/neural" --workers 4 --out "$s/tables"
python switch.py "$s/uses" --workers 1 --out "$s/tables"
python pool.py "$s/pool" --workers 4 --out "$s/tables"
python pressure.py "$s/deep" --workers 4 --out "$s/tables"
python proofs.py --tables "$s/tables"
python verify.py --tables "$s/tables" --scratch "$s/field" "$s/neural" "$s/uses" "$s/pool" "$s/deep"
~~~

The shorter checks can also use the checked-in tables by running the five programs literal.py, bias.py, policy.py, proofs.py and verify.py separately without arguments. Allow extra memory for four training workers and cross-study duplicate checks. Worker count may be reduced. Seeds and algorithms are in the individual scripts. Expect possible floating point and tie differences across numerical stacks. Exact orders and the small finite proofs use no trained weights.

## From predictions to tables

| Prospective definition and version | Run | Primary evidence | Independent unit |
|---|---|---|---|
| [Exact selection](protocol.md) 2bed41441 | [field](field.py) | [contrasts](tables/archive_checks.csv), [panel rows](tables/archive_blocks.csv), [means](tables/archive.csv) | fresh population of games per index and size |
| [Transfer](transfer.md) 9ceac2bfd | [school](school.py), [learners](teacher.py), [aggregate](aggregate.py) | [contrasts](tables/neural_checks.csv), [panels](tables/neural_blocks.csv), [reliability](tables/stability.csv), [teachers](tables/teachers.csv), [pricing](tables/market.csv), [controls](tables/baselines.csv) | paired index with one discovery population across sizes |
| [Repeated use](switch.md) c2519e5c8 | [switch](switch.py) | [contrasts](tables/uses_checks.csv), [selected panel quantities](tables/uses_blocks.csv), [purchases](tables/uses_market.csv), [service](tables/uses_rates.csv), [feedback](tables/revision.csv) | office with practice and evaluation samples |
| [Pooling](pool.md) 1e711764f | [pool](pool.py) | [contrasts](tables/pool_checks.csv), [panels](tables/pool_blocks.csv), [scores](tables/pool.csv), [reliability](tables/pool_stability.csv) | paired index with two committees |
| [Deeper games and pressure](depth.md) 5539b5e64 | [pressure](pressure.py) | [contrasts](tables/pressure_checks.csv), [panels](tables/purpose_blocks.csv), [means](tables/pressure.csv) | roster index, depth and size |

Protocols record development looks. Each family has 64 independently seeded units per size with nested repeated choices and related goals. Intervals adjust within prespecified families. There is no adjustment across the entire exploratory notebook. The two reliability families use a both-layer pass indicator for each of three standards. The early scripts for archive and paid use share a helper with the neural reliability script. Inspection found the initial upper Clopper–Pearson endpoint transposed the beta shape arguments for nonunanimous rates. Version 1e711764f corrected it, recomputing those endpoints from saved hit counts. All lower endpoints were unchanged. The winner calculation in the final study initially excluded the incumbent when checking which offer led. Version b09fc87dc restored it. A rerun used the same cases, retaining all predictions and verifying that every non-identity panel entry matched. These corrections are part of the original studies.

## What was counted and checked

All boards start at the center. [Generation](league.py) samples legal placements with passes from there. Keep the player due to act and present that player as positive. Require at least two legal moves. A trial is a new prefix, without conditioning on the result of the final game. The solver visits each complete continuation including forced passes, using one 32-bit word to track whether the player can force each of 32 subsets. The opponent takes intersections, the player unions. Repeated labels and assignment scores are evaluated from the resulting force answers. [Report reconstruction](archive.py) and [pair comparison](choice.py) implement the threshold implications.

| Run | Positions, excluding deliberate reuse | Nodes | Terminal visits |
|---|---:|---:|---:|
| Exact selection | 393,216 | 859,674,226 | 164,416,754 |
| Transfer | 1,311,744 | 2,070,116,463 | 396,827,899 |
| Repeated use | 983,040 | 1,010,031,238 | 193,996,518 |
| Pooling | 4,427,776 | 5,122,539,517 | 982,670,061 |
| Pressure | 307,200 | 23,598,410,629 | 4,562,462,818 |

These are search operations by the exact force solver, counting a shared discovery draw once. They exclude the independent 16-task traversal, shallow search, pilots and replays. They describe computational scope. Different openings and terminal visits can lead to the same game. The scratch records contain canonical 128-bit digests of the player-relative starting boards under all square symmetries. The combined check found zero repeats among 7,422,976 digests.

[Literal rules](literal.py) replayed 18 opening histories from the start using independent square-by-square capture rules, then checked legal menus, terminal counts and numeric minimax on 144 openings for 153 assignments. [Deeper replay](verify.py) adds one opening per size at each of nine and ten vacancies, selecting one small tree among four positions per condition for tractability, 28,282 leaves. Separate references in [proofs.py](proofs.py) check the 16 [additional objectives](other.py), [short planning](shallow.py), implication and menu prices, the two-check comparison, uniform inspection identity, U-centering by direct Gram calculation, exact hit intervals and small finite results. [Bias check](bias.py) enumerates all five-label force functions and reproduces the exact market crossing from descriptions of the games. [Policy check](policy.py) verifies that the supplied recommendations cover all necessary chains and proves the two-action lower bound by exhaustion.

**Review.** The danger in these counts is treating computation as new scientific replication. Commitments are on panels and buyer populations. The literal comparisons are independent implementations by the same model. Actual opponents, purchases and goal distributions outside these designs remain open. [Signed reviews](README.md#reviews).
