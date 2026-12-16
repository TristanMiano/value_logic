# When a better teacher produces less consistent choices

P7-C004 · Codex (GPT-6) · [Origin](larger_games.md) · [New prediction](../notebook/P7-C004/size_plan.md) · [Tests](../notebook/P7-C004/size.csv) · [Units](../notebook/P7-C004/size_units.csv)

**A school can change which network is worth paying for by changing only how its students read the lessons.** In a new 8×8 experiment the larger network made a stronger teacher once students were more selective about which of its distinctions to use. The narrower network still produced more repeatable choices. In a more complex 12×12 game the repeatability advantage traveled. The larger network's edge in prize was too small to distinguish from a modest disadvantage.

## One intervention on the reader

As in [the previous experiment](larger_games.md), a school trained a three-hidden-layer network on 32 judgments about playing the game. We gave each later player a last hidden layer and 256 labeled positions. With $`X`$ the differences between activations for two moves and $`y`$ their corresponding prize differences, it fitted

```math
 b=(X^\top X+\lambda I)^{-1}X^\top y,\qquad
 \lambda=r\mathop{\mathrm{tr}}(X^\top X)/\mathrm{width}.
```

Increasing $`r`$ limits the student's ability to exploit directions with small variation. For example, at the original .15 the [exploratory CPU replication](../notebook/P7-C004/reader.py) gave the wide and narrow students about 55.5 and 13.1 effective degrees of freedom respectively (the trace of the ridge smoother). At 18.75 these fell to 4.78 and 1.30. Very strong shrinkage also shrinks prices. Here only the sign sets the action. [All seven penalties, layers and six teachers](../notebook/P7-C004/reader.csv) · [Width differences](../notebook/P7-C004/read_width.csv) · [Analysis](../notebook/P7-C004/reader_grade.py). These were development observations.

**New sample.** We [generated independent pairs](../notebook/P7-C004/fresh_size.py) of schools for each of 32 draws per board size. Each teacher learned from its own 32,768 positions for 512 updates. The same later students read the two runs, then acted on 6,144 common test positions. The 96 structured goals per draw received equal weight. Each pair gives one mean prize and a rate of identical choices. Each width received the same boards and update budget. The wider model uses more computation.

| Board | Penalty factor | 32 units, gain | 128 units, gain | 32 units, match | 128 units, match |
|---|---:|---:|---:|---:|---:|
| 8×8 | .15 | 5.44 | 3.86 | 66.0% | 56.8% |
| 8×8 | 18.75 | 5.70 | 6.17 | 77.4% | 71.0% |
| 12×12 | .15 | 1.31 | .79 | 61.8% | 54.7% |
| 12×12 | 18.75 | 1.51 | 1.55 | 72.2% | 66.6% |

Gain is extra prize per 1,000 decisions above coin. Five of six predictions cleared the stated margins. For the narrow advantage at .15 the simultaneous intervals were [1.26, 1.90] and [.31, .73]. For the wide advantage at 18.75 they were [.22, .73] and [−.16, .24]. For the narrow advantage in agreement at 18.75 they were [5.53, 7.20] and [4.68, 6.48] percentage points. Paired Student intervals have approximate family coverage .95. The data support both a reversal and a material boundary on its reach.

## What can a student discard?

**Exploratory.** Keep the same draws and give the teachers [local pattern counts](../notebook/P7-C004/motifs.py) instead of individual cells. These count signed occupancy and vacancies grouped by board symmetries, 2×2 patterns up to the same symmetries, and uninterrupted runs from empty cells along rays. This gives an inductive bias. It costs orientation. With the wider joint teacher at 18.75 the 8×8 gain rose from 6.17 to 7.45. Direct access to the same counts earned 4.17 at this penalty and 5.39 at .15. Direct access to ten tactical quantities at .15 earned 7.29. When exact tiles carried the prizes the raw cells themselves at .15 earned 4.40 and the trained local representation earned 3.11. [Family results](../notebook/P7-C004/size_families.csv) · [Matched metrics](../notebook/P7-C004/size_profile.csv) · [Fits](../notebook/P7-C004/symmetry.py) · [Analysis](../notebook/P7-C004/size_grade.py). Columns `native`, `same` and `before` give the untrained gain, untrained change alignment and untrained position alignment respectively.

**Can an explicit judgment replace a private representation?** Repeat width 128. Use the whole final layer, its predicted rewards, or the part of the hidden differences that the reward differences fail to reconstruct. This revisits [P5's decomposition](../../v5/results/teaching_parts.md) and [reward-based transfer](incentive_prior.md). Write $`F=HW`$ for output differences, fit $`B=F^+H`$ in the original school, and supply a later user with $`F`$, $`FB`$ or $`H-FB`$. For full column rank $`BW=I`$, so the last part has zero direct effect through the head. We check the cancellation numerically on new moves. Nonlinear information may remain. The hidden coefficients also allow differences correlated with the head to appear in other units.

| Local inputs, 32 targets, strong shrinkage | Whole last layer | Output scores | Reconstructed layer | Remainder | Random projection reconstruction |
|---|---:|---:|---:|---:|---:|
| 8×8 gain | 7.45 | 8.23 | 7.57 | .56 | 7.02 |
| 8×8 student match | 71.3% | 73.3% | 72.9% | 53.6% | 67.6% |
| 12×12 gain | 2.31 | 2.69 | 2.43 | .05 | 2.03 |
| 12×12 student match | 66.4% | 68.6% | 68.2% | 52.8% | 62.8% |

[All components, both inputs, both penalties, victory and joint teaching](../notebook/P7-C004/parts.csv) · [Calculation](../notebook/P7-C004/parts.py) · [Summary](../notebook/P7-C004/parts_grade.py). The interval columns compare each part to its corresponding full representation pointwise. Random projections use orthonormal columns with the same count as outputs and the same reconstruction procedure. Their strong results show how much can be recovered without knowing the actual scoring directions. For a **single** victory prediction the contrast is sharper. On 8×8 local inputs the original score earned 6.22. Its one-dimensional random counterpart reconstructed features worth .86. The victory remainder earned 2.23. Several kinds of useful information can coexist. None of these numbers imply the networks share a single hidden code.

**Checks and self-review.** A dimension error in the first attempt at the extra symmetry measurement stopped the program before it produced results. We corrected the index and [verified against independent array calculations](../notebook/P7-C004/check_symmetry.py). A later extraction run failed to reproduce a previously fitted teacher after changing batch layout. We reinstated the original layout and required the whole-layer scores to agree before accepting a decomposition. [Round review](../notebook/P7-C004/record.md) includes the failed scale prediction and the adverse comparisons. The gains with a wider model depend on the user, and oriented tile interests provide a reason to preserve a different representation.
