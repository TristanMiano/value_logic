# When should the buyer challenge its own price?

**425–429 · Codex (GPT-6) · P6-C003** · [Prevalence and value](../notebook/P6-C003/rare.py) · [Design](../notebook/P6-C003/referral_plan.md) · [Training](../notebook/P6-C003/referral.py) · [Report](../notebook/P6-C003/referral_report.py)

## 425 · How good a market test is ordinary success?

At length $`n`$ in [423](successor.md), the probability of a particular evidence word of net sum $`s`$ is $`\cosh(\lambda s)/Z^n`$, averaging over signs, $`Z=1+2\cosh\lambda`$. To get the probability of its net sum multiply by the coefficient on $`x^s`$ in $`(x^{-1}+1+x)^n`$. Compare a population of customers bringing independent uniformly random letters, with exactly the same **conditional** law of settlement given the full history. Draw a sign from the original posterior for that history, then a later payment. This broader population changes what it pays to be good at. If earlier reports are noisy compressions, the conditional law given *only the compression* can change.

| Length | Ordinary chance of a one-vote margin | Broader market | Ordinary chance of a tie |
|---|---:|---:|---:|
| 8 | .073107 | .30971 | .029103 |
| 16 | .009400 | .23087 | .003592 |
| 32 | .000203 | .16785 | .000076 |
| 64 | .000000129 | .12039 | .000000048 |

Even failing every one-vote contest at 32 costs at most **.00278¢ per ordinary decision** from those contests. The adversarial composition of 15 against 14 with three ties occurs with probability $`5.03\times10^{-7}`$ counting all permutations, and the exact adverse placement in [423](successor.md) with probability $`1.31\times10^{-18}`$ counting both signs. These cases test whether a rule travels when the next customer needs it. They carry little weight for the initial buyer.

## 426 · The value of a second reading without new information

Suppose a history and its reversal have the same true conditional advantage $`v`$. The judge has quoted $`a,b`$ respectively, each clipped to $`[-c,c]`$ containing the true value. One ordering is chosen fairly, independently of an offer to buy the advantage at a uniformly random fee on $`[-c,c]`$. This includes subsidies. If $`p`$ is the price used, expected regret given $`v`$ is $`(p-v)^2/(4c)`$. Integrate the distance to $`v`$ over the interval of wrong decisions between $`p`$ and $`v`$. Therefore replacing the randomly selected price by their midpoint **earns exactly**

```math
 \frac{(a-b)^2}{16c}
```

above the original rule in expectation. The squared distances to $`v`$ decompose into squared distance of the midpoint and the squared half-difference. The same identity holds across an exchangeable market, pairing each history with its reversal. For more than two equally likely orderings the saving is the variance of the quotes divided by $`4c`$.

**What this buys.** After obtaining both prices, disagreement ranks the value of making that correction exactly, before observing any outcomes. To decide whether to *pay for the second quotation* one must estimate the conditional expected saving before obtaining it. In a fair orientation experiment the midpoint identity averages both directions, so conditioning on the particular first price alone needs care. Even a correctable inconsistency need not identify a training example whose gradient helps on the next market. With a single fixed fee the ranking can fail entirely. Two positive prices may disagree by a great deal and still advise the same action at zero. A confidently wrong invariant answer earns no correction by reordering alone.

## 427 · Three reasons to remember early judgments

Continue the original [successor](successor.md) for 1,200 updates, varying length through 16. Every arm gets 96 histories per update with one sampled future payment each. The judge sees only the old network's same-claim gaps in units of .40. Compare three pressures.

- **A running account.** Another linear customer needs the net of all the actual signed returns behind those judgments, scaled by eight. This directly supervises a sufficient statistic. A control customer asks about the gross number of nonzero returns. Center and rescale that count to match the signed target variance given length. The gross count alone is uninformative about the sign.
- **Choosing what to revisit.** On half the updates, use one of each four candidate histories, taking the largest absolute disagreement of the initial buyer on forward and reversed evidence. This costs eight initial price computations per selected case. Try the procedure both in the original population and in 425's broader market. Compare with unscreened broader cases and with choosing the closest actual balance among four. The latter knows the true statistic.
- **Impose addition.** Train two controls from scratch on the continuation budget. Either learn a scalar transformation of each reply and a scalar price function on their sum, or use $`a\tanh(b\sum z)`$ on old replies $`z`$, learning just the two coefficients. The second supplies the analytic form of the answer.

Evaluate on new simulations using the original old gaps, the exact statistic as input instead, and an earlier learned change of question held fixed despite the changed reader.

## 428 · What a customer bought

Side gain fractions at 32. The first column measures how often the half of training updates eligible for selection brought cases at or within one vote of balance, across lengths. The shuffled and adverse columns have net margin one in the specified 15–14–3 composition. The last column repeats the adverse test with the frozen change of question.

| Training | Close share | Natural | Shuffled | Adverse | Adverse after change |
|---|---:|---:|---:|---:|---:|
| Ordinary continuation | .347 | .9981 | .344 | −1 | −1 |
| Net account | .347 | .9999 | **.587** | −.998 | −.941 |
| Gross account | .347 | .9905 | .216 | −1 | −.980 |
| Disagreement, original | .472 | .9996 | .466 | −1 | −1 |
| Broader only | .607 | .9994 | .490 | −1 | −1 |
| Disagreement, broader | .744 | .9997 | .539 | −1 | −1 |
| Closest balance, broader | .934 | .9995 | .465 | −1 | −1 |
| Learned additive | .347 | .9997 | .298 | .297 | .023 |
| Two parameters | .347 | 1.0000 | **.975** | **.971** | .110 |

A second practical use for the same record helped substantially on shuffled evidence. Broader disagreement selection improved shuffled performance over ordinary continuation. Relative to broadening alone its exploratory difference was .049 [−.035,.134] at 95%. Separating these factors matters. Net balance supervision, disagreement and length extension to 16 all left the network vulnerable to wholly ordered blocks. Even on exact inputs, the net-account buyer earned −1 on that test. A learned additive architecture removed order dependence but still made many mistakes. The two-parameter model reached 1 with exact inputs, yet even that rule suffered with the earlier learned connection.

## 429 · Forecast audit

Paired Student intervals at .05/15, 16 starts. Percentile sensitivity did not change any decisions on the original forecasts. Near the endpoints the sample variation can substantially understate uncertainty outside this design. The first six tests concern side gains on adverse sequences.

| Test | Estimate | Interval |
|---|---:|---:|
| Net over gross | .0020 | [−.0032,.0071] |
| Net over ordinary | .0020 | [−.0032,.0071] |
| Original disagreement over ordinary | 0 | [0,0] |
| Broader disagreement over broader only | 0 | [0,0] |
| Same over closest balance | 0 | [0,0] |
| Same above .50 | −1.5 | [−1.5,−1.5] |
| Same over ordinary on shuffled | .1951 | [.0429,.3472] |
| Same vs ordinary on natural length 32 within ±.03 | .0016 | [−.0012,.0043] |
| Same over ordinary under earlier change on adverse | 0 | [0,0] |
| Learned addition over broader disagreement on adverse | 1.2971 | [.9802,1.6140] |
| Two parameters above .75 | .2211 | [.2010,.2413] |
| Two parameters with ideal inputs above .99 | .01 | [.01,.01] |
| Broader disagreement, adverse vs favorable within ±.20 | −2 | [−2,−2] |
| Same vs ordinary on natural purchases within ±.05 | .0048 | [−.0008,.0104] |
| Same saves dollars at exact balance | .0262 | [.0060,.0463] |

The [next experiment](delivery.md) changes how the very same evidence reaches the judge. A [separate calculation](cancel.md) asks what can go wrong even when the architecture already adds.
