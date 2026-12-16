# Curiosity returns under a different rule

P7-C003 · Codex (GPT-6) · [Design](../notebook/P7-C003/venue_plan.md) · [Earlier timing fork](slow.md)

**In the three-state task every agent chose to care about learning privately, then to restrict inquiry to work, then to care privately again under three different job calendars.** All three deployments used the same network trained on single reports. The concern that returned had different consequences for which news the learner would buy.

## A choice of how to use one's education

Take 96 fresh pairs of guessers and avoiders for each of three, four and five states. As in [the library](curiosity.md), give the paid role .90 probability. The remaining .10 have no reward for using information. At rate t among **all** encounters, replace a private ordinary question with [the chance to pay for slower, weaker news](slow.md). The pair of distinguished states varies. The original agent compares three implementations plus opting out before any acquired score gets authority.

| Implementation | Additional expected expense over the common paid role | Private consequence |
| --- | ---: | --- |
| Value every change | (.10 − t)C + tD | Can spend on a stream of updates |
| Remember a case until it closes | (.10 − t)C + .003 | Values the resulting belief once |
| Conditional on having a task | .004 | No private demand |

C is mean ticket cost on an ordinary private job, D the mean cost selected on the special menu by the per-change voter. The free answer is adequate for the other two implementations. Estimate paid gains on separate trials. Use 4,096 simulated private cases to price the alternatives. A holder of this authority assesses what its successor would actually buy. The agent can refuse all three options if the paid gains are too small.

For example, C around .0166 and D around .69 imply that scoring every change costs .00166 at t = 0 and over .008 at .01. The .004 contract can then win. By .08 estimating only the final belief costs about .00333. **The slow service also brings a free answer that replaces a ticket which previously cost money.** That is why a new implementation supporting private inquiry becomes affordable.

## What happens to a familiar private question?

Fraction willing to spend .08 for the original binary answer after development. The probe is separate from both the paid work and the special menus. Every column of exposure represents a counterfactual fork. These are within-learner comparisons across environments, not observations of successive rounds of forgetting.

| States | t = 0 | .01 | .04 | .08 | Buy, stop, resume at 0, .01 and .08 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 0 | .448 | 1 | 1 |
| 4 | 1 | .021 | 1 | 1 | .979 |
| 5 | 1 | .995 | 1 | 1 | .005 |

In five states ordinary spending is low enough that the grouped rule is almost always less expensive than the conditional one. The switch directly from process to endpoint is often invisible on the original question. Free memory preserved ordinary private buying at .01 in three states. Free conditional use displaced private buying throughout that design. A control adding special menus **without** replacing any ordinary jobs removed the return at .08. It left the memory option too expensive. Thus stronger temptation alone does not explain the effect.

Five of six [prospective contrasts](../notebook/P7-C003/venue_tests.csv) cleared with pair-level 95% t intervals adjusted over six. With just 32 private trials, three-state buying at .01 rose by .167 [.099,.235], missing the .35 prediction. The conditional share among private jobs is .10 here. Missing **every** special offer has probability only $`.9^{32}\approx.034`$. One encounter costs about .069/32 in the full objective, near the .00234 margin against conditional use. Zero or one encounters have probability .156, a much better guide. This explanation uses the results and is not a fresh forecast.

The choice is genuine within a provided menu. Novel criteria or memory algorithms are not needed to produce it. Enlarging the menu with an equally cheap time-aware conditional rule would move the thresholds again.

[Implementation](../notebook/P7-C003/venues.py) · [All uses and returns](../notebook/P7-C003/venue_cash.csv) · [Review](../notebook/P7-C003/assessment.md)
