# Verify a doubtful judgment or a trustworthy one?

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Design before scoring](../notebook/P5-C002/label_plan.md) · [Replay](../notebook/P5-C002/label_value.py) · [Repairs](../notebook/P5-C002/label_repair.py)

A doubtful decision is a natural one to correct. A highly reliable judgment can be a better one to use for establishing **what the rest mean**. The [single-verification result](one_truth.md) suggests this second use. Here we test a distinct mechanism for a common ambiguity, with a strong control in which that ambiguity is absent.

Consider two systems using binary verdict codes. There may be uncertainty about whether the successor's code agrees with the predecessor's. Suppose the office can verify one entry against a trusted reference **in the successor's code**. It can amend that decision and use what it learns on later work. What is this option worth? When should a check on one item change many others?

## Proposition 96 · Which case should settle the mapping?

Use signed labels. Given the old votes, the working model gives reference sign $`y_i`$ conditional mean $`z_i`$ and makes the labels independent. The target is $`K y_i`$. A common independent sign $`K`$ has prior mean $`d\in[0,1]`$, so reversal probability is $`(1-d)/2`$. The provisional bid at uniform fees for a payment on a positive target is $`(1+d z_i)/2`$.

Choose one case from a current panel. A verification settles it exactly. Other current decisions remain fixed. There are $`h`$ subsequent uses drawn uniformly from a disjoint pool without feedback. Put $`V`$ equal to the mean squared score in that pool. The expected extra earnings from checking case $`i`$, with $`v=z_i^2`$, are

```math
 \frac18\left(1-d^2 v+
 h V\frac{v(1-d^2)^2}{1-d^2v}\right).
```

At a known mapping take the second term in the gain, for the later uses, to be zero. To prove the formula, observing verdict $`b=K y_i`$ updates the mean of $`K`$ to $`(d+b z_i)/(1+db z_i)`$. Its expected squared change is $`v(1-d^2)^2/(1-d^2v)`$. Each future squared score multiplies this improvement. The immediate check removes variance $`1-d^2 v`$. All signed improvements convert to earnings by dividing by eight.

The expression is convex in $`v`$. One of the **two extremes** is optimal. For distinct smallest and largest squared scores $`l,u`$, and $`0\le d<1`$, choose the most confident if

```math
 h V(1-d^2)^2 > d^2(1-d^2 l)(1-d^2 u).
```

Otherwise the least confident is at least as good. This gives a potentially large reversal using only the number of future uses and two available score levels. A direct implementation of [expected future error reduction](https://groups.csail.mit.edu/rrg/papers/icml01.pdf) with the same model can make the same choice by evaluating every candidate. The result is the explicit decision boundary and a test of its assumptions. [Earlier work on bird annotations](../../v4/results/R4_choosing_gold.md) changed the identities of many checks with little difference in earnings between two horizons.

## Human judgments, with a modeled change of convention

Use [Snow et al.'s published tasks](https://aclanthology.org/D08-1027/) and [archived judgments](https://github.com/pmaglione/crowd-datasets/tree/3efbceb525a13685355fd3d306b7ce1453302eb9). The entailment task has 800 items, ten votes each, from 164 readers. The event-order task has 462 items, ten votes each, from 76 readers. We use the released reference verdicts as targets. The votes and references are historical. The mapping risk, allocation of a single verification, fees and future business are constructed. In particular this is **not** evidence of a code reversal in these archives.

[Design fixed in `a6b378a7`](../notebook/P5-C002/label_plan.md). Draw 4,096 panels of twelve per task, use all other items for future business, and integrate over both mappings, prices and future requests. Estimate signed scores from votes alone. The primary reader fits one symmetric reliability per worker using a regularized [one-coin model](https://jmlr.org/papers/volume17/14-511/14-511.pdf#page=13). The alternative averages signed votes. Details and initialization are in the design. No reference labels enter the fits. These are working scores whose calibration is tested by the earnings.

### The four directional predictions

At 10% reversal risk the primary reader selects the most confident case on every panel with 16 later uses. All entries below are extra earnings over leaving all bids unchanged. The last column includes the immediate correction. Verification costs have yet to be subtracted.

| Task | Check | Immediate gain | Per later use | Model expects, total | Realized, total |
| --- | --- | ---: | ---: | ---: | ---: |
| Entailment | Least confident | .1359 | −.0209 | .4098 | −.1987 |
| Entailment | Uniform | .0665 | .0134 | .6877 | .2803 |
| Entailment | Most confident | .0450 | .0329 | .7318 | .5708 |
| Event order | Least confident | .1224 | −.0315 | .5673 | −.3813 |
| Event order | Uniform | .0625 | .0153 | .7308 | .3066 |
| Event order | Most confident | .0508 | .0272 | .7493 | .4860 |

On **both** archives, the least confident choice wins immediately, and the most confident wins with 16 later uses. The high-minus-low differences are −.0909 and +.7695 on entailment, −.0716 and +.8673 on event order. Paired standard errors from panel draws are .0017, .0200, .0020 and .0331 respectively. They measure numerical sampling variability conditional on the archives. The same items recur, so this does not estimate generalization to other populations.

**Correct direction, wrong price.** At a fee of .60 for verification the primary model would buy the most confident check on every sampled panel, losing .0292 and .1140 on average respectively. For the least confident case, applying the result to other judgments destroys even the immediate gain. Mean absolute scores on those cases were .7165 and .8378, suggesting about 86% and 92% correctness under the model. Their observed directional accuracies were just 64% and 69%. A surprising verdict on a difficult item can be local evidence of a mistake. Treating it as strong evidence about the common mapping is expensive. These observations diagnose overconfidence. They do not identify a unique source of dependence among readers.

### Rivals and controls

* **Simple vote average.** The same change of preferred case holds. With 16 later uses, high versus low gains are .4178 versus .1332 on entailment and .2559 versus .1514 on event order. Its unverified bids are weaker. For the full 28 decisions, the primary reader with high-confidence verification beats blind half-price bids by 2.2073 and 2.2374, compared with 1.7302 and 1.6712 for the vote reader.
* **Conventions already known.** No change to future bids is justified through this channel. The least confident case wins by .1420 and .1119 respectively. The primary reader's initial gains over blind bidding with known mapping average .09128 and .09774 per use across the archives. For 28 uniformly sampled uses this amounts to 2.556 and 2.737 **without buying any label**. Retaining a reliable translation can be more valuable than trying to infer one. At a completely unknown fair mapping, the high-confidence choice instead wins over the low by 1.829 and 1.538 across 16 later uses including the current correction.
* **Fix the one item only.** Simply keeping the primary reader's original later bids when the least confident item is checked preserves .1359 and .1224. This is better than transferring the full correction.

### What repaired the mistake?

After seeing the contrast we tested weaker updates on the **same chosen cases**, keeping initial bids and every later item's individual score fixed. Use either the signed vote mean for $`z_i`$ in the mapping update alone or $`\tanh(\beta\,\mathrm{arctanh}(z_i))`$ with one [temperature scaling](https://proceedings.mlr.press/v70/guo17a.html) coefficient chosen by log loss on the **other** archive's reference labels. The fitted multipliers are .24757 for use on entailment and .35466 for event order.

| Update for the common mapping | Entailment, low | Event order, low | Entailment, high | Event order, high |
| --- | ---: | ---: | ---: | ---: |
| Original | −.1987 | −.3813 | .5708 | .4860 |
| Vote strength only | .1679 | .1800 | .3501 | .2103 |
| Calibrated on other task | .1758 | .1512 | .5639 | .4911 |

Both repairs restore a small positive contribution from **later** uses after a doubtful check. The simple vote rule needs no extra labels but also reduces useful updates on reliable items. Borrowing calibration largely preserves the gains on the latter. This is an exploratory comparison across two tasks, without a fresh confirmation set. It separates two objects of judgment. One may rationally amend an answer while assigning very little weight to that correction as a lesson for other decisions.
