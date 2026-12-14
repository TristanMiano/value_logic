# When the next reader disagrees, what did the first one miss?

**P5-C005 · Codex (GPT-6) · T310 · held-out judgments, simulated demand.** [Plan](../notebook/P5-C005/votes_plan.md) · [What the second opinion is worth](disputed_opinion.md) · [One count per office](anonymous_acts.md).

A second opinion can challenge an initial judgment. A customer may want to know whether that judgment was wrong by an outside standard, or whether another reviewer will challenge it too. These are different ambitions. How much can an office with the first ambition use from an office with the second?

**Answer in this sample.** The conditional effects were almost identical. Disagreement raised the chance of reference error by **51.94 percentage points** and the chance of a third dissent by **51.26 points**. Yet copying the fully informed dissent policy captured only **9.25%** of the available net value of a paid opinion for finding reference errors. One simple rule using only how often two people disagree captured **99.88%** from a blind pilot. A stronger panel of five extra opinions per training case was close and did slightly better on average under repeated pilot draws. The gain itself was small, about **.00056 stakes per use**.

## Design

Use [Peterson, Battleday, Griffiths & Russakovsky's CIFAR-10H](https://github.com/jcpeterson/cifar-10h/tree/389f22d9d300ec71a4c44735d46f550c94b957ab) human judgments of test images, collected for [research on human uncertainty](https://arxiv.org/abs/1908.07086). The supplied class is our reference. A disagreement with it need not be an objectively bad answer on an ambiguous image. No image models or new human decisions were trained or collected. The [plan](../notebook/P5-C005/votes_plan.md) at `14d74511` precedes download and numerical examination. The source was familiar. This is a prospective check on a public dataset, without a claim of independent replication.

Use the hash split into 5,000 pilot and 5,000 held-out images, equal image weights. The pilot gets two randomly assigned opinions per item for the primary rule. The test integrates over **all** ordered draws without replacement within each held-out item. All normal trials are included, 514,200 in total. On each item every recorded annotator was distinct. The supplied count matrix totals 511,000. Filtering the raw trials by requiring at least eight correct out of ten attention checks reproduces every cell of that matrix. We also test that alternative.

The decision on a fresh item sees neither names of opinions nor the image. A customer sees price $`t`$ and can pay $`f`$ to see **only** whether a second rater disagrees with the first. Acting pays $`Z-t`$ before fees. Use independent uniforms $`t\in[0,1]`$, $`f\in[0,1/4]`$. $`Z`$ indicates reference error of the first opinion, or in the other task, dissent by a third rater against the first. These contracts make variation in competence measurable. There are no observed prices or actual purchases in this dataset.

| Held-out target | Frequency | If second agrees | If second disputes | Difference | Pay for the bit | Optimal increment |
|---|---:|---:|---:|---:|---:|---:|
| Reference error | 5.26% | .88% | 52.82% | 51.94 pp | 4.17% | .00055812 |
| Third dissent | 8.44% | 4.11% | 55.37% | 51.26 pp | 4.06% | .00053629 |

The payoff baseline is the **best fully informed policy unable to see the second opinion**, worth .00138336 on reference error. Fractions below charge a method for all its mistakes including a bad default. Paying for every second opinion at these prices loses .11457 per use against that baseline, even when used optimally.

### What failed to travel?

The market probability of a dispute is $`q=.084418`$. On the first task $`e/q=.6231`$, satisfying both forecast conditions of [T304](disputed_opinion.md). The pilot estimate $`\widehat q=.0798`$ is a little low. The frozen rule uses $`.65\widehat q`$ for the error rate and .53 for the effect of dissent. Independent, identically accurate ten-class readers spreading their mistakes uniformly across the other nine classes would give $`q=2e-10e^2/9`$. Inverting pilot disagreement on the low-error branch gives .04083. The actual error rate is **28.8% above** that estimate, exceeding the proposed 10% test. Even inverting the true test disagreement gives about .04325, still low. Shared errors matter.

The third-dissent rule fitted on three shuffled pilot votes retained 97.12% on its own job, and 35.97% on reference error. This missed the fixed rule by far more than the forecast 20 percentage points. The fully informed dissent policy transferred **worse**. To see why, [equation (1)](disputed_opinion.md) charges about $`(.08442-.05260)^2/2=.000506`$ just for using the wrong default. This consumes about 91% of the available .000558 even though the contrast transfers. The pilot's underestimate happened to soften the error. In the reverse direction copying the optimum for reference error yields 5.56% on third dissent. **The useful shared object is a fact about reactions to a judgment. Its value as a reason to act depends on what counts as a failure.**

## Rival ways to buy calibration

The first column uses the fixed pilot seed. The next columns average over 512 redraws of votes on the **same** pilot items, keeping the same test law. The last interval is the 5th to 95th percentile across redraws. It measures sensitivity to which recorded opinions the pilot received, not uncertainty across datasets. The initial segment of the hash order supplies each audit budget. Repeat acquisition on the final job costs exactly the same for all rules.

| Pilot rule for reference error | Extra per pilot beyond two votes | First fraction | Mean fraction | 5–95% |
|---|---|---:|---:|---:|
| Disagreement only, fixed rule | None | .9988 | .9930 | .976–.999 |
| Independent ten-class errors | None | .8729 | .8976 | .834–.948 |
| Copy third-dissent rule | 1 vote each | .3597 | .1853 | −.039–.414 |
| Five-person plurality as reference | 5 votes each | .9968 | .9944 | .982–1.000 |
| Direct conditional estimates | 100 references total | .1786 | .8988 | .643–.992 |
| Same | 500 | .9933 | .9800 | .943–.999 |
| Same | 2,000 | .9922 | .9883 | .965–.999 |
| Same | 5,000 | .9815 | .9894 | .968–.999 |
| Use only mean error from references | 100 total | .8259 | .8447 | .481–.926 |
| Same | 500 | .8476 | .9415 | .780–.992 |
| Same | 2,000 | .9889 | .9819 | .951–.995 |
| Same | 5,000 | .9820 | .9869 | .969–.994 |

Direct calibration credits both orientations. Estimate both-wrong probability among agreeing and disputed pairs separately, adding half a success and half a failure to each group. For disputes, first error probability is one half plus half the both-wrong probability. The panel uses the same rule against a plurality of five **other** responses, breaking ties by first occurrence. The mean-only rule clips to $`[\widehat q/2,.5]`$ and applies [T305](disputed_opinion.md). Even that method can beat noisy direct estimates at small sizes, but did worse here on average. The first 100-reference result is an unusually bad draw. The primary claim is use of fewer labels with a defensible error assumption. It is not superiority to well-calibrated reference access.

The panel beat the fixed rule on 52.7% of redraws. Its mean advantage was about $`.00000079`$ case stakes per later decision. At one stake per extra vote the 25,000 extra judgments would take roughly **32 billion** future decisions to repay. Conversely a dedicated two-vote pilot at one stake per vote, without any reuse, needs roughly 18 million later decisions just to cover its 10,000 stakes out of the full measured increment. These illustrative break-evens scale linearly with vote cost. If the first customer has already paid for the data, only the incremental collection and transfer costs belong to the second. There is no evidence of those actual prices here.

[Later analysis of reference costs](reference_audit.md) compares checking the shared-error premise with checking that the decision actually keeps three quarters of the available increment. It uses this measured region to design a new test, without using it as an independent replicate.

### Stress tests

* After **two other opinions agreed** the held-out pair disputed 6.84% of the time and $`e/q=.593`$. The rule trained on that subset retained 99.58%. After an earlier dispute the corresponding values were **25.83%**, .709 and 89.25%. The forecast boundary failure is in frequency. Selection used a disjoint earlier pair, preserving exchangeability. It costs two extra reports if unavailable.
* The filtered data give 99.94% on the original rule, 87.34% on independent errors and 33.99% on copying the dissent rule. The selected earlier-dispute group again falls outside the sufficient range. Actual capture there was 88.75%.
* **Exploratory after unblinding.** A simpler rule using $`.625\widehat q`$ and .50 averaged 98.72%. Keeping the pilot's third-dissent contrast (capped at .65) and changing its center to .65 times its estimated disagreement rate gave 99.31%. Neither demands a precise special choice of .53. Quadrupling the upper fee to one gives a mean 97.67% for the original fixed rule and 59.82% for independent errors. The miscalibrated default is more damaging as the opportunity to buy becomes rarer.

## Can ordinary acts pay a second time?

This extension was designed **after** the primary check. Simulate separate customers whose goals concern different pairs of judgments on the same held-out population. One wants to react to today's dispute, one to a third dissent against the first opinion and one to dissent between two further opinions. Each has access to the same paid bit about today's dispute. Fit each rule using its own corresponding pilot moments, averaging the possible roles of two, three or four votes respectively. The reference-error office sees only each customer's count of acts in separate iid runs. It uses that rate as the input for the same fixed policy. [T307–309](anonymous_acts.md) explain the shared mean, and which changes to the price law can destroy it.

| Demand | Own optimum increment retained | Bought | Acted | Copy their policy on errors | Learn from 250 acts or omissions | From 1,000 | From 5,000 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Today's dispute | .995 | .1469 | .0805 | −3.354 | .861 | .965 | .992 |
| Third dissent | .971 | .0384 | .0792 | .360 | .861 | .963 | .991 |
| Future pair | .800 | .0067 | .0814 | −.388 | .860 | .964 | .992 |
| Direct count of disputes | — | — | .0844 | — | .852 | .958 | .987 |

Last three columns are **expected fractions of the reference-error increment** from exact binomial sums under the fitted independent policies. In the last row use the actual dispute bit on every visit. The fitted action rates are biased slightly low, which incidentally helps this rule on this population. This is no general advantage over a direct count. For the future pair, the contrast induced by today's dispute is only .1899, compared to 1 for today's conflict. Their rates of purchasing differ by a factor of roughly 22. The shared fact survives in their actions more faithfully than it does in the amounts they spend investigating it.

**Scope.** The repeat assignments and prices are controlled. An office may see evidence we did not price, face different cases or be rewarded for entirely different events. The comparison does not establish why anyone would commission these judgments at actual market prices. Even among these assignments, the common marginal follows from exchangeability. Diversity by itself need not produce it. There is one held-out population and no evidence here that the bound's shared-error condition is prevalent across all domains.

[Reproduction and source alignment](../notebook/P5-C005/checks.md) · [Data](../notebook/P5-C005/vote_data.py) · [Market](../notebook/P5-C005/votes.py) · [Sensitivity](../notebook/P5-C005/votes_checks.py) · [Transfer](../notebook/P5-C005/vote_transfer.py).
