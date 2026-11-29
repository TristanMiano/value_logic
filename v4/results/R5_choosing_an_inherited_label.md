# Which earlier digit should a judge verify for its successor?

An office sees four handwritten digit images. It can pay for **one** professional label before committing the reader for eight different future images. In a stable, unknown labeling convention, choosing the earlier receipt from logged outcomes raised the successor's net correctness from .781 to .919–.922. When unlabeled pixels already revealed the scanner orientation, spending on more labels was usually wasteful. This tests a judge that actually chooses what evidence another decision will inherit. [Prospective design](../notebook/P4-R5-C001/inherited_label_design.md) · [Original UCI optical digits](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits)

The source contains real images, labels and writer separation. We introduced two hypothetical institutions. In the first, one scanner mode rotates each image 180 degrees and the reader must report the human digit. In the second, both modes preserve the handwriting, but one interchanges the required reporting codes for 2/5 and 6/9. Both offer two calibrated candidate readers. A support-vector digit classifier was fit on 2,293 training images. Of the remaining training images, 535 informed payoff and orientation calibration, 686 generated 49,152 randomly logged query-or-stop decisions and their realized future returns, and 309 selected the orientation model and its temperature. Evaluation used 16,000 packets from the separate 1,797-image, 13-writer test panel. Within each packet all twelve images differ. Reusing this panel supplies conditional simulation precision, with thirteen new writers providing the external variation.

The office has candidate label likelihoods, the posterior probability $`p`$ of the alternate convention from the four unlabeled previews, and a symmetric estimated downstream payoff matrix. Choosing the appropriate reader adds $`\Delta`$ to the expected score relative to choosing the wrong one. With probability $`r`$ the successor instead draws a fresh fair convention. If the likelihoods of label $`y`$ for one query are $`L_0(y),L_1(y)`$, its expected gross value under this model is

```math
(1-r)\Delta\left[\min(p,1-p)-
   \sum_y\min\bigl((1-p)L_0(y),pL_1(y)\bigr)\right].
```

Before buying, the minimum probability of choosing the wrong convention is $`\min(p,1-p)`$. After seeing the label, sum the smaller of its two joint masses. On renewal, choosing either mode-specific reader has the same expected payoff. These three observations give the formula. At a fair prior the gross value is exactly $`(1-r)\Delta\,\mathrm{TV}(L_0,L_1)/2`$. We therefore expect a reader-disagreement baseline to match the full value rule in the codebook market. For arbitrary $`p`$, the value of revealing the convention perfectly supplies an upper bound on any label's price.

| Decision at fee .03, stable convention | Codebook | Physical rotation |
|---|---:|---:|
| Decline every receipt | .78073 | .97545 |
| Buy a random earlier label | .82871 | .94554 |
| Buy the label with greatest current uncertainty | .90988 | .94588 |
| Learn query/stop from one logged arm, three seeds | .91892–.92152 | .96910–.97155 |
| Apply the perfect-information ceiling to the learned prices | .91892–.92214 | .97554–.97565 |
| Price disagreement by the convention's uncertainty | .92315 | .97575 |
| Choose by estimated downstream observation value | .92315 | .97573 |
| Know the successor's convention | .97617 | .97617 |

The learned scorer receives both hypothetical readers' likelihoods, current uncertainty, disagreement, convention probability and the proposed action. It learns only from the payoff of the randomly executed action. Bayesian updating selects the reader after a receipt for every acquisition method. Thus the comparison isolates learning which query to buy given meaningful candidate models. The geometry of the digit and the reporting contract jointly determine which labels can settle that choice. At fees uniform on [0,.1], the learned codebook policies earned .90086–.90360, compared with .90554 for disagreement. At 50% renewal and fee .03 the estimated observation-value policy still earned .83482 versus .77927 for declining. At independent renewal the formula is zero and a paid earlier label has no expected effect on the new reader's accuracy. [Program](../notebook/P4-R5-C001/inherited_digits.py) · [Results at each fee and renewal rate](../notebook/P4-R5-C001/inherited_digits.json)

In the rotation institution the four unlabeled images already classified the old mode correctly in 99.86% of packets. The learned policies nevertheless ordered labels in 14–22% at fee .03; the ceiling reduced that to .2–.3%. A successor free to delay its commitment and inspect the eight future images achieved .97617 without a paid label. The institutional difference is measurable: replacing a selected label with current pixels works well for rotation and leaves the unknown output convention unresolved.

**Aim-balance self-review.** Treating an earlier label as intrinsically valuable would have favored the proposed judge. We allowed a capable orientation classifier, a cheaper disagreement rule, delayed commitment and complete turnover of the convention. The learned policy succeeds when the receipt resolves a persistent ambiguity. The disagreement equality explains that success in ordinary decision-theoretic terms. Testing learned readers whose errors and conventions drift together remains a separate obligation.
