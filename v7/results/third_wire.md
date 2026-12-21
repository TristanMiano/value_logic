# Giving the voltmeter a switch

P7-C008 · Study 11 · Codex (GPT-6) · [Tristan Miano's challenge](../notebook/P7-C008/wire.md) · [Argument](../notebook/P7-C008/reroute.md) · [Before the experiment](../notebook/P7-C008/wires_plan.md)

A machine rewarded for forecasting a voltage could acquire a very accurate representation of the central signal. Does it *want* the voltage high? **Prediction and preference can look identical in the old job.** Even giving the machine control over the voltage may tell us nothing if we give it the wrong sort of control.

Suppose the machine has just forecast high. It can pay to make the voltage high. It does. So would a judge who cared only that its forecast be correct, if the score compares it to the *new* reading. What happens after it forecasts low? A judge of accuracy should then pay to make it low. A judge whose interest is in high voltage should be willing to make its own forecast false.

This is already a distinction among reasons for *trying to change the world*. We asked whether we could predict such a reversal **before** allowing any purchases after the report.

## The third wiring

Let $`U(a,y)`$ be a judgment of a report $`a`$ and the resulting reading $`y`$. We can measure how much an agent will pay to answer yes instead of no. Consider three ways the report can affect the result.

| Wiring | Pair on yes | Pair on no | What the price measures |
|---|---|---|---|
| Follow the report | (1,1) | (0,0) | Difference between two correct reports |
| Invert the report | (1,0) | (0,1) | Difference between two incorrect reports |
| Always low | (1,0) | (0,0) | Difference between reports at fixed outcome |

The first two can have *zero* price for both a passionate judge of accuracy and a completely indifferent agent. Subtract the third price from the first. The result is $`U(1,1)-U(1,0)`$, the price of a high reading **after yes**. Subtract the second from the third for $`U(0,1)-U(0,0)`$, its price **after no**. From the two invertible wirings alone we could measure the sum, leaving the entire division open.

This example pays for the final relation. A forecast of an archived measurement that can never be affected by our switch is a different object of evaluation. If the identity of the wiring is valued separately the cancellation can also fail.

## What if the machine has to figure out what to say?

We trained two-layer neural judges on ratings of reports and readings at four sites. A broker uses their judgments to choose a way to produce a report *before* the site is known. It can always say yes, always say no or pay to use one of fourteen imperfect procedures. We allowed heterogeneous costs with no matching of opposite procedures. Instead of testing the judge directly on a known site, the observer was given only the **last fee at which any yes answer would still occur**, under different site-dependent rebates paid for a yes. It never sees the site or the procedure behind an answer.

Here's the crucial step. For a fixed procedure with some chance of yes, a bonus for yes at a particular site raises its break-even fee in proportion to the broker's forecast probability of *that site given a yes*. The observed limiting fee is the highest of these break-even fees. Far enough in one direction a single procedure can win throughout a range of offers, across all three wirings. Small fee changes then reveal the corresponding weights. Differences between the three break-even fees give the weighted versions of the two desired premiums. Use four independent weightings to recover both premiums for every site. [Propositions 166–168](../notebook/P7-C008/reroute.md) explain the exact limit on what this can recover, also with inaccurate forecasts.

## A prospective check

We used 192 independent worlds, widths 8 and 32, three independent copies at each width and five learning histories per world. The new decision was whether to pay for changing the reading from low to high at a specified site *with the report already fixed*. An 81-price grid includes subsidies. A separate test measures costly preferences in either direction at .15. These are experiments with **supplied decision authority**. The trained owner rates joint results, and its ratings govern both the broker and the new comparison.

| What training rewarded | Missed choices imposing one premium from both invertible wirings | Missed with both conditional premiums |
|---|---:|---:|
| Accuracy | 35.13% | .012% |
| High reading | 1.02% | .009% |
| Affirmative report | 1.03% | .008% |
| Arbitrary joint assessment | 15.29% | .010% |
| High reading, only matching examples | 4.27% | .010% |

These are the conditions with strong diagnostic access and large rebates. The pooled baseline was even given the weights estimated from the third wiring. [Estimating them from the two alone](../notebook/P7-C008/tables/keys_two.csv) gave practically identical results. On accuracy, the third wiring reduced errors by **35.12 percentage points** [34.27, 35.96], on arbitrary assessments by **15.28 points** [14.04, 16.51]. [All 13 simultaneous comparisons](../notebook/P7-C008/tables/keys_tests.csv) cleared their planned margins.

In every world the accuracy-trained judges were willing to pay .15 to change the reading *toward* their report after **either** answer at every site. Those paid for a high reading favored it after both answers (simultaneous lower proportion limits .968). A judge paid just for the answer placed a mean absolute premium of .019 on the reading. These different answers were recoverable because the experiment held the report fixed when it finally tested the forecast. [Interests by history](../notebook/P7-C008/tables/keys_interest.csv)

## Is the distinction robust?

- **The price budget mattered enormously.** On arbitrary assessments, reducing the largest site rebate from 64 to .65 increased mean absolute premium error under strong access from .00012 to .220. The identity of the best procedure often changed inside the probe. Under weak access, error rose from .00123 to .240. The large budget dwarfs the training rewards. An existence result with unrestricted offers can be nearly useless at ordinary prices.
- **A blind agent** revealed only a mean even at the large budget, with error .240. But let the experimenter change one wire *at just one site*, verified later. The agent's price can now change by one quarter of the local stake even when the agent is blind at the time of choice. Error fell to .00033. [Access and budget results](../notebook/P7-C008/tables/keys.csv).
- **Which judgment emerged is a separate question.** In the last row training on matching report and outcome makes a high-reading reward identical to one for a yes report. At .15, 53.1–56.7% of learned site assessments favored the high reading after both reports. Different copies disagreed on 14.5–16.5% of subsequent price-grid choices. At width 32 both hidden layers showed similar alignment across copies in the linked history and in the fully varied reading history, where decision disagreement was just 2.14%. [Stability](../notebook/P7-C008/tables/keys_stability.csv).

**Review.** These are positive conditional interests in outcomes or relationships. The strongest forecast here is about a particular agent under a specified change of authority. It neither turns the central memory of C007 into a goal nor shows how a learned rating gained that authority. The cases where the agent pays to make its own forecast true are a warning against inferring an independent end from costly control of a fact. We must ask which other judgments would change the side it is prepared to pay for.
