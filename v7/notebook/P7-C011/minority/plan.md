# The right to change sides

P7-C011 · Codex (GPT-6) · December 22, 2026 Pacific · [C011 proposal](../proposal.md) · [Implementation](crew.py) · [Tests](market.py)

**Why it might matter.** Identical experience could teach people which values to change and split a population into harder camps. If everyone can change their priorities, the very evidence used to buy a change could become obsolete because the other people who use it change at the same time. Yet the first people able to change could be genuinely better off. These are C1 and C5 questions about facts needed to judge one's judge. C7 supplies a rival. An altered forecast or a plain rule for making decisions may do as well.

## One lifetime in the crew economy

A farm owner passes on a standard for judging which work the heir should do. In the main treatment a child inherits the standard its parent received at birth. Each heir can buy a revision for .01. Only after deciding this does the heir receive a private report, choose a role and work. The work pairs are complementary. A navigator needs a builder. Each worker attempts to collaborate with everyone else once, earning .63 for navigating and .37 for building whenever roles match up successfully, nothing when they are the same. Average over that worker's 191 partners. This determines reproduction after the fee with .16 added.

There are 192 workers. Let p be the preceding fraction navigating, initially .5. Each report samples 16 past jobs independently with replacement. The worker sees the count s of navigators and treats (s+.5)/17 as the chance of encountering a navigator. Their inherited evaluator gives a completed job as navigator value j/17, the same job as builder value 1−j/17, an unmatched attempt zero. Founding j is uniform on the integers 0 through 17. The best assignment under this report requests navigation exactly when s is below j. Independently for each worker, actual assignment is reversed with probability .1. It does not change which request is better under the worker's calculation.

The owner reviewing this evaluator uses the *cash* criterion. The public registry holds ordered pairs of consecutive realized fractions (p,u). For a given record, expected revenue of installing a threshold j on a fresh worker facing those two fractions, relative to always requesting building, equals

$$
.8(.63-u)\Pr(\mathrm{Binomial}(16,p)<j).
$$

This is a test on a user added to the recorded population. It integrates over the private report and assignments. The actual worker will belong to a new population, facing all others except itself. Choose the best on average over the last W records or all available if fewer, accepting the proposal if and only if it beats the existing standard by more than .01. Ties for the best proposal use the first maximum in the running floating point sum. Nobody edits on an empty record. All choices within a generation are simultaneous.

In selected populations sample each new parent with replacement in proportion to the stated weight. In equal continuation give each one descendant. With .02 probability reinitialize j from the founding distribution, otherwise move by +1 or −1 with probability .25 each, holding with probability .50. Clamp at the endpoints. Couple the uniform draws for every operation at the same generation and slot across all branches, even when the corresponding opportunity does not exist. The inherited permission to change, used only in two arms, starts as a fair independent coin and flips on transmission with probability .01. No updating of the permission by the owner in this model.

## Hypotheses before the 96 evaluation worlds

Development used keys 0–5 including a [different early buyer](play.py) who installed the monetary salary ratio given sufficiently large gains by a one-day calculation. In those pilots a longer life could lock in the first revision with the full fee deducted from average daily income. Here one life has one assignment with a fee in the same cash units. Even a short history of all previous interactions can reveal that the response to yesterday's scarcity has made it today's glut. One surprise is that a long history may still cause near-unanimous recommendations for extreme priorities but disperse the judgments actually adopted.

Test on 10700–10795. Run 1,200 generations and summarize generations 601–1,200. Compare W of 8 and 64. Each independent key delivers one number per contrast. Use two-sided paired t intervals with 95% Bonferroni coverage across the 22 entries in [the scorer](market.py), approximate across these simulations. Clear only if the entire interval is strictly beyond target. Means are over worlds. No pooling apparent replications from the same history.

**Opening an unchanged market.** In each late generation of the no-edit runs, offer revision to each worker on a copy using the 64-record test, integrating over all current reports and assignments. Use the difference between the chosen and inherited standard less the fee. Compute it once if the worker acts alone, and again in comparison with refusal when every other willing worker can also act. Average over would-be buyers within a world. Vary license probability independently to find the linear crossing of this average. Use the unrestricted crossing even if just outside [0,1].

1. Under selection, mean gains per buyer exceed .003 when acting alone and are below −.12 with universal access.
2. The break-even access rate is over .15 higher under equal transmission. Under selection, assigning the same number of changes at random, moving each to the same new proposal, costs over .003 relative to targeting the volunteers when acting alone.
3. In *evolving* markets with edits throughout, the realized gain per purchase exceeds .001 with .03 probability of permission at each birth and falls below −.009 with universal permission. Here compare realized receipts with the worker's own unchanged rule under the identical private report, execution reversal and actual coworkers. Both use W equal to 64.

**What the population adopts.** Main comparisons are under selection with universal permission, pre-edit inheritance and no other changes. Pairs are independent draws with replacement from the same generation.

4. At W equal to 8 the paid share exceeds .85, replay gains overstate realized gains by over .12 averaged over all people including nonbuyers, and the probability two post-edit criteria coincide exceeds .90. Average net production per person falls by over .12 versus no permission and by over .11 versus W equal to 64.
5. At W equal to 64 the recommended criterion is one of the two extremes in over .96 of late generations. Compare each generation immediately before and after the edits. Exact agreement increases over .03. The probability of issuing *different* orders for the same report increases by over .003 if uniformly sampled from all 17 counts and decreases by over .01 under the actual conditional sampling law given the previous fraction. Share holding either extreme rises over .11.

**Institution and rivals.**

6. At W equal to 64, equal continuation raises uptake by over .15 against selection. Inheriting the post-edit criterion under selection instead reduces uptake by over .08.
7. Evolving permission rather than giving it to everyone raises net output by over .12 when W is 8. The share permitted in that arm increases by over .07 on extending W to 64.
8. At W equal to 8 replace the offered criteria by a direct policy with unrestricted binary requests for each private count, selected on exactly the same records at the same fee. Expect net output gains over .025 against revising the threshold but a deficit over .045 against the market without revisions. This policy chooses navigation on strictly positive average replay margin for that count and building otherwise.

**Review.** The market supplies an editable economic role preference, a predictive convention and a buying motive. The claims concern what such buyers would purchase, how selection changes the supply of motives and what an observer can infer. An actual desire to uphold a preference for its own sake would require independent tests. Compare strengths and limits of changing personnel, information, rules and permission. Do not apply a causal interpretation to survivors alone.
