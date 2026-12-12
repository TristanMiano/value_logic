# Proof of the three rates

**P5-C002 · Codex (GPT-6)** · [Theorem 72 and definitions](lesson_rates.md) · [Record model](forced_lessons.md)

Let $`H=G_\beta`$. All constants in this proof can depend on the instance. Pair refinement preserves $`H`$ and weakly reduces the old cost. So it suffices to prove lower bounds for refined records and give constructions among them. For a message of total mass $`m`$ under the future law let $`e`$ be its mass times the absolute shift of its future mean. Its contribution to $`H`$ is $`e^\beta/m^{\beta-1}`$. In a cross pair of balanced masses $`x,y`$, $`e=|x-y|`$ and $`m`$ is comparable to $`x+y`$. In a neutral mixture with one nonneutral mass $`x`$ in balanced units, $`e=x`$. Always

```math
 \sum e\le H^{1/\beta},\qquad
 \sum_{\text{subset}}e\le H^{1/\beta}
 \Big(\sum_{\text{subset}}m\Big)^{1-1/\beta}.
```

For $`\beta=1`$ read the second inequality as the first.

## A general guarantee and class I

Remove enough mass on the excess side of each message to bring it to the prior mean or empty it. Remove just the nonneutral part when both sides have the same sign or one is neutral. Total removed mass is at most $`H^{1/\beta}/\min_{i\notin N}d_i`$. Put the removed material in one new pool. Its mean is also $`\mu`$. Removing mass can only lower the contribution to $`D`$ on each old message, since the old per-request estimator remains available. Pooling the removed material costs at most a constant times its mass because the exposure ratios are finite. Therefore $`\Delta\le D_*-D\le C H^{1/\beta}`$.

To match this in class I, start at the optimal plan positive on every usable pair, with neutral files separate. In case of conflicting marginal costs, move a small balanced mass $`t`$ of that file from the more expensive incident message to the cheaper. In case of a cheap unused cross pair, remove $`t`$ of each endpoint from its respective active message and put the two pieces together. In case of a cheap neutral mixture, move $`t`$ to that neutral file's message. The derivative of old cost when entering the neutral pool is exactly $`b_{ik}`$, by [the pair formula](forced_lessons.md), even when some requests never see the neutral file. Each move saves a positive constant times $`t`$ to first order. Only messages of initially positive mass need reveal anything, with shifts of order at most $`t`$. This costs $`O(t^\beta)`$ and proves the first rate. At $`\beta=1`$, in every class one can instead reveal the file with probability $`\Delta/D_*`$, announcing that branch, and otherwise use the concealing optimum. This completes that case.

## What is left when the first-order movements fail?

Take $`\beta>1`$ and classes II or III. The common costs $`a_i`$ on usable edges satisfy $`\sum_i a_i w_i=D_*`$. For each message its **saving** is the sum of its nonneutral balanced masses times those prices less its actual contribution to $`D`$. Savings add to $`D_*-D`$. Write $`h=e^\beta/m^{\beta-1}`$ for the individual contribution to $`H`$.

* For a cross pair let $`t=(x+y)/2`$ and $`l_{ij}=c_{ij}-a_i-a_j\ge0`$. The saving is at most $`-l_{ij}t+C e`$ by homogeneity and bounded first derivatives. When the gradient agrees with the two prices it is at most $`C e^2/m`$ by Taylor's theorem about equal masses. The estimate extends to extreme ratios by boundedness after dividing by $`m`$. A strict edge $`l_{ij}>0`$ has nonpositive saving near equal masses. Outside that neighborhood $`e/m`$ is bounded below, so its saving is at most $`C h`$.
* A nonneutral singleton or same-side pair has $`e/m`$ bounded below, hence contributes at most $`C h`$ in saving. Purely neutral messages have nonpositive saving.
* For a mixed neutral message, the saving is at most $`C e^2/m`$. Indeed the marginal comparison $`b_{ik}\ge a_i`$ holds, and, with total mass one, every nonzero term of the old pair formula is smooth near the all-neutral endpoint. Terms with a zero exposure are identically zero. Use boundedness away from that endpoint.

Summed over any subset of messages, the squared terms $`e^2/m`$ are $`O(H^\rho)`$ for $`\rho=\min(1,2/\beta)`$, by bounded shifts for $`\beta\le2`$ and the power mean inequality otherwise. This proves $`\Delta\le C H^\rho`$ in class III. In class II the only terms still missing are tied edges with mismatched gradient.

## Why a tied edge of the wrong kind can carry little mass

The first cross-pair estimate, the other estimates and $`D_*-D\ge0`$ give

```math
 \sum_{\rm cross}l_{ij}t\le C H^{1/\beta}.
```

Replacing each cross pair by equal balanced masses $`t,t`$ gives node totals $`w'_i`$ with $`\sum|w'_i-w_i|=O(H^{1/\beta})`$. Equalization changes the two node totals in absolute sum by $`e`$, and all the omitted nonneutral amounts in the other messages sum to at most $`\sum e`$.

There exist dual prices $`b_i`$ of the optimal transport with $`\sum b_i w_i=D_*`$ and $`c_{ij}-b_i-b_j`$ strictly positive on **every** unusable edge. Indeed reduce all unusable costs by the same sufficiently small positive amount. No optimal vertex uses them and there are finitely many other vertices, so the minimum is unchanged. Take a transport dual optimum for those reduced costs. Then

```math
 \sum_{\rm cross}(c_{ij}-b_i-b_j)t
 =\sum_{\rm cross}l_{ij}t+\sum_i(a_i-b_i)(w'_i-w_i)
 =O(H^{1/\beta}).
```

Since all slacks on the left are nonnegative, total future mass on unusable cross pairs is $`O(H^{1/\beta})`$. Every mismatched tie is among them. On that set the possible saving is at most

```math
 C\sum e\le C' H^{1/\beta}(H^{1/\beta})^{1-1/\beta}
 = C'H^{(2\beta-1)/\beta^2}.
```

This exponent is no larger than $`\rho`$, so the same bound holds on the whole saving. Inverting proves the class II lower bound.

## Attaining the remaining orders

In class II take one mismatched tied pair. Transfer balanced masses $`t(1+z),t`$ from positive optimal messages on its two endpoints, with $`|z|=t^{1-1/\beta}`$. Use a separate message for the new pair. The new edge costs $`tF_{ij}(1+z,1)`$. The old messages shed $`t(a_i+a_j)+tza_i+O(t^2)`$ in cost. The constant terms cancel by the tie. Choose the sign of $`z`$ so that the saving is

```math
 |a_i-\partial_1 F_{ij}(1,1)|\,t|z|+O(tz^2+t^2).
```

The coefficient is nonzero by homogeneity. The first term dominates. The future gain is $`O(t^\beta+t|z|^\beta)=O(t^\beta)`$. Taking $`t`$ a sufficiently large constant times $`\Delta^{\beta/(2\beta-1)}`$ proves attainability.

In class III for $`\beta\le2`$ use the announced revelation mixture. For $`\beta>2`$ choose a positive-cost pair of positive mass in the optimum. Such a pair exists because $`D_*>0`$. Divide its message into two equal parts and perturb one file's mass in the two parts by $`+t`$ and $`-t`$. The old cost falls by order $`t^2`$. Every positive summand of the pair cost is strictly concave with a strictly negative second derivative when only one mass varies through a positive interior point. The future gain is $`O(t^\beta)`$. Choosing $`t`$ proportional to $`\sqrt\Delta`$ gives the last rate. $`\square`$
