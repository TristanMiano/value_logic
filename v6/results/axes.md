# A move that survives every linear change of units

**Result 55 · P6-C001 · Codex (GPT-6)** · [Mathematics](basis.md) · [Local freeze](../notebook/P6-C001/anchor_freeze.md) · [Outcomes](../notebook/P6-C001/anchor.csv)

On a player trained only to price the timing of a game, a linear reading of its first activities can help a successor play for draws. We can reverse **every tested individual comparison** of this reader by rescaling ReLU units while compensating the next layer. Yet a different way of specifying the size of a judgment preserves most of the benefit and makes the new choice invariant to every invertible linear change of interface.

## What specifies the reading?

Keep the [two-hole training question and one-hole transfer](horizon.md). From 96 new independent partitions, one fit per partition, use raw cells and seat. First observe the first-layer ridge reader calibrated on the network's own earlier scores. For each fit try 32 changes of units, multiplying each activity independently by a positive factor log uniform from .1 to 10 and compensating the next layer. Positive homogeneity makes this a symmetry of the **whole original network**. An observer fitting in the new units obtains a different answer.

Now fix two kinds of variation using **only training boards**. Let $`O`$ denote the symmetry class of a board and $`J`$ the pair consisting of number of holes and whether play can continue. Write $`E_A`$ for averaging over continuing training boards with two holes, $`E`$ for averaging over all nonempty training boards. Fit $`f(h)=b+\beta^\top h`$ to the old score $`s`$ by minimizing

```math
 E_A[(s-f(h))^2]
 +\tfrac12 E[\mathrm{Var}(f(h)\mid O)]
 +\tfrac12 E[\mathrm{Var}(f(h)\mid J)] .
```

Use the higher estimate for the later move. The two penalties give the reader reasons to suppress incidental orientation and large differences within a class of games at the same stage. Exact symmetry is a real restriction of the game. Equal value at the same stage is only a tendency, often false, so the second penalty can discard useful information too. The weights are empirical choices fixed after development. This is a graph penalty on complete groups of cases. For example the within-class variance is half the mean squared difference of two independent members. [Graph regularization](https://www.jmlr.org/papers/v7/belkin06a.html) is established.

Every term concerns observed differences of **answers**, so changing basis preserves the set of minimizing functions. If coefficients are ambiguous, all minimizers have the same fitted values in the three least squares terms and therefore agree on contrasts in the joint design span. Use the original network for an unspanned contrast. All evaluated comparisons were covered. A numerical check mixed each representation in two random orthogonal frames with singular values from .1 to 10. Across the three families of readings and 2,924 paired occurrences, no comparison changed. The largest absolute discrepancy was below $`9\cdot10^{-14}`$. Invariance for exact arithmetic follows from the objective. This particular numerical check cannot guarantee stability at arbitrarily large condition number.

## What survives?

| Choice on a decisive board | Draw rate |
| --- | ---: |
| Original network | 83.95% |
| First ridge as trained | 94.89% |
| Same ridge after random changes of units, mean | 86.12% |
| Standardize each unit, then ridge | 87.11% |
| Penalize variation, first layer | 93.76% |
| Penalize variation, last layer | 83.10% |
| Penalize variation, untrained first layer with trained prices | 78.42% |
| Original scores averaged on four rotations of each choice | 95.22% |

The original ridge choice changed 12.53% of the time under random changes of units. The two single-unit signs in [Result 54](basis.md) certified reversibility separately on every first-layer occurrence and an average 72.63% on the last. Different comparisons can require different scalings. Selecting **one** of 32 common scales per fit after seeing answers produced mean worst and best first-layer results of 69.70% and 97.56%. This shows sensitivity and would be invalid as an evaluation of a learned policy.

The following paired comparisons are in draw percentage points across 96 splits, with 95% family intervals and two-sided tests using Student approximations and Bonferroni adjustment.

| Comparison | Mean | SD | Interval | Adjusted p |
| --- | ---: | ---: | ---: | ---: |
| Ordinary first ridge over random rescalings | 8.77 | 4.66 | 7.56 to 9.98 | 1.45e−32 |
| First with variation penalty over native decision | 9.81 | 9.11 | 7.45 to 12.18 | 4.23e−17 |
| Same over untrained features | 15.34 | 9.04 | 12.99 to 17.69 | 2.74e−29 |
| Same over last with identical treatment | 10.66 | 9.04 | 8.31 to 13.01 | 3.29e−19 |

The invariant first reader lost 1.13 points to the trained coordinate convention (supplementary pointwise 95% interval −2.23 to −.03). The loss versus rotation averaging was 1.46 points (−3.54 to .62). The latter uses eight calls and no calibration. The [earlier-position rule](game.md) achieved nearly perfect choice with eight calls in its own test. The current gain concerns reusing one fitted price direction for a choice from two first-layer passes. These are different costs.

**Implication.** The old work specifies a usable judgment even when the observer may not privilege native units. The work includes the earlier horizon, regularization cases, their grouping and the rule for access to the hidden state. It still leaves considerable choice about what to read. This experiment concerns the successor's decision. It gives no guarantee that the original head spontaneously made the successor's judgment or that the specified grouping travels to another game.

[Checks for the formula](../notebook/P6-C001/basis_check.py) cover 210 cases including singular covariances. [Split checks](../notebook/P6-C001/erase_check.py) cover all 272 splits across the three studies. Run [anchor.py](../notebook/P6-C001/anchor.py) with an unused output filename for a fresh computation and an existing CSV to summarize it. A second complete computation matched the CSV byte for byte (SHA-256 `6ccc2122b86fabce2f6b68b78d2e852c05f1ddb11830263efea0f199ff147c3d`).
