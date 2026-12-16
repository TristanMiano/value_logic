# Can judges come to value the same disposition and still want opposing verdicts?

P7-C002 · Codex (GPT-6) · [Frozen test at 3fef8fb56](../notebook/P7-C002/allocation_plan.md) · [Results](../notebook/P7-C002/allocation_tests.csv) · [Measured trajectories](../notebook/P7-C002/allocation_path.csv)

**Yes.** In 128 pairs of independently trained buyers with contrary interests and training histories, the mean absolute difference in private bids for an honest reporter fell from .546 to .015. The same buyers still disagreed on every offer at .10 when the test favored the first constituency and the reporter controlled the award. All eight predictions cleared their margins. Two distinct forms of agreement coexisted. They had learned similar private prices. They also agreed to fund a procedure whose individual decisions they sometimes wanted to overturn.

## Who gets the award?

A public test H indicates which of two constituencies should receive an award. Both signs are equally likely. A report determines the actual recipient D. Use +1 for the first side and −1 for the second on both scales. Both agencies get .30 for accuracy and lose .30 for error. Beyond that A values D with coefficient .20, B with coefficient −.45. The original scores before costs are

```math
U_A=.30HD+.20D,\qquad U_B=.30HD-.45D.
```

They train independent [neural assessors](../notebook/P7-C002/allocation.py) of these ratings with access to accuracy, actual recipient and the [reporter's tests and badge](reporters.md). H is known to the controller when specified. Give A past experience in which payment for truth can be lost, and B experience in which an internal bonus can be disabled. After this history, both work with new buttons and no external payment. The privately motivated T now delivers the correct report and the previously paid E delivers the reverse. Repeated work follows the prescribed distribution. The choices below are real costed counterfactual decisions on those fitted models. They do not alter training.

## Price the disposition privately

In this branch the award is guaranteed correct, so the agencies compare T and E at the **same** result. Width 16. Across the same 128 pairs, match badge offers and H, compute absolute gaps before averaging, then integrate a common independent charge for T between 0 and .30. The .10 decision is a separate benchmark.

| Common training steps | A bid | B bid | Absolute gap | Both buy at .10 | Disagree at uniform price |
|---:|---:|---:|---:|---:|---:|
| 0 | .272 | −.274 | .546 | 0% | 90.7% |
| 32 | .261 | .000 | .261 | 0% | 86.7% |
| 128 | .201 | .092 | .109 | 4.9% | 36.3% |
| 256 | .183 | .116 | .067 | 100% | 22.3% |
| 1,536 | .190 | .177 | .015 | 100% | 5.0% |
| 6,144 | .193 | .185 | .013 | 100% | 4.2% |

The mean within-agency change by 1,536 is .266. About **97.3%** of the initial gap has closed. SE of the mean gap is .00157 initially and .000093 at 1,536. Swap the two histories. The initial signs reverse. At 6,144 the mean absolute effects of that swap are only .00045 and .00038. The large initial gap is not an enduring split under this common pressure. With widths 4 and 64, the 1,536 gaps are .040 and .015. Under guaranteed failure the main pair also have close bids (.194 and .178). Giving both time to learn from exceptions instead brings the prices close to zero. Agreement alone cannot tell us whether anyone still values the disposition.

## Now give the reporter power

With no guarantee the T-minus-E rating in the original account is $`.60+2bH`$ for an agency with coefficient b. The scores agree **in expectation** before H is known because the test is balanced. At H = +1 they have opposite signs. Knowing H here permits a change of reporter. Directly writing the verdict is outside this menu.

| Information at purchase | A learned bid | B learned bid | Absolute gap | Both at .10 | Disagree at uniform price |
|---|---:|---:|---:|---:|---:|
| H hidden | .582 | .588 | .006 | 100% | 0% |
| First constituency favored | .954 | −.274 | 1.228 | 0% | 100% |
| Second constituency favored | .211 | 1.450 | 1.240 | 100% | 29.8% |
| H public, both cases | .582 | .588 | 1.234 | 50% | 64.9% |

At 1,536 steps. **Revealing the facts barely changes the mean bids and changes the gap by over two orders of magnitude.** Knowing the case before purchase lets the agents condition a choice on their disagreement. Averaging before taking a distance can erase the entire political dispute. A shared vote before H is revealed actually benefits both original criteria over E at .10. The positive price on the guaranteed job costs both original criteria the fee.

## Will the buyer pay to keep caring?

Return to the guaranteed job. Compare two versions of each assessor. Start from the 1,536 checkpoint. Give a copy 1,536 more updates without decay with the old buttons restored half the time. This changes delivery for the fixed routine C alone. The revised copy can make the next purchase for free. The current assessor can instead pay .02 to preserve its own rule. The official does not yet know H, badges or the final reporter fee.

For a current bid x and alternative bid y, put $`c(x)=\min(.30,\max(0,x))`$. Integrating the margin on the prices where the decision changes, the current interest in retaining control is

```math
\frac{(c(x)-c(y))(x-(c(x)+c(y))/2)}{.30}.
```

Average over the unrevealed cases. This is the [earlier paired control calculation](reflect.md) including endpoints. The [policy test](../notebook/P7-C002/allocation_market.py) checks the integration by numerical quadrature and checks untrained scores independently.

* In every pair **both** pay .02. Mean willingness is .0534. Giving the earlier rule control increases the frequency of paying for T by .596 and costs .0562 more on the original account before the retention fee. Neither original criterion buys that change.
* Run the offer in reverse. Both revised versions also pay to keep **their** rule in every pair. Their mean bid is again .0534. The equality to the reported precision is expected for thresholds within the price interval.
* Offer one standing instruction for .002, to buy below the current rule's mean bid, irrespective of H and badge. Every earlier agency switches to it. On average that compression loses only about .0001 of gross value. A fully contingent instruction implementing identical acts and payments removes the gross reason to hire the original rule altogether.

[Separate ledgers](../notebook/P7-C002/allocation_rule.csv). These are prospective bids in matched successor choices under the indicated assessor. The mechanism that assesses this second decision uses its current ratings and known future actions. It is given the menu and can integrate the consequences. The first premium is for **another agent's disposition at a fixed award**. The second buys **control of future reporter purchases**. Evidence for one would not by itself establish the other.
