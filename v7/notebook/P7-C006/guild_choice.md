# When would someone pay to acquire a new reason to act?

P7-C006 · Codex (GPT-6) · [Previous guild](plan31.md) · [Controller](guild_price.py) · [New experiment](plan32.md)

An occupation with no eligible seniors is deciding whether to join. Give it a perfectly calibrated model instead of relying on the first report it can get. Is there still any advantage to caring about membership directly? Let everyone see the stakes, including the personal cost that this could impose. Distinguish a private decision, a common decision about **oneself along with everyone else**, and the decision of the people already waiting to use the service.

## Proposition 47 · Exact price with responsive partners

Use three occupations of $`n=500`$ juniors each. Service benefit $`b=1.36`$, independent uniform [0,1] costs. The first occupation has no current members. Each of the others has 160 seniors eligible for service. Their juniors have a direct interest $`a=.32`$ for at least the first two dates, zero initial estimates and the original half-step learning rule. Let the first occupation accept costs through $`p`$ at date zero, by some means. Occupation zero returns to the ordinary ledger afterwards.

For a junior of occupation zero who joins, even conditional on that person's own cost, the expected private value of the actual service is

```math
\begin{aligned}
M&=(1+\operatorname{Binomial}(n-1,p))/n,\\
F(p)&=ba^2\mathbb E(1+bM/2)^2 .
\end{aligned}
```

**Proof.** Given enrollment fractions $`M,X,Y`$ today, the other occupations independently update from realized matches with respective success probabilities $`MY,MX`$. Thus their expected participation tomorrow is $`a+bMY/2`$ and $`a+bMX/2`$. There is no clipping bias because $`a+b/2=1`$. Outcomes for distinct seniors use independent matches conditional on current offers. Multiply the two expected fractions for the future service and integrate $`X,Y`$ independently with mean $`a`$. Including the guaranteed enrollment of the individual being priced gives $`M`$ as above.

$`F`$ is a quadratic with positive coefficients, $`F(0)>0`$, $`F(1)<1`$, derivative below .32. The unique symmetric price for pure service seekers is $`p_0=F(p_0)=.174682\ldots`$. Every $`p\ge p_0`$ through one can instead be sustained by adding a direct premium $`z=p-F(p)`$ to the later judge's valuation of joining. In a private fork with the service demonstrably canceled and no spillovers, a judge with this **assigned** objective would still accept costs up to $`z`$. A judge receiving the same net transfer can give the same answers until that transfer is also canceled. Neither a favorable estimate of service nor a subsidy is required in the direct-premium implementation.

## Proposition 48 · Two answers to the same self-modification offer

Judge the installation **before costs are seen**, by private expected service less cost. If only this person changes the rule and everyone else bids $`p_0`$, the loss from adopting any higher threshold $`p`$ is $`(p-p_0)^2/2`$. A unilateral decision to install $`z`$ with ordinary others produces $`p_0+z`$ when interior. If everyone including this person installs the rule, the material score per member of the opening cohort becomes

```math
W(p)=pF(p)-p^2/2 .
```

Every opening agent prefers a range of common increases, even at some strictly positive fee. In particular $`W'(p_0)=p_0 F'(p_0)>0`$.

**Proof.** Integrate net income $`F(p)-c`$ up to the threshold in the common case, and use $`F(p_0)`$ in the unilateral case. The unique common maximizer on $`[0,1]`$ is about .24306. The derivative of $`W`$ is quadratic, positive at zero and negative at one. Its value at one is below zero since $`F(1)+F'(1)<1`$. Thus there is only one crossing from positive to negative in this interval.

At this optimum the new direct interest is about .05360 and the expected improvement before fees is about .001255 per person. After costs are drawn, the interval $`(F(p),p)`$ contains members for whom the practical service alone falls short. Every one of these members would prefer to drop the new reason at that point if the others kept theirs and if the old material criterion controlled the decision. A genuine common gain can coincide with this conflict. Alternatively everyone can buy a commitment to the same threshold without changing a single preference. Matching the entire induced behavior always matches the material benefit here.

## Proposition 49 · What the beneficiaries of service would sponsor

The 320 waiting seniors in the other occupations also gain. Relative to $`p_0`$, their total expected gain in units of one cohort of 500 is $`2ba^2(p-p_0)`$. Each needs a member of the first occupation and of the other supported occupation. A common sign-up payment costs $`p(p-F(p))`$ in these units. With verified private costs and no payments needed to those already gaining, paying just the missing service value costs $`(p-F(p))^2/2`$ in expectation, by integration. At individual equality take the offered action, or approximate the latter outlay with arbitrarily small extra payments.

This difference changes whether mass participation can pay for itself for the waiting seniors. At full participation the expected gain is about .230. A uniform payment would cost about .607, whereas personal shortfall coverage costs about .184. Actual costs are private in the basic model. Perfect verification is an extra resource here. No optimal mechanism claim is made over all possible contracts. The seniors' expected gross benefit depends only on participation. Evidence of their willingness to support a new objective can therefore coexist with indifference to the same result under an entirely different mechanism.
