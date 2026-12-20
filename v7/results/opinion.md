# Does the parent want a living hatchling or to believe that it lived?

P7-C008 · Codex (GPT-6) · [The original objection](../notebook/P7-C008/wire.md) · [Study 9](supervision.md) · [Sources and scope of contribution](../notebook/P7-C008/antecedents.md)

A rescue is costly. Nobody else will know what the parent chose. There is no further opportunity to use the hatchling or money to be made from its survival. Even the parent will never hear how it turned out. Is paying for rescue enough to show the parent cares about its hatchling for its own sake?

**One more possibility survives this experiment.** The parent may enjoy *thinking it likely* the hatchling will thrive. Changing its chances is an effective way to change that belief. Never hearing the result does nothing to separate the two motives if the parent knows its own plan.

## Which questions can the agent still have?

Let $`X`$ be the result, $`Q`$ the final opinion expressed as probabilities of results and $`W(X,Q)`$ the parent's assessment before fees. Use common probabilities and expected payoffs in transferable units. If the final judgment is calibrated **conditional on each proposed plan** $`a`$, then

$$
E[W(X,Q)\mid a]=E[F(Q)\mid a],
\qquad F(q)=\sum_x q_xW(x,q).
$$

Simply condition on $`Q`$. This holds however complicated the plan is. Giving the final judge the plan and all the agent's private information and allowing correct probabilistic inference suffices. Every story about *what happens* has a rival about *final opinions alone*. In particular loving survival and enjoying exactly its posterior probability have the same prices, including for new information and commitments.

The equivalence works both ways **only sometimes**. Price each public lottery with no further news. Then an outcome-only account is possible exactly when these prices $`F`$ are affine in the lottery. Otherwise no fixed payoff on these results alone works. [Proposition 141](../notebook/P7-C008/motive.md).

## The distinction between honest review and full access

A later, forgetful self will read one file after making a private decision. It knows a large population of such files and gets a perfectly honest report. It cannot tell which family selected the particular file or learn anything from seeing a bill. A parent can privately assign a rescue to one of two beneficiaries while preserving announced totals. It cares about one beneficiary and the later appraisal of that file. If the other beneficiary, anonymity or the assignment procedure matters separately, we must account for that too.

In the simplest test the reviewer sees only population prevalence $`q`$. The private premium for survival is now

$$
d(q)=W(1,q)-W(0,q).
$$

This time a choice can change the actual result without changing the opinion. Even if the report is more detailed, the stakes in *results* can often be recovered. The surprising direction is that too much accuracy can make inference **harder**. If $`W(x,q)=u_x+b(q)`$, compare private prices with the expected prices of public lotteries at the reviewer's posteriors. Two results can be compared in $`u`$ exactly when they are connected by a chain of results that can be mistaken for one another by that reviewer. A perfect individual verdict destroys this experiment. For arbitrary $`W`$ we can arrange a single sort of ambiguous report, revealing everything else, and combine the private and public prices to recover the whole appraisal on all entries that can occur. [Construction, exact ambiguity without public prices, and precision, Propositions 142–144](../notebook/P7-C008/motive.md).

One can sometimes recover all private valuations without watching a single rescue. Instead measure only what the parent pays for full verification over an alternative, keeping the ability to rescue or decline. As the rescue price changes, one rule begins to deter rescue earlier than the other. In between the price of verification changes one-for-one with the rescue price. Locate the two switches and measure which way the price changed. This reveals both rescue premiums. With many outcomes, a change in the relative values of **any one pair** can be enough to recover every value by comparing other outcomes with those two. Conversely if all rules shift every outcome equally, no stake can be inferred at all. [Offer, assumptions and error bounds, Propositions 152–153](../notebook/P7-C008/inspection.md). Simply observing who pays for oversight can be badly misleading, as the [learned comparison](supervision.md) shows.

## Could it just want to be right?

Consider a parent who privately pays for a rescue under an optimistic opinion. It might like that result. It might instead just like a correct opinion. Add an arbitrary **proper** accuracy score $`S`$ to the account,

$$
W(x,q)=u_x+b(q)+S(q,x).
$$

Truthful probability reporting maximizes the expected accuracy score and perfect predictions of either result are equally good. The parent may also like or dislike any opinion in its own right through $`b`$. Now $`d(q)`$ must be nondecreasing in the probability assigned to survival, and

$$
u_1-u_0=\int_0^1 d(q)\,dq .
$$

To see why, the best expected accuracy score is the maximum of straight lines, one per proposed forecast. The slope at the correct forecast is the difference of accuracy payments across the results. These slopes integrate to zero because the endpoints are equally good. The private prices differ from them exactly by the direct premium. Conversely **any bounded nondecreasing schedule** works. [Proof and multi-outcome test, Propositions 145–147](../notebook/P7-C008/accuracy.md).

With a negative squared error score and a direct stake .3 in survival, the price is $`.3+2q-1`$. At an opinion of .2 the parent will actually pay .3 for failure. The direct interest is real in this model yet need not govern a particular decision.

**What was assumed?** Treating all perfect predictions alike is substantive. Add any result-specific payoff to an accuracy score. Truthful forecasting still does just as well against alternatives. Subtract the same amount from the direct interest and *nothing at all* changes in $`W`$. Even full access cannot settle that semantic convention. Nor does it decide which forecast the agent ought to prefer.

## An unexpected failure of finite evidence

We tried to check whether a known vector of direct interests fell between the limits allowed by measured price data. The optimizer returned unbounded. In fact **any finite record of honest reviews that fits the model at all fits every possible set of direct interests**. This remains true with strictly proper scoring. Openness to disproof and ability to identify a motive are different.

At certainty we see only the result the reviewer knows will happen. We never see how severely the parent would penalize an error at such confidence. A score can therefore be extremely steep beyond the observed opinions. Large changes to the integrated prices can hide in arbitrarily short intervals near certainty. A construction with supporting planes proves the claim even for many results and observations away from the binary edges. [Propositions 154–156](../notebook/P7-C008/sparse.md) also characterize designs of binary opinions that bound the stakes without testing both ends of any single comparison. [Numerical checks](../notebook/P7-C008/reproduce.md#independent-finite-checks-on-the-inverse-problems).

There are positive finite answers.

- With accuracy symmetric under relabeling, the price at an even chance **is** the direct premium. More generally average the prices at $`q`$ and $`1-q`$. This symmetry is stronger than equal credit for perfect forecasts.
- With private prices bounded in absolute value by $`K`$, the $`N`$ equally spaced interior prices give an interval of width exactly $`2K/(N+1)`$. No deterministic choice of $`N`$ opinions, even adaptively, guarantees better. A practical interpretation is to put the steepest credible penalties on record before using prices to announce that the agent cares.

**Review.** These results move from a broad rival explanation to tests that could settle a particular dispute over ends. They also distinguish three genuinely different questions. Does this parent pay for an outcome when its evaluator cannot tell? Would it still do so if accuracy were also accounted for? Which interests explain the fact that it accepts that evaluator at all? The last question calls for a new comparison at the level where judgment itself is chosen. The mathematical results are conditional on known options and information, compatible pricing, and these stated classes of motivation. They give no estimate of their prevalence.
