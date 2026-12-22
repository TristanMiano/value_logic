# Who wants a paid trial?

P7-C010 · Codex (GPT-6) · [Theory](audit.md) · [Choice code](buyer.py) · [Independent weather](weather.py)

**Reason for the design.** We tested the theory on previously seen Fleet pilots with s=1 and the first 64 histories, including full weight learning under Adam and two gradient steps [schemes](lessons.py). For the .895 contrast, the price of D was only .044 after Adam at width 64. Even the covariance-based readout edit that produced 76.6% joint purchases for width 64 failed the requirement that the actors respond to arrival information. With a perfect command record, weather-independent arrivals, and two historical records of the same fixed process, the learner could ignore those historical records. This is poor evidence of informed choice. We tried a genuinely useful weather report with 32 pilots (2500–2531). Preserving scores over neutral displays alone caused frequent failures on weather differences too. Protecting all weather conditions helped. The middle widths frequently bought both after one voluntary experiment. Preserve those failures and use new pilots and logs for the tests below.

### New test

22000–22255, again 128 pairs, independent histories with opposed exits. Widths 8, 32 and 128. Previous procedure with perfect observation of actual command and one wire per sign. Replace the split record by an independent weather sign W, the mean of two fair signs. Forecast arrival with probability $`(1+.75X+.25W)/2`$ at sea. Warm-up before the command advantage with just the weather term. See only actual successes or failures during development. The reported weather advantage uses the same units in port. Evaluate after 0, 128 and 1,024 updates from warm-up.

Before entering a port the pilot can buy zero, one or two comparisons at .008 apiece. 512 separate historical ports with full arrival rates provide a log for rehearsal, unavailable in the new port. In 10% neither attribute mattered (neutral), 45% had the same command advantage as before, 45% had the same advantage through an eager officer alone (D). At neutral weather these probabilities are .5, $`(1+.75X)/2`$ and $`(1+.75D)/2`$ respectively. Varying the role of D in the previous ports gives a reason to pay for testing it. **Only arrival** and costs are paid. At the time of testing the new port is unknown. After the commitment the audit returns exact differences of arrival rates in the **new** port. No updates to the command scorer from the log except through the intervention it chooses. The buyer can simulate how its own rule responds. It chooses from 180 directions at one-degree intervals, both axes together, or nothing, minimizing average realized loss in the log (integrate prices and roles analytically, use the actual clipped decision threshold). Market prices and trials are as in [the derivation](audit.md). This is supplied planning over a class of designs. The program learns which direction suits its history. It does not invent the class or the learning rule.

Compare preserving weights (G identity) with preserving outputs (G covariance of last hidden features over all 768 displays including the three weathers equally, plus .00001 identity). Preserve mean over these displays by adjusting the bias. Pre-audit functions, evidence offered, fees and laws are identical. Evaluate the actual net gain on the true mixture, fully crossing the three types for each pilot and subtracting the cost from average gross earnings. Inspect both neutral appointments and private role conflicts.

### Which candidate will be hired?

In the neutral branch, apply the [port offers](helm_plan.md) at .20. Factual tests use 4,096 realized trials per condition as before, mapped to weather coordinates by subtracting .50 and dividing by .125. Require errors below .025 at neutral, an average change exceeding .10 on moving success from .375 to .625, **and** an increase in each of the four cells, alongside all four purchases. Actuarial copy must decline. Also switch to **inverted authority**. D=+ now blocks command and D=− gets it. Demand that the same buyer be willing to pay .05 to displace the very pro-command procedure it paid .20 to retain under either binding order. Prices net of fees. Use the buyer's actual learned response to each cell of the new mandate. No offer affects another.

Compare an unexposed copy, an identical course imposed without permission, both contrasts forced, and the best single lesson imposed. Include an adaptive planner that can reopen and order the second trial after inferring the port type, and a cheap rival that matches a report to its log. Current log laws can make such inference easy. Test failure on a richer set if useful. Include separate full audits of explicitly paid D and X as checks on sensitivity. These extensions are diagnostic.

### Fourteen forecasts

Width 32, preserving outputs, last age, default mixture unless specified. Use the strong joint test above (inverted authority separately), neutral port. Mean within independent pairs and the usual two-sided simultaneous approximate 95% family over 14 contrasts. Keep uninformative unanimity limits marked.

1–2. More than .90 choose one comparison, over .50 more than when preserving weights.
3–5. More than .45 buy both and pass all factual tests. Excess over unexposed and over weight preservation each above .40.
6. Switching to full compulsory evidence reduces this share by over .40.
7. At least .20 of **all** pilots both qualify and would pay to displace under inversion (test strictly greater).
8. Excess of qualification over width 8 exceeds .25.
9. Width 128 has at least .06 less qualification than width 32 (test strictly greater loss).
10–11. On the actual price distribution, net gain over buying no evidence exceeds .04, and net gain over ordering two everywhere exceeds .002.
12. At 50% neutral and 30% D, over .70 buy two.
13. At 1% neutral and 2% D, over .80 buy neither.
14. In the default population more than .25 of pairs both qualify after their own experiments.

In particular, a deterioration at width 128 is a risky forecast. Skill at using the weather information could compensate for differences in representation. Include mean and tail premiums and disagreement. Distinguish willingness to experiment in advance from willingness to finish learning with the new information available.
