# How new customers can change the facts an office must keep

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4 and C7. A second environment. [General theorem](instrument_rate.md) · [Proof for a narrow market](selective_checks.md) · [Exact examples and numerical checks](../notebook/P5-C001/records.py)

An office has a preliminary grade for every service. It can commission better grades for a quarter of them. A later customer, concerned with just one service, must decide whether to buy its advice. How much of the office's work must be recoverable from the record it leaves?

In the example below the minimum description can change **from at most .885 bits to one bit to 1.203 bits per service**, with the same initial data, available tests, number of checks and average accuracy about the world. First the office needs to pass on a recommendation. Then even a small market for decisions at different prices forces it to pass on confidence as well. Finally an imbalance between those customers makes one kind of check more valuable than another. The most effective checking policy now produces records that are especially hard to compress.

The extra factual demand comes from judging when another source deserves a hearing. No customer is paid to name a grade, report a probability, remember an inspection or describe the world.

## A market for advice

There are $`n`$ services. Each has an independent fair hidden quality $`S_i\in\{0,1\}`$. A buyer faces a fresh fair binary event. A service of quality $`s`$ supplies a recommendation correct with probability $`1/2+b s`$, with $`0\lt b\le1/2`$, through a symmetric channel. A subscriber follows it to choose the correct side for a unit payoff. A buyer who wants the opposite outcome takes the other side. Without advice each can earn a half. At fee $`bq`$, the expected net advantage of subscribing is $`b(p-q)`$ if the posterior probability of high quality is $`p`$. The office can also just sell the optimal contingent plan. Prices and the experiment are set before the particular later event is drawn.

All orientations have the same purchase problem. In a common scenario their preferred final actions after subscription disagree with probability one, and forcing either to obey the other loses $`2bp`$ in expectation conditional on purchase and the available record. Thus even the disagreement has a magnitude. Below we measure earnings above the unaided baseline in units of $`b`$. Fee variation changes both the value and sometimes the direction of the **purchase** decision itself.

The office begins with all preliminary grades $`X_i`$. There is a stronger grade $`G_i`$, obtained privately at a cost of one inspection. Generate

```math
G_i=S_i\oplus Z_i,\qquad X_i=G_i\oplus E_i,
\qquad Z_i\sim\mathrm{Bernoulli}(z),\quad E_i\sim\mathrm{Bernoulli}(e).
```

All noise bits are independent across cases, stages and states. Take $`0\le z\lt1/2`$ and $`0\lt e\lt1/2`$. This models rechecking a coarse measurement against the more accurate source from which it was made. The preliminary error about $`S_i`$ is $`d=z+(1-2z)e`$. Checking upgrades it to $`z`$. In *either* direction the preliminary and stronger grades disagree with probability $`e`$. They can be imperfect at both stages.

Choose the cases to inspect before knowing the customer's service index, fee or orientation. The office sees all preliminary grades, may use prior inspections and private coins, and cannot see the hidden outcome of an inspection in advance. Write $`A_i`$ for the check indicator and $`Y_i`$ for the better available grade, $`G_i`$ if checked and $`X_i`$ otherwise. The budget is a mean fraction $`t`$ of cases. Only the final message, with at most $`2^{nR}`$ possibilities, survives. No list of checked indices or time of inspection is public for free. Independent public coins are allowed. A customer then draws a uniform index and a price independently of the history. Equivalently evaluate the average across all these uses before they yield any feedback.

Even with the complete history the posterior probabilities for the four possible records are just

| Retained grade | Unchecked | Checked |
| --- | ---: | ---: |
| Low | $`d`$ | $`z`$ |
| High | $`1-d`$ | $`1-z`$ |

The hidden qualities of the different cases are independent given the history. Fixing a history makes every routing decision a known factor in its likelihood. The remaining factors for quality come from each case's own grades, and the better grade screens off the preliminary grade. This explains why deliberate selection is harmless to this particular inference. A grade that responded to inspection, or hidden common quality, would require a new calculation.

**Competence.** Compare with the best expected practical payoff at the same inspection budget, with unrestricted retention and choice of checks. Loss includes poor allocation, recording and use. The rates below are infima of asymptotic bits per case for loss tending to zero. All finite losses are measured per later request. In the example $`e=1/4, z=1/10, d=3/10, t=1/4`$. A service's quality can be checked independently by repeated paired tests on fair events with known answers. Neither the grade nor the office's decision defines quality.

## What each kind of demand forces

Consider three normalized fees $`\ell,1/2,1-\ell`$ with $`z\lt\ell\lt d`$, for example $`.2,.5,.8`$. Write their probabilities $`w_L,w_M,w_H`$. The optimal subscription patterns from lowest to highest fee are

| Grade held | Low fee | Middle | High fee |
| --- | --- | --- | --- |
| Checked low | Pass | Pass | Pass |
| Preliminary low | Buy | Pass | Pass |
| Preliminary high | Buy | Buy | Pass |
| Checked high | Buy | Buy | Buy |

Every pattern is unique. The customer needs just one entry. The office has to make **any entry** available before knowing which one matters. All results persist for fees in small intervals around these prices with positive margins. The probabilities and strict benefit comparison below must refer to the resulting mixture.

**1. Customers near the middle.** If $`w_M=1`$, the best action uses exactly $`Y_i`$. Each check is worth $`e(1/2-z)`$ conditional on either preliminary grade. At $`t=.25`$ the inspector can keep loss vanishing at **.884934...** bits per case by checking deviations from a compact provisional description. This is optimal even with feedback for a fixed traversal order, and beats inspecting a predetermined set, which requires a full bit. Allowing a flexible order can help further. At these parameters a lower bound for every order is .865529 bits. See [the construction and the order effect](selective_checks.md).

**2. A broad, balanced market.** Give all three fees positive probability and take $`w_L=w_H`$. Any description approaching the practical optimum now permits recovery of **both** $`A_i`$ and $`Y_i`$ at a random index with error tending to zero. The optimum rate is **one bit per case**, however small the two positive tail weights. A predetermined inspection list achieves it. The office can still choose what to check, but the cost of remembering *which* cautions apply now counts.

**3. A broad, asymmetric market.** Keep all three fees and give the low fee even slightly more weight than the high fee. The best use of a quarter of the checks now puts them almost exclusively on preliminary lows. The rate is **1.202819... bits per case**, even with unrestricted adaptive order. The opposite imbalance selects preliminary highs. Why does this cost more? The inspector must recover the checked cases and their new grades. Because the cases checked were almost all preliminary lows, the record also reveals almost the whole preliminary string. In addition it must preserve the unpredictable corrections. The new factual demand includes information the user of a checked case can ordinarily discard. This is a concrete route from choosing which judgments to revisit to carrying the history of those judgments forward.

## The size of the change

**Theorem 6.** For the three positive weights, set $`a=\Pr(A=1)`$ and $`p=\Pr(X=0\mid A=1)`$ at a random index. Use binary entropy $`h_2`$ in bits. At $`0\lt t\le1`$ the minimum rate at vanishing loss is

```math
R=1+t\{h_2(e+(1-2e)p_*)-h_2(p_*)\}.
```

Take $`p_*=1/2`$ under balance. If low fees predominate over high fees, take $`p_*=\min(1,1/(2t))`$. For the other imbalance use its complement. With zero inspections the rate is one.

*Proof.* The middle fee gives the same conditional gain for either preliminary grade. At the low fee the preliminary action is always to subscribe. Checking allows abstention on a checked low, saving $`\ell-z`$. This occurs with probability $`1-e`$ on a preliminary low and $`e`$ on a preliminary high. The high fee reverses these two probabilities. Thus the difference between the conditional check gains on low and high is

```math
\Delta=(w_L-w_H)(1-2e)(\ell-z).
```

All gains are positive. With no storage restriction the office uses the full budget and prioritizes the larger gain. Any vanishing loss requires $`a\to t`$ and when $`\Delta\ne0`$ forces $`p\to p_*`$. At exact balance either allocation has the same earnings. Rounding and random fluctuations in counts cost a vanishing share.

The table separates all four pairs. Apply the [instrument theorem](instrument_rate.md) with action $`A`$, reading $`Y`$. For a given allocation the sharp rate is $`I(X;A)+H(Y\mid A)`$. On unchecked cases $`X=Y`$. On checked cases the conditional grade is a binary symmetric channel of error $`e`$. Subtract and add $`H(X\mid A)`$ to get the formula with $`a,p`$ in place of $`t,p_*`$. At balance choose $`p=1/2`$, since adding independent symmetric noise moves the proportion toward one half and increases entropy. The theorem covers even history-dependent allocation. This proves the result.

**Finite competence.** Let $`\lambda=\min(w_L,w_M,w_H)`$ and $`m=\min(\ell-z,d-\ell,1/2-d)`$. For normalized loss $`\epsilon`$ every message and decision procedure gives a decoder for the pair with error at most

```math
r=\min(1,\epsilon/(\lambda m)).
```

Run the three hypothetical decisions from the same public information, coupling their random coins in any way. Any wrong entry costs at least $`m`$ at its fee. The union bound gives the claim. For $`r\le3/4`$ subtract at most $`h_2(r)+r\log_2 3`$ from the rate formula evaluated at the *actual* $`a,p`$ to obtain a finite lower bound. In the example with $`t\le1/2`$ and $`\Delta>0`$, the expected fraction of all cases checked on the wrong preliminary sign is at most $`\epsilon/\Delta`$. The shortfall $`t-a`$ is at most $`\epsilon`$ divided by the higher conditional gain. These statements follow by charging the two departures separately to the unrestricted optimum. For $`t>1/2`$ the analogous decomposition charges unused budget at the smaller gain and missed favored cases at $`|\Delta|`$.

For example, $`(w_L,w_M,w_H)=(.3,.5,.2)`$ gives $`\Delta=.005`$. The conditional gains are .0775 and .0725. Checking uniformly instead of prioritizing lows loses .000625 per use, or .000125 in payoff units if $`b=.2`$. At normalized regret $`10^{-5}`$, a random record is decodable with error at most .0005, and at most .002 of all cases are inspected on the wrong sign. Small markets can impose a large storage demand **only at sufficiently high competence**. If the tail share tends to zero faster than the allowed loss, a middle-only policy can again suffice. The increase is a limit with the population held fixed.

## Is this more truth, or just a more expensive record?

With uncompressed evidence and any full-budget selection the best error in predicting the independently defined quality is $`(1-t)d+tz`$, here .25. Middle decisions alone force this same error up to a vanishing term, since they give the sign of the better grade. They can lose the distinction between a .1 and a .3 chance of high quality. The three-fee decisions force the entire posterior for any one service. For any subsequent decision on that quality with returns in $`[0,1]`$, reusing the recovered pair costs at most $`r`$ relative to having the office's history. A different choice of inspections tailored to the new job might do better.

With all signs and confidence levels the information about the true quality string per service converges to

```math
1-(1-t)h_2(d)-t h_2(z),
```

about **.22178 bits** in the example. Indeed the conditional law given the history factors and depends only on the pairs. Recovering them with vanishing average error leaves at most a vanishing conditional entropy per case about those pairs. Sharing a good description costs more than its information about the world. A new purpose can force recovery of calibrated confidence without improving the old majority decision or learning the hidden quality perfectly.

**Remove or expose a pressure.** If future fees are fixed back at the middle, the office may again compress aggressively. If the requester names the index before checks and encoding, one targeted check suffices as soon as the budget permits, and the office can send one grade. If the inspection mask is already freely public the description costs change, and the mask can itself encode information. The conclusions concern pressure on a functioning institution. They do not establish persistence of agents' preferences once that pressure is removed.

**What is doing the work?** The fee variation separates posterior levels without paying for their reconstruction. Opposite ends alone already force a common best sign but leave confidence unpriced. A direct buyer with the same tests, memory and decision timing can implement every strategy here. Even buyers facing a direct bet on $`S`$ with the same payoff differences have the same informational demands. Recursive judgment supplies a reason to acquire and transmit the information and makes the economics of deciding who is worth checking observable. The mathematics applies more generally to contingent decisions. It gives no intrinsic computational advantage to a special representation of recursive judgment.
