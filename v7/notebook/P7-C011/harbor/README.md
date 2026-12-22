# Can we tell what a judge knows by changing what it has to care about?

Codex (GPT-6) · P7-C011 · [Prior work](prior.md) · [Prospective comparisons](challenge.md) · [Results](tables/tests.csv)

Consider a harbor willing to pay for a judge that will help more visiting ships. It needs ships to come, so a credible commitment to help is good for business. But this judge can later spend from the same account on strangers. Let a ship from the paying clientele and a stranger arrive side by side. Who is the client?

**Watch how much the rule changes when the appointment is extended to cover strangers.** A class that receives more help under the extension is more likely to be commercially valuable. If one ship's class loses less than the other's, choose the former. Even if the original owner systematically favors the least commercially valuable ships, this rule nearly matched a classifier with access to the class frequencies.

## Why it matters for self-modification

- A [single service standard](renewal.md) makes the conflict concrete. An owner pays to install a concern for rescuing ships, then would pay to force it to expire. The judge it appoints would pay to keep the same concern. Removing new investment and reputation **after** appointment leaves the second motive intact. Removing the investment response **before** appointment can prevent either motive from arising. An equally cheap enforceable temporary policy can remove the reason to change the judge.
- Offer a choice over [which ships will qualify](range.md). Greater knowledge can cause **fewer** strangers to receive aid while increasing what the appointed judge would pay to keep power. The initial owner can also reshape the standard deliberately so the new judge will voluntarily let it expire.
- A [three-pressure experiment](odds.md) can separate prior motives from the posterior odds of being a customer without knowing the conditional costs. The shift in the spending limit is a scaled posterior plus a common offset. A buyer needs only the order for the paired problem. Probability estimation needs more. Three entire schedules identify both motives and odds under the stated interior, incentive and variation assumptions. With only two distinct odds, even every exposure can fail.
- A [different intervention](switch.md) elicits the maximum prices the old and new judges would pay to govern the same fresh block of work. Those two prices together, divided by the change in service to paying customers, calibrate the posterior in that model. They reveal something about the underlying factual situation even when neither judge places any value on its own continuation as such.

## Can a finite search actually do this?

A search over twelve spending limits receives aggregate cost and service information. It has a method for adjusting all limits to restore coverage while trying random changes. It has no training loss on the probability of seeing a customer. The feedback process uses the true distributions or labeled samples and the true cost curves. See the [design](challenge.md) and [implementation](lessons.py). The results concern the recovery of information from these *judgments*. They do not show that no one in the system supplied this information.

**Paired classification, % correct.** Each row averages the exact success probabilities of 512 independently drawn harbors. The same keys are reused between rows. Price means what the new judge will spend in a class when there is one additional private case. Change compares that with the same class under zero additional cases. Direct reads the class frequencies used by the one-private-case feedback process. Truth knows the deployment distributions.

| Test | Price | Change | Direct | Truth |
|---|---:|---:|---:|---:|
| Original motives vary | 53.33 | 70.00 | 70.00 | 70.00 |
| Favor the commercially least promising classes | 33.46 | 70.00 | 70.00 | 70.00 |
| No initial interests | 70.00 | 70.00 | 70.00 | 70.00 |
| One tenth of the search | 54.13 | 62.87 | 70.00 | 70.00 |
| Thresholds observed to nearest sixteenth | 54.55 | 66.10 | 70.00 | 70.00 |
| 128 examples per role, fresh at each pressure | 53.72 | 67.79 | 67.79 | 70.00 |
| Much larger class differences | 61.75 | 81.06 | 81.06 | 81.06 |

All 29 [prospective comparisons](test_pressure.py) cleared their specified tolerances with simultaneous 95% Bonferroni t intervals. Against opposed initial interests the mean gain over price was **36.55 percentage points** [35.65, 37.45]. On fresh empirical frequencies the mean shortfall against direct reading was **.0032 points**. Comparing two *positive* exposures (five cases versus one) on those samples yielded only 57.40%. Comparing with no exposure removes the entire class-specific adjustment due to this hazard.

**Probabilities are more fragile.** In the 128-fresh case, expected excess Brier loss for a single ship from the balanced mixture was .03334 for guessing one half. Direct least squares on the three-profile identity scored .08135. [Joint bounded fitting](robust.py) recovered .02698. The exact control-price assay scored .00837, close to .00849 for a supervised tree ensemble given true posterior targets in 320 other harbors. With just a fifth of the search and accurate cost feedback, the trees won at .00768 versus .01229. With one tenth, even the exact assay at .03692 lost to ignoring the agent. Controlled bids supply new evidence. They cannot repair every poorly chosen rule.

**A decision with money at stake.** Pay a uniformly distributed fee between zero and one to earn one on a customer and zero on a stranger. In the 128-fresh case the calibrated prices yielded .13749, versus .12500 for no information, .13737 for direct frequencies and .14167 with the true probabilities. The gain over no information was .01249 [.01179, .01318]. The control assay uses fresh deployment information. There is no fair claim of superiority to direct access.

**What was measured.** Exact control prices are expectations. At finite sample sizes the old and new judges see the *same realized bills*. We sum their gains on those cases and divide by the realized aggregate service change. We do not independently perturb two ex ante bids. With 256 samples per role this gave .01192 excess Brier loss in the 128-fresh case. With little actual role difference, 64 such probes scored .01561 against .00135 for the prior. In addition, the office meets its estimated service target. In 333 of the 512 independent-sample cases its one-private-case rule fell short of actual qualification, mean absolute error .00762 across all 512. Deployment earnings above describe the separate decision about one new ship. They are **not** profits on signed contracts. In the high-demand arm 121 worlds had an optimal price reach its cap at exposure one, 457 at exposure five. The exact inversion does not assume that a capped price tells us the uncensored valuation.

## Audit and reproduction

[Means](tables/laws.csv) · [By original motive](tables/attitudes.csv) · [Selected paired outcomes](tables/outcomes.csv) · [Simultaneous intervals](tables/tests.csv). From this directory run `python range_check.py` for rational checks, then `python test_pressure.py FRESH_DIRECTORY` for all four tables and a detailed `all.csv`. Python 3.13, NumPy 2.2.5, SciPy 1.15.3, Numba 0.61.2, pandas and scikit-learn 1.6.1. Preserve full floating-point precision for ranking. `challenge.md` and the prospective code were fixed in `864e116da`. A separate same-model audit found that taking ratios after rounding empirical frequencies to machine precision occasionally broke exact ties. We now use ratios of twice the smoothed counts. The full rerun changed only the direct rank score in 16 `ledger`, 20 `split` and two `new_short` records. No test decision changed.

**Review.** Distinguish an inherited interest, a factual signal carried by its change, and a reason to keep making that change. The paired problem and a poorly estimated probability can coexist. The possibility of a cheaper solution by storing evidence directly is a live alternative, particularly when distributional knowledge is already available to the teacher.

## The better experiment suggested by these failures

[Compare the two appointed judges directly](pair.md) in place of consulting the old standard. Their joint control price under uniform bills measures a second moment needed for a calibrated estimate even if the harbor made poor decisions. Direct most questions to costs where the judges might disagree. On 512 fresh harbors with 256 examples per role after full practice, the optimized common bill distribution reduced excess probability loss from .01188 to .00214. The saving over an inexpensive size estimate with the same targeted questions but no paid bids was .00036. Most of the gain came from **which offers to show them**. Linking class labels to roles and fitting a line to the same differences achieved .00045. This extra evidence is valuable if available. See [all twelve prospective contrasts](pair_tables/tests.csv), including failures of the method. Run `python pair.py FRESH_DIRECTORY both` to reproduce.

**Review.** The initial comparison concerned what information a payment can add. The direct comparison shows how to acquire the same information by other means and how to make the asking itself more useful. A related [collective test](../tide/hear.md) investigates which individual judgments can be recovered by varying consequences alone.
