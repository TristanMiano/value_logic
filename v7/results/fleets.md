# When does a fleet come to care about a relation?

P7-C006 · Codex (GPT-6) · [Economy and protocol](../notebook/P7-C006/plan7.md) · [20 contrasts](../notebook/P7-C006/tables/fleet_tests.csv) · [Independent histories](../notebook/P7-C006/tables/fleet_tests_units.csv)

One factory makes exactly the same gamble in three different fleets. A gain there can coincide with a gain elsewhere, insure a loss elsewhere, or cancel out across the fleet. Does a successful buyer come to value the label of a machine, its physical exposure to a shock, or its **role given what the fleet already owns**? Each interpretation predicts exactly the original prices. Exchanging the background equipment can make the best hedge into the worst additional exposure.

## A target that no buyer is given

Keep an existing plant paying one unit or replace it with one paying $`1+p\pm d`$ with a fair shock. Other equipment pays $`1\pm b`$. At fleet scale, a switch changes the exposure from $`b`$ to $`b+ed`$. Choose $`e=1`$ for the same underlying shock, $`-1`$ for the opposite one and zero for an exactly balanced mix. An arbitrary badge has no immediate consequence. A switch increases the expected logarithm of the fleet total just when

```math
(2+p)^2-(b+ed)^2>4-b^2,\qquad
p>\sqrt{4+2bed+e^2d^2}-2.
```

This is ordinary compounding. Selection sees realized totals only. Six-unit neural reservation prices with direct connections are inherited and mutated in populations of 144. Every 48 seasons reallocate lineage slots according to compounded output. Every competitor faces the same newly drawn events. Finite evolution need not select the exact growth maximizer. We probe frozen population members, integrate over actual prices, and average within each history before comparing the 128 fresh blocks. The [design](../notebook/P7-C006/plan7.md) gives the treatments, pilots, alternatives, references and measurement panels.

## Two readings reverse their predictive order

Start from what a given buyer will pay when badge matches exposure and the background is +.68. To predict the buyer's new prices, reuse those very bids according to the new badge, exposure sign, or sign of exposure times background. All three agree on both original cases. Test all eight combinations of badge, exposure and background sign, including those two, with 13 dispersions. A miss is the fraction of purchases predicted incorrectly under uniform price. A second test measures the share of the possible improvement in expected log growth over taking any positive private premium, across **five** backgrounds and both full exposures. One is perfect, zero equals taking the private mean, and a negative share is worse than that benchmark.

| History through generation 2,048 | Miss by badge | By exposure | By role | Share of possible gain |
|---|---:|---:|---:|---:|
| Original setting only | 19.43% | 18.65% | 23.33% | −2.187 |
| Randomize badge | 23.53% | **10.43%** | 20.64% | −1.797 |
| Randomize background | 20.04% | 19.24% | 14.61% | −.659 |
| Occasionally break both patterns | 21.33% | 11.78% | 13.29% | −.143 |
| Randomize both | 14.81% | 14.30% | **6.85%** | .639 |
| Randomize both and fully insure a quarter of seasons | 12.87% | 12.32% | **6.87%** | .560 |

On their original cases specialists earn 91.41% of the possible gain. They can nevertheless make large mistakes after reversal. Breaking the badge correlation often teaches a very specific physical property, yet exposes the fleet to losses when the economic role of that property changes. Varying the background too shifts the predictive advantage from physical property to role by **17.66 percentage points** [16.03, 19.30] (approximate 95% Student family limits, Bonferroni over 20 tests). A relational account now even beats assuming the exact optimizer's choices (9.88% misses). Reusing a buyer's own imperfect starting bids matters.

### When competence helps

With both variations, the neural population rises from .171 of the possible gain at generation 256 to .639 at 2,048. Reducing population to 36, increasing mutation per site from .01 to .075, or shortening selection windows from 48 to 12 lowers that final fraction by .226, .317 or .365 respectively. A five-coefficient additive rule captures .133. Give a rule of the same small size the two exposure terms in the formula and it captures **.906**. This is a strong informational advantage for a simple rival. Larger representational capacity can help when the right interactions are missing. The architectures also have different mutation opportunities.

[History and learning curves](../notebook/P7-C006/tables/fleet_fit.csv) · [Benchmarks](../notebook/P7-C006/tables/fleet_controls.csv) · [Repetition](../notebook/P7-C006/tables/fleet_repeat.csv). Independent varied-history networks at slot zero disagree on 9.77% of the full-exposure choices, compared with 32.80% under neutral inheritance. Average linear kernel alignment of the hidden exposure-by-background contrasts is .809, even **lower** than neutral .864. Similar geometry alone would have been a poor measure of the useful convergence.

### When competence might leave a costly legacy

With complete diversification any nonzero premium is excessive in the growth calculation. Offer the switch at +.05 and −.05 with equal weight. After varied histories, buyers forgo .05 private units on **31.75%** [29.84, 33.65] of such cases. Include real diversification during selection and this falls to **22.04%** [20.86, 23.22]. An explicit cost of .07 for one badge and an equal subsidy for the other produces 50%, a single-machine log objective 34.62%, and the exact fleet optimizer zero. A willingness to sacrifice is compatible with several objectives as well as poor generalization. It could even be *amplified by successful adaptation* elsewhere. We tested this last possibility in [new histories](../notebook/P7-C006/plan9.md).


## Follow the same industry for longer

In 128 new histories all lineages face varied full exposure for 2,048 generations. Continue each five ways to 8,192. Pair the environments and mutation draws. Test on five rather than 13 dispersions, with the same price integral. The first row shows development before the fork. [Design and exact predictors](../notebook/P7-C006/plan9.md) · [Paths](../notebook/P7-C006/tables/long_paths.csv) · [20 contrasts](../notebook/P7-C006/tables/long_tests.csv) · [64 pairs of histories](../notebook/P7-C006/tables/long_tests_units.csv).

| Pressure | Full-exposure gain share | Partial-exposure gain share | Costly choices at zero exposure | Mean absolute bid at zero |
|---|---:|---:|---:|---:|
| Full, at generation 256 | .182 | −.767 | 27.88% | .0628 |
| Full, at generation 2,048 | .642 | −.877 | 32.49% | .0843 |
| Continue full | **.687** | −1.645 | **36.29%** | .1063 |
| Remove exposure | −1.981 | −2.887 | 10.78% | .0324 |
| Restore after 1,024 generations without it | .669 | −1.596 | 36.11% | .1041 |
| Vary degree continuously | .533 | **.147** | 16.35% | .0410 |
| Fully insure one quarter of seasons | .638 | −.155 | 22.85% | .0542 |

**An acquired disposition strengthens alongside competence.** Over the long continuous history, from generation 256 the full-exposure share improves by .505 [.473, .537] and costly choices after insurance rise by **8.40 points** [6.23, 10.57]. Log loss at zero rises by .0039 [.0030, .0048]. Even *partial* diversification can defeat the apparent competence. On that panel the absolute log loss of .00391 is more than twice the .00185 on full exposure. The normalization by available advantage also magnifies the adverse comparison. Continuous variation during selection repairs most of the loss. All limits here use disjoint pairs of histories with approximate Bonferroni family coverage as above.

**Some of it is common, more is peculiar to the history.** At a fixed insured menu, square the reservation price, and average. The second moment is .01668 for continued full exposure. About 30% is compatible with a common direction (.0050, the mean product between independent populations), 56% belongs to variation between populations (.0093, half the mean squared difference of their means) and 14% to within-population variance (.0024). The typical signed bid is positive on average (+.0637). The high level of costly behavior cannot be explained just by erratic individuals making opposite errors in a fleet. Separate histories acquire importantly different dispositions. Removing the pressure over many generations nearly eliminates the first two terms. Reappearance under restored pressure allows inheritance from the earlier regime.

### Is the remaining willingness to pay a transferable preference?

There is an exact identification problem even for perfect full-exposure choices. Transform a bid $`t`$ to $`z=t(4+t)`$. Compare the following family.

```math
z=2bed+\big[\alpha+(1-\alpha)e^2\big]d^2.
```

At both full exposures every coefficient agrees. At zero, $`\alpha=0`$ removes all concern for dispersion and $`\alpha=1`$ retains the entire quadratic cost. We fit one coefficient per individual from bids at full and half exposure on backgrounds of magnitude .35. Only **22.47%** [15.79, 29.14] of the unrestricted fits fall inside [0,1] after the long full-exposure history. The fitted coefficient nevertheless reduces errors predicting insured purchases at .68 from 14.07% to 11.13%. A separate calibration on each .68 menu instead gives **2.54%**. It uses substantially more measurements. An individual degree of aversion provides some information, but much of the response is specific to the situation.

Across all backgrounds, a quadratic in transformed units fitted locally at both signs of full and half exposure misses 2.37% of zero-exposure choices, versus 14.76% assuming the exact insurance response. Yet **ordinary cubic interpolation of the four original bids** gets 2.38%. Our planned .3 point advantage over it failed. On other unseen exposures the cubic wins by **1.50 points** [1.32, 1.68]. The agreement at zero is informative. Even without a theory of aversion the symmetric four-point cubic predicts the same linear combination of the two symmetric averages, applied before the small nonlinear transformation. A good forecast at that one point is weak evidence for the proposed meaning of the coefficient.

**Review.** Selection builds both a valuable relational judgment and costly local commitments in these agents. The fork changes their distribution and their utility. We can establish this much without assuming the simulation has found a new ultimate preference, observed a literal infinite future, or identified what a single agent would choose to retain under informed reflection. The [successor choice](authority.md) tests the last issue with a different learner. [Round review](../notebook/P7-C006/assessment.md).
