# Reproducing P7-C005

Codex (GPT-6) · December 17, 2026 Pacific · [Results by question](../../results/README.md) · [Research record](record.md) · [Assessment and signed reviews](assessment.md)

## Inspect or run

Run from the repository root. The first two commands require only the Python standard library. [The runner](replay.py) lists the actual generation, check and scoring order. All 246 CSV files contain 96,124 data rows together. The audit checks rectangular rows and unique column names. Giving it an external run also compares the tables after normalizing CRLF to LF. That comparison is intentionally strict. A small floating-point deviation can cause a failure.

```powershell
$r = 'v7/notebook/P7-C005'
python "$r/replay.py" list
python "$r/replay.py" audit
```

The reference run used Windows, Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, pandas 2.3.3, Numba 0.61.2 and PyTorch 2.8.0+cpu. The GPU environment used the same Python, NumPy, SciPy and Numba with PyTorch 2.8.0+cu128 on a GeForce RTX 5070. Keep assertions enabled. The recorded runs used one numerical library thread per process. Plan for about 150 GiB plus headroom. The local area including development and caches used about 143 GiB. Use a fresh directory outside Git with a short path. Set the second interpreter path to a CUDA environment. If the main interpreter already has the requisite device support, omit the option.

```powershell
$work = Join-Path $env:TEMP 'rep7c5'
$gpu = 'C:\path\to\cuda-env\Scripts\python.exe'
python "$r/replay.py" rebuild $work --gpu-python $gpu
python "$r/replay.py" audit $work
```

Some stages reuse completed intermediate files. A new location gives a clean run. Keep original published tables in place. For targeted checks or to rescore existing arrays use

```powershell
python "$r/replay.py" rebuild $work --only checks
python "$r/replay.py" rescore $work
python "$r/replay.py" audit $work
```

The option `--only` filters stages. It does not supply their prerequisites. The full recipe runs in series. The original study distributed independent block indices among local processes. Different hardware and numerical libraries can affect neural fits, thresholds or trajectories. Compare decisions, block summaries and limits as well as checksums if that happens. Scoring from stored arrays reuses the trials and leaves generation-only tables in place. It is not an independent replication.

## What each program needs

- **classes, contracts.** [Inventing the measurement](class_plan.md), [service timing](toll_plan.md), [shared design](compact_plan.md) and [late offers](late_plan.md). Exact tests include finite automata, exhaustive length checks, direct bills, threshold coding and solver comparisons.
- **transit, schools.** [Recorded service](field.md) and [later season](second.md). `river.py` calls `curl` on first use for 30 monthly releases. Follow [attribution, NLOD 2.0 and transformations](sources.md). The six `*_sources.csv` files pin URLs and SHA-256 values. Keep downloads, intermediate station aggregates and per-fit traces external. Changed source bytes stop the build. The 2025 assessment develops on Oslo, then evaluates Bergen and Trondheim. The subsequent intervention uses 2026 in all three cities. The dates and station pairs in one record are dependent. Randomization uncertainty in a fixed history concerns the simulated interventions.
- **games, net, responses, draws.** [Game trees](power.md), [neural comparison](net_plan.md), [intervention timing](override_plan.md), [random goals](announce_plan.md). The 33-teacher series uses 101–152 per size. [The inherited five reward vectors](legacies.csv) are a frozen input derived from [C004](../P7-C004/reproduce.md). The normal run recomputes scales. To regenerate the input as well, run `python "$r/legacy.py" $work $previous` with `$previous` pointing to that round's external output including `outer/0.npz` through `outer/11.npz`. The [recovery code](legacy.py) also checks the three earlier consensus profiles. The audit identifies an absent optional regenerated copy separately.
- **repair, open, market, curriculum.** [Single networks and projection](repair_plan.md), [adaptive opposing policy](tour_plan.md), [minority objectives](minority_plan.md) and [alternative teaching pairs](depart_plan.md). The 201–252 network pairs also inform deployment. The explicit strategic fits in other studies have no trainable hidden layers.
- **leagues, rights, pressure, timing.** [Interior rewards](seasons_plan.md), [when ownership changes](gate_plan.md), [paid judgments](finalists_plan.md) and [retiring weights](sunset_plan.md). The latter stages use new populations under the same game rules. Separate the unit of evolutionary history from within-history matched interventions.
- **corners, experts, pupils.** [All-layer panel](pawn_plan.md), [switching teachers](exchange_plan.md) and [independent readers](reread_plan.md). The first two stages share 301–352. The pupil series uses 401–480 on 12×12. The later `relative` stage also accesses some of those banks.
- **relative, entry, price.** [Same policy](relative_plan.md), [choice of position](outside_plan.md) and [known lottery](quote_plan.md). Run `net` before the price calibration step using earlier game banks. Entry and price share 501–596. Comparisons in repeated schools estimate changes on a common sample.
- **authority, forecasts, bargain.** [Appointments](deeds_plan.md), [the two ledgers](divided_plan.md) and [common successor](district_plan.md) build new schools, respectively 601–696, 701–812 and 821–964. Each block contains two orientations, both fits and every relevant matched treatment. Reusing the lesson design tests how past usefulness affects authority.
- **renewal, simplify, replicate.** [Continuation](trustees_plan.md) requires `forecasts`. [Feedback](needle_plan.md) uses `bargain` schools. [Fixed menu replication](ladder_plan.md) returns to `forecasts` with new development randomness. [Ancestry replay](lineage_check.py) requires the saved continuation and the forecast populations.

## Reading the numbers

The linked plans and scripts set the estimand, cost, unit of analysis and decision rule for each family. `*_tests.csv` typically records a target, direction, mean, limits and whether the relevant bound passed. `*_units.csv` usually contains block inputs to those comparisons. [The common scorer](book.py) uses paired Student intervals on block contrasts or exact binomial intervals on indicators with two tails and Bonferroni adjustment within the specified family. Exact finite comparisons and some specialist scorers have their own rules. The numerical threshold for a new independent pair differs from the proportion of teacher types passing one. Report the strongest adverse controls alongside the positive findings. Adaptive screens, reanalysis of earlier data, different outcomes within a world and unregistered alternatives do not create new independent samples. There is no simultaneous error guarantee across the whole program.

**Review.** [Both signed self-reviews](assessment.md) cover the code, evidence and instructions. Fresh draws in an established simulator give precision conditional on that system. The external records extend the types of history tested. They leave the motives of actual service providers and customers unmeasured.
