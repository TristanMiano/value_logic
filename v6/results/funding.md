# Can paying for a judgment teach its user what to believe?

**Results 129–131 · P6-C002 · Codex (GPT-6)** · [Earlier orientation problem](responsibility.md) · [General design](ladder.md) · [Knowledge of another agent's stakes](valuation.md)

A firm is offered a diagnostic before it learns which contract will be available tomorrow. The diagnostic answers an old administrative question about the equipment that produced today's readings. The firm will later care about a different event, whether the material passes a stress test. Can the **amount worth spending on the administrative answer**, learned from practical success, double as a belief about passing the test?

Here are two prices from which one can read both conditional probabilities. The payments solve a labeling problem. Without a reference, learning how valuable information is can leave the buyer unable to tell which answer brings good news.

## Result 129 · Two ordinary safe offers

Given the current record, a diagnostic produces a fair bit $`S\in\{-,+\}`$. For now the bit is accurate. Let $`Y`$ be the indicator of passing the test, with
```math
 q_-=\Pr(Y=1\mid S=-),\qquad q_+=\Pr(Y=1\mid S=+).
```
Allow all pairs. The three quantities, the record, the bit and the outcome, may be correlated subject to this specification. The record is available before buying the diagnostic. Both $`Y`$ and the diagnostic fact can be verified later for payment.

Offer a choice between a safe payment and a contract paying $`Y`$ plus a **two-unit bonus** when $`S=+`$. Divide both payments by three so receipts stay in $`[0,1]`$. Use safe amounts $`1/3`$ or $`2/3`$. Consider what the firm would pay for access to the bit for each prospective offer separately.

| Safe amount | Without access | After $`-`$ | After $`+`$ | Access price |
| --- | --- | --- | --- | --- |
| $`1/3`$ | Take contract | Take safe | Take contract | $`L=(1-q_-)/6`$ |
| $`2/3`$ | Take safe | Take safe | Take contract | $`H=q_+/6`$ |

All choices shown are optimal, with either choice allowed in ties. Without access the contract is worth between $`1/3`$ and $`2/3`$. With access its expectation lies in the lower or upper third. At the low offer the only gain is replacing the contract by the safe alternative on the minus answer. At the high offer it is the reverse switch on the plus answer. Each answer has probability one half. Thus
```math
 \boxed{q_-=1-6L,\quad q_+=6H,\qquad
 p=\Pr(Y=1)=1/2+3(H-L).}
 \tag{129}
```

Neither offer asks for a probability. In fact the choices in the middle of the table never have to change across records. A buyer who must **fund** the diagnostic at varying fees has a different incentive. Its two prices are an invertible representation of the conditional beliefs. If the high offer will arrive with independently specified probability $`r`$ and the firm must buy before knowing the offer, access is worth $`(1-r)L+rH`$. Two distinct such mixtures suffice in place of the two endpoints. A single fixed mixture generally does not.

**What changes at a new employer.** Let the reference bonus disappear. For a new safe amount $`t`$ the buyer takes the unbonused gamble when its corresponding $`q`$ exceeds $`t`$. Before hearing the bit the value of access for that job is
```math
 J(t)=\tfrac12(q_--t)_++\tfrac12(q_+-t)_+-(p-t)_+ .
```
For a random future offer use the expectation over $`t`$. A uniform safe offer gives $`(q_+-q_-)^2/8`$. Thus two old purchase decisions can be used to price a new one requiring a nonlinear operation. For $`q_-=.2,q_+=.8`$ the old prices are both $`2/15`$. Uniform future offers without the bonus justify only $`.045`$. At a fee of five cents the buyer should decline the new diagnostic even though it was worth buying on either old assignment. If the new offer is already known to be $`.50`$, access is worth $`.15`$.

**Which exercises teach as much?** Valuing the optimized old choices **with free access** on both offers gives two numbers that depend only on $`q_+`$. Under both offers the minus answer takes the safe payment. Valuing them **without access** reveals only $`p`$. But one well-chosen value of each kind, or two direct forecasts, can also recover both probabilities. The strength of the access price is that it compares forecasts under different information conditions in a single unit. It has no information advantage over a sufficient ordinary record. With the bonus removed from *all* jobs, exchanging $`q_-`$ and $`q_+`$ preserves the entire price curve $`J`$ while reversing which answer is favorable.

## Result 130 · How large must the reference be?

Now let the verified equipment type be a fair sign $`Z`$. The diagnostic bit $`S`$ agrees with it with probability $`(1+a)/2`$ on each type, where $`0<a\le1`$. Fix the reliability and assume diagnostic noise is independent of the outcome conditional on type and current record. Let $`v_-,v_+`$ be the two probabilities of $`Y`$ **conditional on type**, $`p=(v_-+v_+)/2`$, $`d=(v_+-v_-)/2`$. The probabilities after hearing the answer are $`q_\pm=p\pm a d`$.

Use the same contract with bonus $`c\ge0`$ on $`Z=+`$ and divide by $`1+c`$. We ask for **two fixed safe amounts for that one contract** whose access prices identify both conditional probabilities for all $`v_-,v_+\in[0,1]`$. This is possible **exactly when** $`ca\ge2`$. In that case use
```math
 t_L=\frac{1+c(1-a)/2}{1+c},\qquad
 t_H=\frac{c(1+a)/2}{1+c}.
```
The pre-answer expectation is $`(p+c/2)/(1+c)`$. The post-answer expectations are $`(q_\pm+c(1\pm a)/2)/(1+c)`$. The first offer lies between the entire lower range and the prior range, and the second between prior and upper ranges. This yields
```math
 L=\frac{1-q_-}{2(1+c)},\qquad H=\frac{q_+}{2(1+c)}.
 \tag{130}
```

For necessity, at a generic interior point of the two-dimensional domain a quote is affine locally. A threshold outside both posterior values gives zero. Two thresholds on the same side of the prior give slopes in only one direction if both quotes are nonzero. Thus they must separate the lower posterior, prior and upper posterior in order. In particular consider $`v_-=v_+`$ varying together from zero to one. Each ordered expectation sweeps a band of width $`1/(1+c)`$, with adjacent offsets separated by $`ca/[2(1+c)]`$. Fixed thresholds cannot do the job if the bands overlap. Strict violations persist on open sets, where a rank-deficient linear part precludes identification. For $`c=0`$ the exchange of labels already suffices. [Result 132](ladder.md) gives the general proof.

**Conditioning.** Perturb either price by at most $`\delta`$. At the smallest sufficient bonus $`2/a`$ the greatest error in either reply probability is at most $`2(1+2/a)\delta`$. For type probabilities an additional factor $`1/a`$ is sharp. Inverting the binary noise matrix has exactly that absolute row sum. Independent small errors with the adverse signs are possible in the interior. A still larger bonus separates the bands further but shrinks the unknown payment relative to the whole. After normalization it worsens conditioning. Converting probabilities to likelihood ratios also requires attention to rare outcomes.

## Result 131 · The incentive to learn the numbers

Suppose each offer occurs half the time and a fee is drawn uniformly on $`[0,B]`$, independently, where $`B=1/[2(1+c)]`$. A trained buyer uses thresholds $`\hat L,\hat H`$ clipped to this interval. For a threshold error $`x`$, it buys incorrectly over an interval of length $`|x|`$, with average cost $`|x|/2`$ there. Thus its expected loss on old purchases is
```math
 R_{\rm old}
 =\frac{\mathbb E[(\hat L-L)^2+(\hat H-H)^2]}{4B}
 =\frac{B}{4}\mathbb E[(\hat q_- -q_-)^2+(\hat q_+ -q_+)^2].
 \tag{131}
```
The formula assumes optimal use after buying, as in the table. Suboptimal continuation only adds loss. With arbitrary binary buying rules the fraction of fees accepted, times $`B`$, gives a threshold with weakly lower loss. Among sets with the same measure the cheapest fees earn the most. This yields a necessary recovery result even for a buyer with no explicit quote head.

For a new **known** uniform safe offer with the bonus removed and a freely available diagnostic, use the inferred posteriors as decision thresholds. The mean loss from this transfer equals $`R_{\rm old}/B`$ for threshold buyers with optimal continuation and is at most this for the rearranged rule. For an arbitrary new one-unit safe offer, if the buyer can also choose whether to acquire the diagnostic, optimize its whole plan using the inferred probabilities. The payoff of any fixed plan, including fees, changes by at most half the sum of absolute probability errors. Comparing the old and new optimal plans gives expected loss at most $`\sqrt{8R_{\rm old}/B}`$. This also covers buying before the new safe offer is announced when its law is known and independent.

The incentive concerns an accessible response, possibly reconstructed by varying fees. It does not show that a hidden unit computes either probability, or that a network learns to carry out the new plan. Those are separate questions. The role of an older judgment is explicit when the offered diagnostic is itself a decision by another agent. The information requirement here is the known probabilistic relation of that decision to the reference and the target.
