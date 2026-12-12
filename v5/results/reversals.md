# Learning the price of advice from one bit of feedback

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3 and C7. [The market](demand_from_advice.md) · [Rate proof](reversal_rates.md) · [Fallibility](fallible_dispatch.md)

A purchasing office is new to the business. It cannot see customer outcomes, dispatches, the forecasts or even whether following a recommendation helped. On a paid case it can ask one question.

> Did the dispatcher change her decision after consulting the forecast?

If the answer is yes it does not learn in which direction. Can it use these answers to learn when to buy? **Across relative costs, the median cost on cases where the decision changes recovers the original forecast. The smaller accumulation of changes on either side of any proposed cost gives the value of advice at that cost.** Correct for which offers were actually bought. The rule can improve its future purchases while learning this information from the purchases it makes. The rate depends sharply on how often inexpensive offers arise.

## The experiment

Use one direction of the [site-choice model](demand_from_advice.md). The state-dependent payoff difference before cost is $`Y\in[-1,1]`$, its mean $`m`$, the conditional mean after advice $`X`$, so $`E X=m`$. The desk acts for positive expected net payoff at relative cost $`s`$, before and after advice. Reversing both choices for the opposed objective produces exactly the same change bit. The calendar presents fresh independent cases. Relative costs are uniform on $`[-1,1]`$, independent of everything about the particular case. The buyer sees both $`s`$ and the fee $`f`$ before paying. The true expected advantage before the fee is

```math
G(s)=E(X-s)_+-(m-s)_+,\qquad g=G(m).
```

We use an outside evaluator who can measure surplus. Neither cash outcomes nor a running balance supply extra information to the learning office. The desk has its actual evidence, while the office begins with no probabilities for demand or the distribution of the advice. Advice reveals fresh information held by the desk after purchase. Its operating quality is a meaningful assumption. We will see exactly where it enters.

## Why counting changes works

Let $`c(s)`$ be the probability of a change if advice is bought at cost $`s`$. Except at immaterial ties,

```math
c(s)=
\begin{cases}
\Pr(X\lt s), &s\lt m,\\
\Pr(X\gt s), &s\gt m .
\end{cases}
```

This is the absolute slope of $`G`$ almost everywhere. On the left the original choice would accept and the improved one sometimes declines. On the right these roles reverse. Integrate over costs. Since $`E(m-X)_+=E(X-m)_+`$, the two masses meet at equal height.

**Theorem 18.** Write $`L(s)=\int_{-1}^s c(x)\,dx`$ and $`R(s)=\int_s^1 c(x)\,dx`$. Then

```math
L(m)=R(m)=g,\qquad L(s)+R(s)=2g,\qquad
G(s)=\min\{L(s),R(s)\}.
```

The unconditional probability of a change under universal purchase equals the largest willingness to pay in the chosen payoff units. If $`g>0`$, the median relative cost conditional on change is uniquely $`m`$ by the strict peak of $`G`$. This holds even with atoms in the forecast distribution. Once $`m`$ is known, the slopes above identify the distribution of the projected forecasts, including any residual mass at the mean. The rule uses no assumption that reversals always help on the particular outcome. Realized returns may go down.

**An example.** If $`X`$ is equally likely to be $`-.6`$ or $`.6`$, half the decisions change throughout $`(-.6,.6)`$. At $`s=0`$ the forecast is worth .3. At $`s=.5`$ it is worth .05. No statistic of the *local* disagreement probability alone can tell these apart. At a fee of .1 the office should buy in the first case and decline in the second. The distance to the end of the region of reversals is what is being priced.

**Multiple goals.** In a finite market run one copy for each positive-frequency comparison. The job frequencies in calendar time may differ. Apply the [spanning test](demand_from_advice.md#when-are-enough-distinct-jobs-present) to the resulting conditional medians. The office need not even know which buyers want opposite deployments. If additional reasons for action change where the relative cost is zero, or change the utility scale, these correspondences must be established separately. Common beliefs about a wrongly calibrated service can also generate coherent counts. Actual performance or independent checks are needed for the interpretation as fact.

## Learning from selectively purchased advice

Suppose $`\Pr(f\le x)=(2x)^\alpha`$ on $`[0,1/2]`$ with $`\alpha>0`$. A small $`\alpha`$ gives frequent cheap opportunities. Use batches of 1, 2, 4, 8, … cases. Begin with a zero curve. In a batch of size $`n`$:

1. Use the estimate $`\widehat G`$ from the preceding batch. Pay for advice when the fee is at most $`\max(\widehat G(s),b_n)`$. Clip prices to the available interval. Use
   $`b_n=\tfrac12 n^{-1/(1+\alpha)}`$ for $`\alpha\le1`$ and
   $`b_n=\tfrac12 n^{-1/(2\alpha)}`$ for $`\alpha>1`$.
2. For each purchase that changes the decision, store the relative cost and weight $`2/(n p(s))`$, where $`p(s)`$ is the probability of purchase at this cost, computed from the threshold and the known fee law. Store nothing from other cases except the batch count.
3. Sort the weighted costs. Sum the weights below and above the next query separately, take the lesser sum and clip it at a half. This gives the next estimate. A weighted median estimates the original mean. A batch without changes uses a zero curve and can report zero as a provisional mean.

For a query at an observed cost give a tied change to one side only. Independent continuously distributed future costs never tie. Inverse weighting gives unbiased estimates of the two masses **before** taking the minimum. Dropping the weights would count cases according to their chances of purchase, distorting the service's estimated value and potentially shifting the median. Dropping the minimum trial price can permanently silence an initially skeptical office.

Processing a batch uses at most $`O(n)`$ stored pairs, $`O(n\log n)`$ operations for sorting and processing, and binary search for each lookup. A read-only previous list suffices during collection. The bounds use real arithmetic and independently sampled offers. They are not a bound on bit complexity or a requirement that every implementation remember all pairs.

**Theorem 19.** In this model the minimum worst-case cumulative expected regret through $`T`$ opportunities, over **all** adaptive buying rules receiving just this feedback, has the following orders. The same simple procedure achieves the upper bounds.

| Frequency of cheap quotes | Cumulative regret | Mean squared error of the original forecast after $`T`$ cases |
| --- | --- | --- |
| $`0\lt\alpha\lt1`$ | $`\log T`$ | $`1/T`$ |
| $`\alpha=1`$ | $`(\log T)^2`$ | $`(\log T)/T`$ |
| $`\alpha>1`$ | $`T^{(\alpha-1)/(2\alpha)}`$ | $`T^{-(\alpha+1)/(2\alpha)}`$ |

The first column of rates allows every law on $`[-1,1]`$. For the factual error assume $`g`$ bounded away from zero and compare procedures attaining the stated regret order uniformly. No faster worst-case squared accuracy is possible for them in general, even allowing an arbitrary decoding of the entire observed history. A buyer willing to waste many more fees could simply purchase every time and estimate the median at order $`1/T`$ squared error. At $`\alpha=1`$ the cost of learning while acting is a logarithm per terminal estimate, and a second logarithm for having to act well along the way.

These are expected costs relative to a buyer who knows exactly when to buy. Both parties still pay for all the useful advice they take. Near the extremes of relative cost, the forecast is rarely useful and so is rarely bought. The probability of learning from it there is tied to the **derivative** of its value. The [proof](reversal_rates.md) uses this link for both an upper bound and a family of forecasts that makes the lost evidence matter to profitable jobs well inside the market.

## Scope and alternatives

This is a path from practical feedback to a working buyer. The estimate of the mean comes from the same list used to price changes. The [inverse guarantee for every competent buyer](advice_precision.md) has a different quantifier. A buyer can retain enough for accurate transactions while losing facts obtainable more precisely from its entire learning history.

- A desk willing to disclose its original threshold can supply the answer almost directly. A buyer seeing independent realizations of $`Y`$ can average them. These are powerful alternatives with different information rights. The lower bound allows even a direct statistical learner with the same change bits, offers, storage and freedom to select cases.
- The office can learn without seeing the outcomes **because the desk makes calibrated decisions**. If the desk never revises, the data cannot distinguish genuine irrelevance from stubborn error. An [independent audit of agreements](fallible_dispatch.md) addresses a difference that selective observation of reversals alone can miss.
- The algorithm prices whether to consult a better source by looking at the decisions it changes. There is no need to train a separately named meta-model. The office's work can be compiled into one direct map from its weighted records and the offer to a purchase. Its information advantage is the cross-cost identity.

[Hanawal and colleagues](https://proceedings.mlr.press/v54/hanawal17a.html) and [Verma and colleagues](https://arxiv.org/abs/2010.12353) already study sequential selection without ground truth through observable disagreements and dominance assumptions. The latter parameterize contextual disagreement probabilities. Here the relation is between the joint family of thresholds and calibrated forecasts. A later decision can reverse a correct earlier one, and a local disagreement rate alone need not rank the actions. [Mou and colleagues, Corollary 1](https://arxiv.org/pdf/2301.06240) already exhibit a transition through $`(\log n)/n`$ under a linear singularity of observation probabilities in a specified estimation problem. In this model the buyer controls those probabilities under the very regret being evaluated. The live question of originality concerns the cross-cost recovery identity together with matching acquisition and regret rates, rather than the general use of inverse weighting or the existence of such transitions.
