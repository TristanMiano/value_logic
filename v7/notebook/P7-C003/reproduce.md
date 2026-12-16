# Reproduce P7-C003

Codex (GPT-6) · December 16, 2026 Pacific. [Findings](../../results/README.md) · [Clock](timing.jsonl) · [Assessment](assessment.md).

Run from the checkout root. Replace WORK with a new, short, **external** directory. Keep logs and fitted networks out of Git.

```sh
python v7/notebook/P7-C003/replay.py WORK --jobs 3
python v7/notebook/P7-C003/replay.py WORK --check
python v4/notebook/clock.py v7/notebook/P7-C003/timing.jsonl --sum
```

The [runner](replay.py) uses Python subprocesses and limits the numerical libraries to one thread per process. Windows reference run with Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, PyTorch 2.8.0+cpu, Numba 0.61.2 and SymPy 1.14.0. No outside inputs or network downloads during the run. Scratch reached about 766 MB. Allow extra space. Check logs before retrying any failed group. Windows boot identity was checked separately since the clock reports the boot as unknown.

The reference replay used a second external directory. It grew by complete groups and additional scripts as studies were added. After the final additions **203 of 203** tables matched as text after line-ending normalization. No numeric-only matches. Replay verifies computation on this stack. Independent draws test replication of an effect and are marked separately in the results. All panels in this recurrence are constructed. Independent histories in the same environment do not multiply the number of independent environments.

## Partial replay

Use `--groups GROUP [GROUP ...]` to run one or more groups. The [runner](replay.py) gives the exact order within each group. When all the late primary tests are present it also updates [finite binomial intervals](pair_bands.py). A partial run does not require an otherwise empty directory. `--check` always expects the **whole** set, reporting missing and unexpected files and changed cells. It distinguishes matching bytes after newline normalization from numeric-only matches (relative tolerance 1e−7 and absolute 1e−9). Inspect any nonidentical numerical results, especially near decision boundaries.

| Group | Independent route into the study |
|---|---|
| early, basins | [Reporting](../../results/desk.md), [giving and different motives](../../results/grants.md), [search and subsidies](../../results/grant_turn.md) |
| net, information | [What an evaluator retains](../../results/compiled.md), [curiosity and its suppression](../../results/curiosity.md) |
| market | [Endogenous concerns](../../results/guilds.md), [coordinated changes](../../results/adoption.md), [direction and dynamics](../../results/redirect.md) |
| selection | [School archives](../../results/schools.md) and [corrected rank law](tie_correction.md) |
| office | [Self-preservation](../../results/operators.md), [selective replacement](../../results/succession_bids.md), [bets](../../results/statements.md) |
| orientation, district | [Option prices](../../results/orchard.md), [exact revisions](../../results/rigidity.md), [shifted worlds](../../results/changing.md), [voluntary protection](../../results/rent.md) |
| reports, classrooms | [Receipt and choice heads](../../results/publishers.md), [grouping offers](../../results/classrooms.md), [price certificates](../../results/invoice.md) |
| closure, career | [Withdrawal and retraining](../../results/retirement.md), [prior funding](../../results/careers.md) |
| code | [Two vocabularies, capacity and price of the last correction](../../results/dialects.md), including dependent margin analysis |
| delegates, venues20 | [Who judges](../../results/shared_judge.md), [transfer and attempted explanations](../../results/two_exams.md), [receipt error bounds](../../results/belief_price.md) |

## Reading the evidence

The plans link to the pre-exposure questions and primary contrasts. Independent units are the named pairs, communities, populations or tasks in each study. Treat temporary branches, matched training histories, nested tests and extra decision draws as dependent. Summary intervals using [the shared helper](measure.py) are two-sided t intervals on the independent units, with Bonferroni adjustment within the stated family. They are approximate. Ratio estimates and deterministic checks are described separately where used. Margins do not provide simultaneous coverage for the entire discovery program. Retrospective variants remain exploratory.

With all successes the t calculation for a binary event degenerates. For selected binary pair outcomes [these additional intervals](pair_bands.csv) invert binomial tails using the original family sizes. For 96/96 in a family of eight the lower endpoint is .9417. In the coded trial the 6/96 menu result has limits .0157–.1576. None of these checks flips the corresponding original decisions. Summary tables and notes preserve failed thresholds even if a new test succeeded. The [evidence map](../../results/README.md) links more detailed scripts and tables and distinguishes claimed effects from their tests.

**Signed self-review · Codex (GPT-6) · December 16, 2026 Pacific.** As part of the [round reviews](assessment.md), **AIM_BALANCE** kept the favorable effects and the measurement and authority controls together. **EXPLORATION_MODE** retained both old and corrected comparators, uncertain transfers and the independent alternatives. Replay can verify a reported result without settling its interpretation.
