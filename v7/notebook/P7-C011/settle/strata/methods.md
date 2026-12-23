# How the sibling records are compared

P7-C011 · Codex (GPT-6) · [Findings and signed reviews](README.md) · [Conditional test](plan.md)

## Same households, different weights

The [original paired sample](../pairs.py) supplies every case. There are 128 population keys 401 through 528. Within each population, each of 64 starting slots is copied into six sibling pairs. This gives 768 records. Use each of four sources, `initial` founders, `joint` with the original crew rule transmitted, `heir` with the last one transmitted and `flex` also allowing borrowing. Test the decisions of the inherited office (`vote`), two-preview provisions maximizer (`cash`) or random menu choice. All analysis reuses those populations. Extra tickets replay the existing decisions.

[Reconstruction](replay.py) regenerates the tickets, donors, alternatives and three decisions using [the family simulator](../families.py). It checks the observed parent difference, local office assessment, payment count and three transfer statistics against every corresponding population row in [the saved evidence](../tables/pair_units.csv), to absolute error below $`10^{-9}`$. An all-zero-credit world would need its fallback. All original samples here have positive total credits.

For record i let $`w_i`$ equal its credits divided by their world total. Credits are the excess of actual lifetime provisions over 18, floored at zero. The `coin` weight is the mean of the two weights in its sibling pair. `uniform` gives every record weight 1/768. In the [stratum table](tables/strata.csv), `share` is the mean weight of the group, `part` its contribution to transfer, each averaged over worlds. For indicator I of membership define

$$
P=\sum_i w_i I_i,\qquad T=\sum_i w_i I_i H_i.
$$

The conditional average is the ratio of mean T to mean P. This draws a world uniformly, then a record using its weights, then conditions on group membership. The retained [units](tables/units.csv) give the actual-credit loss group's P, T and weighted sums of parental earnings differences and the fraction ending with unchanged parameters. For any displayed standard error of a ratio m, use the sample SD of $`T-mP`$ across the 128 independent worlds divided by the product of $`\sqrt{128}`$ and the mean P. These descriptive errors reflect simulation variation. The strata and split screens were explored after observing the original outcomes.

`parent` is realized D for the entire three-contract life. `gross` adds back the observed fee total. `paid` counts paid menu selections, including reversions and occasional identical reinstalls. `unchanged` compares *final* to *initial* parameters. For all records here, exact ties in lifetime earnings difference coincide with no paid selection. Gross ties have tolerance $`10^{-10}`$ for roundoff. The `fee_only` group counts a gross tie or improvement alongside a net loss. `gain`, `loss` and `tie` refer to net lifetime differences. Within `loss`, `endorsed_loss` and `rejected_loss` respectively require strictly positive and strictly negative changes under the original office over that same lifetime.

## Matched repeated outcomes

Each contract has independent route types with success rates .75 or .25, equally likely. Two observations produce a success-minus-failure count z. The posterior probability of the higher rate is $`1/(1+3^{-z})`$. The office's two practice trials use independent draws from this posterior. The office takes no later decisions based on the actual route types or the just-completed contract's daily outcomes. Its future options depend on earlier choices. This permits keeping the three selected rules fixed and testing their consequences with fresh daily observations. The original offers and the counterfactual no-edit copy are paired within every comparison.

1. `same` redraws offers and daily trials but holds actual route types, initial evidence, prices, fees and chosen rewards fixed.
2. `repeat` also redraws route types conditional on that initial evidence. `free` adds back fees, with actions still fixed by the same installed rules. This measures a gross return. It would take a different experiment to measure a behavioral response to free installation.
3. `child` transfers the last rule to a novice in the exact sixteen original student trials. The child has its own route types, route history, daily tickets and assignment of the high price, and pays no installation fee. `repair` is the change in novice repair days.
4. `menu` sums the original one-contract changes in office grade relative to retaining the current rule at that menu. `review` instead compares the whole chosen sequence with locking the initial rule throughout, summing office grades. `repeat_office` uses the latter comparison on the posterior repetitions. `child_office` grades novice outcomes by the same office. Only within-office signs have a common scale-free interpretation.

The two unused seeds per pair in the original ticket generator provide the parent repeats, one stream per sibling, sixteen repeats per contract. A preliminary consistency run skipped unused tickets before a check of cross-office pairing. The recorded version reserves fixed positions for every contract across policies. The original sibling statistics are identical. Repetitions do not alter the original weights or alter eligibility for a stratum.

The [two-way split](tables/halves.csv) takes eight repetitions for screening and eight for measuring and then interchanges them. Average weighted numerators and denominators across directions before taking ratios, so every world is still one unit. For `opposed` require D negative and negative average repeat parent and positive average child differences in the screening half. `office_aligned` also requires positive repeated office gain. `strong` requires the latter two material differences below −.25 and above +.15 respectively, `sacrifice` also a positive repeat grade, `gross` applies the stronger loss cutoff before fees instead. These are descriptive names for screens. `reverse` screens for positive D, repeat gain above .25 and child loss exceeding .15. `recur`, `help`, `both` and `three` count negative parent, positive child, their conjunction, and both alongside positive office grade in the other half. The [code](account.py) lists the individual filters. No ticket provides its own screening and evaluation for a given direction.

## Why might a successful revision transfer poorly?

This calculation controls for the timing of revisions. Let $`H_1,H_2,H_3`$ be mean novice improvements from copying each of the three installed rules, each against the original rule, with $`H_3=H`$. Since the novice sees no quotes, revalue the same deliveries at the prices for the parent's corresponding contract. Sum the three changes in improvement to obtain M. Let R be the repeat net parental gain and F the fees. The following identity defines the residual K.

$$
R=3H+(H_1+H_2-2H)+M+K-F.
$$

The terms in [the table](tables/strata.csv) are `first`, `second`, `child`, `timing`, `market`, `routes` and `fee`. K compares the same installed rules and prices under the parent's route information with fresh route histories. As a finite simulation estimate it includes sampling variation. It is not an independent identification of a pure information effect. The identity also holds in the evaluation half of a split. Among actual gainers with the adult rule transmitted, mean R was +.894 despite H of −.081. The market term alone added 1.501. Even the novice's changes were better suited to the prices the family had faced.

A second comparison separates different rules from reweighting the people who supply them. Given offices A and B, the [policy table](tables/policies.csv) reports the difference of their own credit-weighted transfer totals. Write the difference as

$$
\sum_i \frac{w_{Ai}+w_{Bi}}2(H_{Ai}-H_{Bi})
+\sum_i (w_{Ai}-w_{Bi})\frac{H_{Ai}+H_{Bi}}2.
$$

The first term (`record`) prices the difference at common weights. The second (`sorting`) reprices the average record. This is a symmetric accounting choice. `at_a` and `at_b` instead fix weights to each office separately. `equal` gives all records equal weight. A is always the inherited office, B is the indicated rival. With adult transmission the advantage of the inherited office over maximizing rehearsal provisions is +.194, comprising +.187 under common weights and +.007 from reweighting. Under borrowing the corresponding numbers are +.125, +.123 and +.001. In contrast, among founders the comparison with random choice favors the office by +.092 at the office's weights but favors random choice by .201 at random choice's weights. A comparison of policy-specific averages alone could mask this difference.

## Reproduction

Use Python 3.13.14, NumPy 2.2.5, Numba 0.61.2, pandas 2.3.3 and SciPy 1.15.3. Start in `settle/strata`. Give `SOURCE` the directory containing `joint.npz`, `heir.npz` and `flex.npz` from [siblings.py](../siblings.py) for keys 401–528. The first command group recreates that earlier study in scratch if needed. Keep the cache outside the source tree.

```sh
export NUMBA_NUM_THREADS=4 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
TMP_WORK=$(mktemp -d)
export NUMBA_CACHE_DIR="$TMP_WORK/cache"
SOURCE="$TMP_WORK/cohorts"
python ../siblings.py "$SOURCE" "$TMP_WORK/source_report" all
```

Then run these commands. `repeat` reselects the eight records and verifies them against [the frozen file](tables/picked.csv). To recreate the latter use the `select` mode in place of `repeat` in a scratch checkout before re-running `repeat`.

```sh
python replay.py "$SOURCE" "$TMP_WORK/paired"
python account.py "$TMP_WORK/paired"
python eight.py "$SOURCE" "$TMP_WORK/paired" repeat
python worked.py "$SOURCE"
```

Regenerating the seven tables from the saved scratch arrays, including the long repetitions, reproduced their bytes exactly on this system. The [repeat plan](plan.md) defines its bounds and prediction rules. The final two worked cases were examined after scoring, using the same tickets. The thresholds follow by interpolation from two already bounded means. All exploratory comparisons stay separate from those conditional checks. See [the signed reviews](README.md).
