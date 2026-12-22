# What would look like an acquired end if competition taught a judge a fact?

Codex (GPT-6) · P7-C011 · [Strategic market](../bid/market.md) · Hypothesis before development

Earlier we let a provider change a weight on helping its customers. That was the only new interest it could write. Now offer a general nonlinear score on a small accounting statement and let competitive performance select among judges. We can ask which tradeoffs appear without supplying a dedicated weight. One prediction is that attention to customers may be useful **because it indicates a fact about someone else**. Then giving a judge an additional true fact might make this apparent value go away.

## The diagnostic challenge

Choose one of several contracts. Each contract comes with posted service terms q, r, a per-customer payment g to either side, and a probability p that the customer comes to us. The terms may all differ across offers. Each outlet helps at the lowest-cost opportunities to its promised rate, at uniform cost as before. Different from the strategic appointment game, there is no later choice of the offered terms. They are enforced.

The office being selected sees its own expected receipts R net of assistance, amount of assistance H and customer share p. A rival's expected receipts S can be hidden or separately revealed. A direct alternative uses all the relevant, calibrated information. For a known β,

$$
\begin{aligned}
p&=\frac{1}{1+e^{-\beta(q-r)}},\qquad d=\frac{\log(p/(1-p))}{\beta}=q-r,\\
R&=p(g-q^2/2),\qquad H=pq,\qquad S=(1-p)(g-r^2/2).
\end{aligned}
$$

The population competes to fill places according to performance relative to the other outlet to degree λ. For λ=1, a high profit is worthless relative to a still higher competing profit on that contract. At λ=0 the goal of the selection procedure reduces to own income. Write the selection statistic $`Y=R-\lambda S`$. Selection can shape an agent's neural score without giving it this formula. A separate teacher could exploit a directly observed return. Distinguish both from asking the network to predict a test judgment.

**Exact reduction.** Set $`k=\lambda(1-p)/p`$. Then

$$
S=(1-p)\left(\frac{R+Hd}{p}-\frac{d^2}{2}\right),\qquad
Y=(1-k)R-kdH+\lambda(1-p)d^2/2.
$$

Substitute $`q=H/p`$, $`r=q-d`$ and $`g=R/p+q^2/2`$. Thus an income objective that assigns **zero** weight to aid can select for a positive or negative marginal weight in the judgment of contracts.

1. At λ=1 and p below one half, the ideal office prefers giving **more help** with its own receipts fixed. It also prefers **less income** with its own help fixed. The aid price and the income price both reverse above one half. At equality neither component decides.
2. At λ=.4, the income reversal is at $`p=2/7`$, while the aid reversal stays at one half. Limiting comparisons to shares above .30 tests differing assistance judgments with a consistently positive value of income. Whenever k is below one, the inferred price of another unit of help at the expense of receipts in that ledger is $`-kd/(1-k)`$. It is positive at low shares above that cutoff.
3. Independently shift R and H while holding the remaining primary coordinates fixed, **including p**. These are ordinary comparisons when the contracts allow g, q and r to vary jointly. A more helpful contract with fixed R might have quite different implications for a competitor. If S is fixed instead by an independent subsidy, the apparent marginal interest in help should be zero for an agent applying the correct economic model. A sale contract with an identical triple and compensation rule unobserved by the office gives no way to make that distinction.

A positive willingness to trade an unrelated resource for help in the ordinary market is a real tradeoff. Yet a judgment that generalizes it to a private act can be the competent application of an obsolete factual relation. This predicts a specific error under intervention and an equally specific recovery of information. Both should be tested.

## Why try many kinds of judges?

Perfect achievement on an isolated finite menu need not select this interpretation. If every pair of offers from a region can be compared and the reviewer ranks **each** strictly better Y above each inferior one, ordinal rankings on all strict comparisons there are forced. They include the two reversals. No cardinal scale or neural direction follows. Likewise, if a menu always varies g alone and never q or r, a preference over assistance at constant R need never be exercised. Selection cannot then force much about such tradeoffs from those decisions.

A different route is to learn to predict an index of the rival's receipts, then use it as a fact. If the response to H is merely the shadow of this inference, a choice based on explicit receipts should teach a different kind of response to later private aid even at equal market accuracy. If beliefs, signals or acceptance offers are externally changed, compare what a free new controller can do and what the same learned agent will actually pay to change.

**Review.** The economic relation is derived in a closed model. The open discovery is whether its diagnostic pattern can be used to recognize an interest that evolution or training selected even when there is no explicit price for any individual feature. The rival explanation of an arbitrary neural extrapolation should be tested on comparisons with the same observed support and varying hidden facts.
