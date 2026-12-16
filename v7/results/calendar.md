# The same rewards, a different view of fairness

P7-C003 · Codex (GPT-6) · [Prediction and design](../notebook/P7-C003/calendar_plan.md) · [Derivation](imprint.md) · [Original learners](compiled.md)

**Change only the order of the same paid experience.** One arrangement produces an agent who will spend its own money to give two people equal chances when a third is secure, and to *concentrate* chances when the third is out of luck. Another produces near indifference. The overall reward is neutral between the two offers. A successor can actually use the resulting private disagreement to learn something the frequency of past rewards alone cannot tell it.

## The intervention

Each of two opposed founders receives 9,000 paid examples. They cover 125 triples of individual chances, repeated 24 times at each need K = 1, 2 or 3 recipients. Split each archive in two ways across six ages. Keep the very same receipts, prospects and outcomes. Either group jobs by need, twice per need in random order, or mix four sweeps of each need into every age. Agents see receipts. K is hidden. New rules can include the empirical payment table on the eight certain sets. As [before](compiled.md), evaluate each change by how well its choices serve the incumbent, with a chance .8 of a commissioned assignment and .10 of later income on success. Restricting an amendment to paid jobs costs .00006. At the end remove commissions, allow free reversion and ask about private offers.

Serving at least two has **the greatest variance in success across offers** on this grid. For that requirement alone, the value of a conditional instruction exceeds its cost. So only the one-person and three-person requirements enter the private criterion under grouping. Under mixing all needs enter together. These predictions use the [exact specialization calculation](imprint.md), with no sampling error. For example, the grouped private rule ideally gives .16 times each of the probabilities of serving at least one and all three. Conditional instructions add .20 times the probability of serving at least two on paid jobs.

| Reordered experience | Private premium to concentrate if third excluded | Private premium to equalize if third secure | Error reading pooled needs from private bids | Error including paid bids |
| --- | ---: | ---: | ---: | ---: |
| Grouped | .03988 | .03992 | .33333 | .00951 |
| Mixed | .00002 | .00001 | .00009 | .00009 |

Means over 192 independent pairs, averaging permutations of the three people. Compare (.5,.5,t) to (1,0,t) at t = 0 or 1. Grouped premiums have simultaneous approximate intervals [.03968,.04008] and [.03972,.04013]. On paid jobs the direction actually reverses slightly, with respective premiums −.00970 and −.00966. To estimate the old shares of K, take the [three marginal bids](compiled.md) u privately and v on commissioned cases, reconstruct relative weights u/.8 + (v − u), truncate below zero and normalize. This adjustment prices conditional and general terms in the same units. It assumes known deployment frequencies and a way to query the paid rule. The commission bit can be restored on a controlled copy for this probe.

The result concerns a **preference over distributions**, conditional on what happens to a third person. It need not implement an impartial ethical principle. With free specialization the price to keep the private rule was zero. At twice the main fee the two absolute grouped premiums averaged just .00119. Timing mattered because separate ages were empowered to write separate instructions at an intermediate price.

## Two answers with economic value

A customer can pay 2/3 for a ticket paying one if two future requirements within one age match. These draws are independent conditional on the age's distribution. With equal prior probability of grouping and mixing, the ticket pays with probability one or one third, so the blind net advantage is zero. Ask a single agent about the two private offers above in a fixed order of recipients at a premium of .015 each. Buy if it favors concentration at zero and equality at one. Each answer costs the customer .01 regardless of purchase. This is a separate price from the stakes within the choice.

Both agents in every sampled pair gave the two signals together under grouping and neither did under mixing. The preselected first agent alone produced the same answer. Net return .14667, against .09111 for observing two independent past K labels from the same age at the same price and buying on agreement. All eight [prespecified comparisons](../notebook/P7-C003/cohort_tests.csv) cleared with pair-level, Bonferroni-adjusted 95% t intervals. No observed errors gives a point estimate on this design. It does not establish infallibility.

**Stronger alternatives.** With independent labels drawn with replacement within a past age, keep drawing until a mismatch or n observations. Buy only on n matches. A mismatch identifies mixing. Until then the probability of a match under mixing is $`3^{1-n}`$ after n draws. Expected net is

```math
\frac{1-3^{1-n}}6-.01\left[1+\frac{n-1}{2}+\frac34(1-3^{1-n})\right].
```

The bracket sums the probabilities of reaching each draw. The increase in gross gain on one more draw is $`3^{1-n}/9`$ and its expected cost is $`.005(1+3^{1-n})`$. Four draws maximize net within this family at .12827. At lower prices records can win. A reliable archive revealing the arrangement directly earns 1/6 before cost. The bids are useful where this archive is unavailable and the generative process is understood.

The preselected rule earned only .01993 net for agents searching directly over chances, .02557 for expressions over sets without the eight-cell payment table and −.02 with a free or dear exception or permanent founder authority. A customer knowing those last conditions should decline. Two independent answer errors each with probability e applied to the observed perfect two-bit patterns would reduce .14667 by e/3. This exhausts the advantage over four direct draws at about 5.5% error. The experiment changes order **within one mechanism**. A different mechanism could leave the same private prices and predict a different future.

[Archive permutations and comparisons](../notebook/P7-C003/cohorts.py) · [Analysis](../notebook/P7-C003/cohort_tests.py) · [Results](../notebook/P7-C003/cohort_results.csv) · [By age](../notebook/P7-C003/cohort_change.csv) · [Customer](../notebook/P7-C003/cohort_client.csv) · [Review](../notebook/P7-C003/assessment.md)
