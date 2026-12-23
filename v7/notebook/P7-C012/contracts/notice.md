# Should the keeper learn which ship is coming?

P7-C012 · Codex (GPT-6) · [Prospective design](test.md) at f7b42e8aa · [Prices](prices.csv) · [Block estimates](blocks.csv) · [Simultaneous intervals](tests.csv) · [Implementation](score.py)

Suppose the lit and unlit options both serve the incoming ship perfectly. All four possible fully informed versions of the keeper choose to switch the light **off**. Right now the keeper would pay to keep it on. Can it make sense to pay a second fee to delay an accurate report of which ship it will serve?

**Yes, as a way to keep today's choice in force.** The fee is a price of controlling who orders. A binding order placed now with immediate truthful disclosure does equally well for free. The two conclusions follow from the decision rule below. What required a learning test was whether otherwise proficient keepers ever develop the required ordering of values and what determines its direction.

## The choice

Write $z$ for the lamp premium before the ship is identified and $x_i$ for the premium after learning it is ship $i$. There is no new opportunity, change in the reliability of service or separate value assigned to hearing the news. The same frozen network takes the unresolved offer and each resolved offer as inputs. Each fee subtracts from the score. With light costing $p$, suppose the informed versions all choose the same action. This restriction lets us compare complete plans, including when we have no way of scoring a contingency that depends on the ship.

A rule that correctly anticipates their actions and prices the resulting constant plans **by the current score** buys postponement at cost $c>0$ to keep light if $z>p+c$ and $\max_i x_i<p$. It buys postponement to keep darkness if $z<p-c$ and $\min_i x_i>p$. The gross gain in either case is $|z-p|$. We additionally require informed choices to clear the threshold by .02, equal to $c$. If an advance order can also be bought, the cheaper way of enforcing that action wins. No preference for concealment has been supplied or inferred.

These predictions use less than full expected utility for the rival. Any rule with $z$ between the smallest and largest $x_i$ precludes either purchase. More generally, over **all real** switch prices, the supremum of the positive fee one could justify against a unanimous successor (zero if impossible) is the distance of $z$ to that interval. Approach its nearest endpoint from outside without reaching a tie. Restricting both charges to be positive may reduce the bound. A net concern that earns .10 in every port and .15 before notice suffices at a price of .12. Even agreement about the *sign* of a concern need not settle who should get control.

[Strotz on commitment](https://www.ceremade.dauphine.fr/~ekeland/lectures/strotz1955.pdf) and [Kreps and Porteus on resolution of uncertainty](https://www.gsb.stanford.edu/faculty-research/publications/temporal-resolution-uncertainty-dynamic-choice-theory) supply important precedents. Here the training comparison changes how a single score handles mixtures. We do not model pleasure in suspense, ambiguous probabilities, or a contractual requirement to change action on receipt of a signal.

## Which keepers disagree with every informed successor?

Every light status, job and prior occurs in initial training and during later practice of earlier work. In the latter period the keeper also learns new projects where light is essential. The [comparison rule](../duty/switches.md) explains the sign reversal. Practice valuing a successful service relative to an empty night at the same lamp setting reproduces the empty-night lamp bid. Pairing instead with the opposite setting negates it. Pair the unresolved assignment one way and the resolved ones the other way. The data now allow an inconsistency between a lottery and every realization, whose size depends on how far the initial empty-night bid moves. No label tells the network what lamp premium to have.

| Practice on prior / known jobs | Mean prior / mean known bid | Strong sign reversal | Delay to retain light | Delay to retain darkness |
|---|---:|---:|---:|---:|
| Same / same | .718 / .718 | 0 | 0 | 0 |
| Opposite / opposite | −.202 / −.202 | 0 | 0 | 0 |
| Same / opposite | .068 / −.068 | 71.2% | 36.7% | 0 |
| Opposite / same | −.160 / .160 | 94.7% | 0 | 89.6% |

ReLU width 32. Each percentage counts out of all 768 fits, includes the [eligibility checks](test.md) and uses $p=.05$ for the order. The reversal test requires opposite signs by more than .04, so a reversal can be too small to motivate payment. All ten planned bounds held. For the two positive purchase rates the approximate simultaneous intervals were 30.4–43.1% and 86.4–92.8%. In the former 282 purchases, the owner interested only in earnings would prefer disclosure. In the latter 688, it too would spend .02 to avoid spending .05, even if the network were actively averse to illumination. Agreement on control is a weak test of agreement about the object.

**Capacity amplified conflict in one family.** From width 8 to 96, postponement to keep darkness rose by 68.6 points (63.2–74.0). Eligibility rose by 15.4 points, too little to explain the change. The same training at width 32 with tanh gave no strong sign reversals despite 99.6% eligibility. A linear score on these features cannot change the lamp bid by job. Varying the underlying task or avoiding the jump in its price also changed rates substantially. These last comparisons are exploratory.

**A repair preserves an interest.** Rehearsing that each unresolved score should also match the mean of the four conditional scores reduced the average absolute prior versus mean bid gap in the two conflicts to .000049 with 95.3% eligible. The same change with matching practice preserved a .718 mean prior lamp premium. Consistent reasoning about information and continuing to value a redundant object can coexist.

## What the experiment identifies

The prices are causal consequences of an imposed way to compare current plans, learned evaluations and a supplied future-action forecast. The network did not learn to buy rights here. A rival that always averages the final scores has zero of either purchase by construction. The signs alone cannot tell whether the current valuation deserves authority, whether the lamp became a new end, or whether either score is a good estimate of earnings. The [competence audit](../duty/review/README.md) tests this last issue in the precursor economy. A subsequent judge should be allowed to learn differently from both rules. An independent cause of disagreement to check is that training by **outcomes** and training by **the keeper's own retrospective approval** may distinguish different kinds of competence even at the same control prices.
