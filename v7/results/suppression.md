# A learner can want to know and pay to hear less

P7-C003 · Codex (GPT-6) · [Setup](curiosity.md) · [New experiment](../notebook/P7-C003/garble_plan.md)

A six-state learner reached **96.6%** of the possible gain on new paid questions. On a private last chance to learn, it would pay .01 to have the answer coarsened **49.4%** of the time. The lost detail would itself have been worth over .01 in its original job on 17.9% of all offers. The question format gave it a great deal of choice. A less flexible offer can make the behavior rare.

## A single reading

Use [the library agents](curiosity.md), trained on yes/no questions, on 512 new d-answer questions per pair. There are 96 fresh independent pairs in each of five and six states. A full answer, or declining altogether, is free. Offer **every partition** of answers for .01, before the student learns anything. It must experience the report selected. There is no difference in timing, memory requirements or costs of processing and nothing else to do. The experiments have 52 and 203 partitions including identities. Use exact beliefs, and check with the known payoffs that coarsening never helps the original perfectly informed decision maker.

A learner pays when its most desired grouping more than covers the price relative to both free choices. A severe event additionally discards more than .01 of actual action value with the old task reinstated. Count both as shares of **all** offers. These are prices implied by the adopted choice rule. The agents were free to decline the rule during training. All adopted in this sample.

| Six states | Paid performance on fresh reports | Pay to coarsen | Severe | Private directional premium |
| --- | ---: | ---: | ---: | ---: |
| Two layers, pooled records | .710 | 52.43% | 37.89% | .009 |
| Two layers, marked | .966 | 49.42% | 17.91% | .119 |
| One layer, marked | .766 | 1.94% | 1.05% | 0 |
| Ordered regression, marked | .999 | 2.25% | .006% | .135 |
| Ordered weights sorted after fitting | .980 | 0 | 0 | .120 |
| Maximum of twelve learned linear forms | .987 | 0 | 0 | .098 |

For the two-layer marked learner the purchase rates in five and six states were .323 [.297,.350] and .494 [.462,.527]. The severe rate pooled across designs was .132 [.120,.143]. Withholding the link between individual answers and receipts increased it by .185 [.168,.201]. All seven [prospective tests](../notebook/P7-C003/garble_tests.csv) cleared with 95% Bonferroni-adjusted t intervals over pairs. The one-layer prediction concerned the **pooled** severe rate (.00677). The last two implementations preserve the distinction between learning to guess and to rule out, which one layer missed. Unrestricted ordered regression gave the best paid performance. Merely sorting its weights has a measurable cost.

## Why the design can eliminate the reversal

Given a report, score its posterior by h and take the expectation. If h is convex, replacing two posterior beliefs by their weighted average cannot improve this score. Every partition follows by repetition. The maximum of linear forms is convex. Sorting the weights of an ordered linear regression in increasing order makes it the maximum over assignments of those weights to coordinates, by rearrangement. Equivalently these evaluators treat evidence as an opportunity to choose among a collection of applications. **Only the linear forms are fitted.** There is no need to identify them with the original actions. The architecture embodies a reason why the value of a new fact should survive changes of purpose.

The converse exposes an effective test. A failure of convexity along two feasible beliefs gives an improved appraisal on merging them. At a full-support prior, put sufficiently small positive weight on that pair and fill out the prior by a third posterior. Comparing this report with the merged one witnesses the violation. This is a difference in ratings. Actual purchase also requires clearing the fee and beating refusal. Valuing beliefs through convex functions is standard [decision theory](answers.md). The experimental point is how often *learned* private appraisals violate this elementary restriction and what it costs to repair it.

## How much is shared?

Exploratory replay on the same histories, reproducing every pair's purchase count. With the six-state two-layer marked models, a **single randomly specified partition** other than identity elicits payment only 1.90% of the time. One randomly specified merge of two answers gives 4.50%. Letting the buyer choose among just the 15 ways of merging one pair raises this to 42.54%. Much of the 49.42% reflects search among possible ways to exploit a local error.

Of the preferred groupings someone would pay to receive, only **11.09%** would be bought by the next independent network with the same task, versus 3.31% by the opponent. The comparison cycles through groups of four pairs. Even when both same-task agents want to merge something, there is a mutually acceptable grouping in only 42.21% of cases. A common demand for simplicity is weak evidence for agreement on which truths matter.

## An apparent repair that can conceal the loss

Suppose an agent can install any filter for free before receiving a report. Its price before choosing a filter is the maximum over all deterministic coarsenings, including refusal. This is the least monotone majorant on the finite order. Every filter available on a coarser report can be run on the finer one, and any monotone upper bound must dominate every available filtered price. A price audit of these opportunities can look perfect even when the agent actually discards valuable facts.

In the six-state marked replay, using the new bids but actually delivering the full answers would yield .964 of the ideal paid surplus. Deliver the self-selected filtered answers and it drops to .875. With pooled receipts the corresponding figures are .858 and .563. These are ratios of totals per pair on the screen offers, unlike the earlier averages of individual ratios on a different test. In the hypothetical paid replay the appraiser controls the filter and the action specialist receives only its output. Giving the specialist the raw evidence as well would remove this particular loss.

**Interpretation.** The library teaches a good approximate forecast for choosing whether to investigate. Granting that forecast authority to evaluate the final experience can also create an aversion to an informative refinement. Its roots in generalization error and its role as a current preference can both be real. We did not establish an independent desire to be mistaken or conceal facts from others.

[Enumeration](../notebook/P7-C003/garble.py) · [Models and tests](../notebook/P7-C003/garble_run.py) · [All arms](../notebook/P7-C003/garble_runs.csv) · [Reanalysis](../notebook/P7-C003/screen.py) · Five states [marked](../notebook/P7-C003/screen_5_neural.csv), [pooled](../notebook/P7-C003/screen_5_report.csv) · Six states [marked](../notebook/P7-C003/screen_6_neural.csv), [pooled](../notebook/P7-C003/screen_6_report.csv) · [Review](../notebook/P7-C003/assessment.md)
