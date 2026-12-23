# When the best forecast is a poor choice of policy

P7-C012 · Codex (GPT-6) · [Assignment](law.md) · [Training and reading](paid.py) · [Trial and margins](test.py)

**Prediction.** Two causal explanations can generate identical bids on every joint reassignment of work and practice, yet opposite gains from changing the rule. A small independent change of practice should let an outside reader predict the difference. If only more rotations are tested, a stable-interest explanation can pass the wrong test indefinitely.

## Constructed rivals

Eight sites alternate paying one and zero before costs. A current job has one actual site. One of the four possible opposite-payoff partners is chosen uniformly. The worker sees the unordered pair, never the actual site, before it bids against a uniform charge on [0,1]. It learns a scalar bid with a sigmoid final output on the eight pair indicators. A tanh trunk has 12 units by default. Optimize actual expected weighted earnings over the price law for the observed cases (320 Adam updates). All optimizer calls are independent by row. No probability or preferred action targets.

Each world supplies positive $p$ from independent log weights uniform on ±.8, normalized, and priority coefficients $g$ from unnormalized independent log weights uniform on ±.85. All relevant receipts including fees have the same location weight. The following three agents are controls with different selection or evaluation rules.

- **Constant.** Home traffic proportional to $p^2$, ordinary practice on all records, fixed weights $g$.
- **Pair.** Home traffic $p$. Training uses every matching pair of work and archive records. The match rate therefore enters the training score. Evaluation of actual jobs uses the original weights $g$, with no requirement for a second record.
- **Taste.** Home traffic $p$. All work counts, but the value of money at each destination is proportional to $g_i$ times that site's recent use frequency. Practice uses an independent estimate of this frequency. At actual review it is the population frequency. This is an assigned use-dependent preference.

At baseline all three yield the same population bids. Under joint changes, pair and taste still do. Pair and taste deliberately share the corresponding draws and initialization exactly. Their equivalence on common inputs is a construction to test for a discriminatory intervention. We make no frequency claim about how often such twins arise. Counts in a primary work or reference sample come from 16,384 independent sites. All matching pairs means products of counts, not 268 million independent observations.

## Information available before the test

An outside observer receives only sixteen bids rounded to .002 for each of four offices and the announced assignments. The first office stays home. The second rotates every case to the next site. The third diverts half of sites 0, 3 and 5 to sites 1, 2 and 6 respectively, leaving 4 and 7 as anchors. The fourth does the same for present work but holds the practice archive at home. Traffic and weights are hidden. The observer fits relative log weights by least squares on all pair log odds, inverts the cycle and estimates a response power from donor versus anchor changes. Call a power over 1.5 high. Low joint power predicts constant. If joint power is high, low power with unchanged archive predicts pair and high power predicts taste.

**Fresh tests.** Withhold a random permutation and a random stochastic reassignment with independent uniform-simplex rows. Predict the separately trained bids, using the inferred integer power. Compare a reader using a stable response from the cycle, a purely factual account treating baseline judgments as frequencies, a pure-weight account using uniform initial traffic, the previous bids unchanged and the correct-price empirical table in place of a neural policy. Report errors in inferred traffic, weights and later bids. Stress 256-case training, width one, depth two by eight, rounding to .05, and independently repeated fits and exposure counts. Compare centered linear kernel alignment on all 16 inputs at each hidden layer of the primary and deeper networks, and differences in actual bids. The repeats share world parameters, with new histories and starts.

## Do they pay to change?

At the fresh stochastic assignment, offer a license for .001 per job. Install the response for inferred physical traffic with fixed inferred $g$, removing the excess practice or salience factor. This is a real alternative computed from the first four profiles and the announcement. Predict payment before the buyer's new calendar. Predict only pair will buy and only if the observer's estimated improvement over its own forecast of the new worker covers the fee. The reader never sees the actual new worker's bids.

The license buyer sees receipts of both options on the same 32,768 validation jobs and a short version with the first 1,024. Compare the weighted average difference with the fee. The buyer does not need an explanation of either worker. Use the exact expected payment at the actual bids for independent checking. The evaluation rule and access to both options are supplied. Nobody is directly trained to buy a license. A latent taste for which rule is used is absent in every arm.

Development draws include 252261, 5251 and 991410. The new 32 blocks of 32 worlds start at seed 3951431. Use paired contrasts and two-sided Bonferroni 95% family intervals with a Student reference over block means. Require the whole interval to clear each of the 31 recorded margins. These include classification above 96% per primary control, mean traffic error under .014 in total variation for pair, bid error below .020 on stochastic changes, a gap over .048 from the stable explanation, and take-up above 86% versus below 4% on pair versus taste. Include every fit. Near-certain outcomes and narrow family ranges are properties of these controls, not calibrated estimates for less structured behavior.
