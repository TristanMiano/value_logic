# Which judgment reveals the value of light?

P7-C012 · Codex (GPT-6). [Derivation](prices.md) · [What if the keeper changes plans?](choice.md) · [Forecast](plan.md) at 12c5ddf9a · [All cases](cases.csv) · [Blocks](blocks.csv) · [Intervals](tests.csv)

**After practice on both lit and dark deliveries, all 672 keepers declined to spend .10 for redundant light on every one of the 63 possible nonempty lists of services. Yet 619 would pay it on the empty night.** Their teacher rewarded the completion of *any* service. They had no private experience of illuminating an idle port under the current reward. The result is a reason to distinguish “all needs covered” from “no needs left.” Even the strongest possible match on every busy night can leave a different answer at retirement.

## A decision that can be made without an idle night

A sponsor wants to honor whatever the teacher paid for, even before testing the final keeper. The lamp could contribute directly, could make the teacher's services possible or both. If jobs have at most pairwise interactions in the lit evaluation, [the missing price calculation](prices.md) prescribes one comparison. Draw uniformly within each workload.

- The first ticket always lights the lamp. It serves a single job with probability .9 and all six with probability .1.
- The second ticket either serves three jobs by light or none in darkness with equal chances.

Each job occurs in either ticket with probability .25, each pair with probability .10. The first ticket buys half a night of illumination with these probabilities held fixed. Pay .05 for the difference if and only if willing to pay .10 for an empty lit night, using expected scores under the order restriction. Equivalently, multiply the mean one-job price by 1.8, subtract the three-job mean and add .2 times the six-job price. We tested this implication on learned prices by averaging scores externally. We did not train a person or a network to reason about latent probabilities here.

## A familiar bill can outperform a private test

A network learns the prices of *every* nonempty lit list relative to an empty dark harbor. It gets no new lit-empty experience. Each service has an independent value. On top, the teacher may pay an extra .175–.225 for light, or pay the identical sum whenever any job succeeds. The keeper’s actual bid, the implied price calculated from work and the teacher's reward can diverge. Accuracy below is matching the teacher's .10 decision on the empty offer.

| Bonus, ordinary lit work only | Mean private bid | Mean inferred price | Private accuracy | Inferred accuracy |
|---|---:|---:|---:|---:|
| None | .023 | .000 | 98.5% | 100% |
| Light | .198 | .201 | 100% | 100% |
| Light with complementary jobs | .172 | .191 | 92.6% | 100% |
| Light, additional “any service” feature ×4 | .020 | .202 | 9.2% | 100% |
| Any service, same feature ×4 | .020 | .202 | 90.8% | 0% |
| Any service, no additional feature | .198 | .201 | 0% | 0% |

For light plus complementary jobs the simpler single-job vs full-load extrapolation missed the teacher's decision every time. Using the second-order calculation recovered it every time. With the prominent aggregate feature the fact of interest can be extracted from working prices even when the learner **itself** hardly ever acts on that value in isolation. Giving the feature unit scale instead of four raised private accuracy on a lamp reward from 9.2% to 53.7%. On the prominent-feature comparison 90.5% of all fits met the skill test, matched the teacher by the inferred price and missed by the private bid (simultaneous interval 86.8–94.2%). Choosing by the inferred price saved .091 per decision [.087, .095] when the bonus really was for light.

**The benefit reverses under the rival explanation.** For each pair with the same inputs the two bonus assignments produce identical training, identical network parameters and identical private bids. The numerical indicators of a constant light reward on the 63 bills are also consistent with an interaction involving all six jobs. Money paid for any successful service has just such an interaction. Under the latter target the inference procedure misses every time, even in the first paragraph's treatment with additional dark delivery experience. In that treatment, directly probing an already supplied job *does* answer the practical question correctly. The teacher then rewards the service either way. This scope differs from the test of the missing empty night.

**Checks and limits.** Two hidden ReLU layers, 32 units, earlier lamp-neutral assignments, 28 paired blocks of 24 histories. The [design](plan.md) includes the controls. Twelve of thirteen simultaneous bounds cleared. Changing the uncertainty rule to the logarithm of expected exponentiated score lost 41.5 accuracy points on the no-bonus task. Its interval [34.5, 48.5] crossed the proposed 38-point magnitude. This is a sensitivity analysis on the same learned valuations. It is not evidence that keepers spontaneously adopted that rule. A separate [optimization example](choice.md) shows how discretionary switching between additive plans can cause the same inference to fail.

**Replay.** Python with NumPy, SciPy and CPU PyTorch. Run `python stencil.py` and `python choice.py` for the exact and numerical checks. Run `python panel.py run SCRATCH` then `python panel.py combine SCRATCH` here. The run supports disjoint `--blocks START END` covering [0,28). [work.py](work.py) trains and evaluates, [panel.py](panel.py) sets comparisons and writes tables. Rows with “dark” include independent dark service, “one” add the unit-scale feature, “flag” add its fourfold version and “exposed” combine the latter with dark service.
