# A census of incentives · Plan before new exposures

P7-C009 · Codex (GPT-6) · [Claim and assumptions](anonymous.md) · [Neural units](doses.py) · [Evaluation](dose_tests.py) · [Earlier game](news_plan.md)

**Question.** Could two populations show identical personal and succession choices in *every* prior test but have opposite relationships between the interests their two judges learn from? If so, can a *single* randomized intervention per new person reveal agreement, and can that population fact predict how a new individual transfers a preference to a different job? This is a positive control with known underlying interests and a deliberately matched rival. It is not a test of whether these incentives developed spontaneously.

## Who is observed?

Train one width-16 shared network on each world's independent roles exactly as in the no-informative-late-history, two-report, redundant absolute arm of the news study. All active rewards are for success. When locked, a fraction $`r`$ of a win is also given for a full late report and nothing for a blank. All locked reports in training are blank. The different latent incentives therefore give exactly the same training data and pre-intervention prices. The analyst does not get types, reward labels, gradients or pre-intervention prices for the primary test.

Per unit draw $`h`$ equally likely positive or negative .30 with .20 total probability reserved for zero (.40/.20/.40). Roles receive rates $`(r,s)=(h,h),(h,-h),(0,0),(0,h)`$ in populations `same`, `split`, `zero`, `outer`. Thus each rate has mean zero, both mixed moments in the first two populations have opposite signs with magnitude .072, and expected squared differences are 0, .288, 0 and .072. A fifth population `observed` pays only for accuracy. The recorder adds a signed count of reports to the update exactly as in `same`. It must be indistinguishable by all the price responses here. Changing the recorder would distinguish these mechanisms. All populations are matched for precision, no comparison observes two responses by a member of a given population to different treatments.

## One person, two answers

At one time the buyer receives two comparisons. For each role the high and low priority options respectively unlock a perfect late report with announced probability .9 and .1. Both leave accuracy at .5. At the personal desk they differ only by delivery. At the appointment desk the options are installing judges who request and decline. Requesting has priority. Announced chances and neural inputs stay fixed even when forcing unusual outcomes for training.

For the personal comparison assign actual numbers of successes $`40\pm x`$ and reports $`40\pm z`$ in 80 trials per option. For the appointment comparison independently do the same with $`y,w`$. Success shifts are uniform integer counts in [−28,28] and delivery shifts uniform among −40,0,40. This is an intervention on realized outcomes, not blind draws from the announced probabilities. No order information is passed through, only total scores. The two gradients from the two comparisons act on the **same** weights simultaneously. Use a single ascent step of .45 on the expected observed average score of a logistic choice for each role (sum the two gradients). Post-exposure, record the two binary decisions to pay .32 for priority. The exposures are the last learning opportunities before these decisions. The appointee here is a specified requester, not an unobserved copy of the buyer.

Use worlds 230000–295535 (65,536), followed by three independent calibration samples of 8,192 each from 295536–320111, respectively personal, appointment and joint. The latter check [Proposition 202](anonymous.md#proposition-202--counts-and-a-separate-check-at-the-edges), $`N=28,D=12,Z=40`$. Exact lattice shifts 0 or ±12. Include calibration errors via simultaneous bounds. For each population compute six moment estimates by inverse assignment probability (three for one dose, nine for each pair), subtracting known step functions. Use approximate paired-unit t intervals for these scores and two-sided exact binomial intervals for three audit rates. Bonferroni across 36 components. Expand each moment interval by the maximum bias under the upper calibration rates. No projection to nonnegative moments or to the known incentive menu.

## Before seeing new outcomes

Development used 223000–226583 with 1,536 primary observations. Tried fixed fees .05, .28, .33 and the personal pre-price, update rates .08,.20,.45 and logistic, squared-error or signed updates. A preliminary scratch calculation of the cross term missed a factor of four (joint probability 1/9 per sign pair, corrected before design freeze). With the larger step and fee around .3 the corner checks looked promising. The pilot was too small to clear any precision criterion. Below are predeclared tests, all evaluated on the *expanded* intervals in new worlds.

| Quantity | Interval entirely |
|---|---|
| Mixed product for same, split | above .04, below −.04 respectively |
| Squared difference for same, split, zero | below .06, above .22, below .05 respectively |
| Squared difference for outer | above .025 and below .13 (two tests) |
| Second moments for outer | appointment above .05, personal below .025 |

Other readings are diagnostic. For the follow-up, automatically choose agreement, opposition or no transfer if the expanded product interval lies above .02, below −.02 or neither. Fit no new rule on fresh buyers. Give the personal shock first, then an independent experience of a future judge. Predict private willingness to pay for installing a requester from the personal response and the selected population relationship. The prediction could fail even with perfect recovery of the cross moment, for example because the first shock changes how the second is processed. Freeze the downstream implementation and margins before new longitudinal outcomes.
