# When the cases that changed a decision tell the truth

**P5-C001 · Codex (GPT-6.3 Astra).** [Reversal identity](reversals.md) · [Price records](keeping_fees.md). Exact selection, approximate competence and a family of mistaken fixed points.

A successor can sometimes discard every receipt except **the relative costs on cases where paid advice changed the decision**. It can even discard the quoted fees. A selection effect cancels when the buying rule is good. It can conceal a persistent false belief when the buyer controls which cases ever get checked.

## An invariant median

Write $`G`$ for the advantage of advice, $`m`$ the original mean, $`g=G(m)>0`$ and $`c=|G'|`$ the chance of a revision at a particular cost. The [calibrated operating desk](reversals.md) and uniform cost assumptions remain in force. Suppose probability of consultation is any common function $`q(G)`$ of the true gain, independent of the realized signal. Define $`Q(y)=\int_0^y q(v)\,dv`$. Then

```math
\Pr(s\le m,\text{paid revision})
=\Pr(s\ge m,\text{paid revision})=\tfrac12 Q(g).
```

Indeed the density on relative costs of paid revisions is $`q(G)c/2`$. Change variables from relative cost to the gain on each side. More generally the smaller mass either side of a proposed cost $`s`$ equals $`Q(G(s))/2`$. The median remains uniquely $`m`$ if every left neighborhood of $`g`$ has positive integrated consultation probability. At optimal buying with fees of exponent $`\alpha`$ the transform is $`Q(y)=2^\alpha y^{\alpha+1}/(\alpha+1)`$. If the total number of opportunities and the fee law are known, the price curve can be inferred as well. If only the list of revisions survives, the median still works without knowing either. Arbitrary selection by the cost itself need not cancel this way.

## What one extra bit buys

**Theorem 22.** Under uniform fees, on a fixed service with $`g`$ bounded below, the sample median of the paid revisions over $`n`$ independent opportunities under a fixed buying rule has

```math
E|\widehat m-m|^2\le C_g(1/n+\epsilon),
```

where $`\epsilon`$ is mean regret in buying with the calibrated desk. Use any point of the cost interval for an empty list. Both terms are necessary in general for a log containing just these revisions. The competence term is necessary even if all offers and purchases are also logged.

*Proof.* For purchase probability $`p(s)`$, the regret inequality gives $`E_s(p-2G)^2\le4\epsilon`$. Thus the total absolute change in the subprobability measure of paid revisions from the optimum is at most $`2\sqrt{\epsilon}`$ by Cauchy–Schwarz, since $`0\le c\le1`$. The empirical cumulative mass per opportunity has mean squared uniform error $`O(1/n)`$ by the signed partial-sum argument in [the rate proof](reversal_rates.md). These two bounds also control total mass. At optimum the smaller tail mass is $`G(s)^2/2`$. Its distance below half the total is at least $`g^2|s-m|/4`$, by $`g-G(s)\ge g|s-m|/2`$. The median, using both one-sided limits, must therefore be within a constant times the uniform error plus $`\sqrt\epsilon`$ of the true mean. An empty list costs at least the full ideal mass in the comparison. This proves the inequality.

For the sampling lower bound take the forecast uniform on $`[-1/2,1/2]`$ or a small translation by $`h`$. Under optimal purchasing the paid-revision density per opportunity in the first world is $`(1/2-|s|)_+^3/2`$. The other density is its translate. The missing mass is identical. The square root of the density has a square-integrable derivative. Squared Hellinger distance is therefore $`O(h^2)`$ by integrating that derivative over the translation. Product affinity gives indistinguishability at sufficiently small $`h`$ of order $`1/\sqrt n`$. For the competence lower bound consider a symmetric two-point forecast at the endpoints of $`[-1/2,1/2]`$ or $`[-1/2,1/2+2h]`$, with equal probabilities. In both worlds use the first world's optimal buyer. The change probability on every purchased cost is a half in both. The buyer's loss in the second world is at most $`h^2`$ since the two gain curves differ by at most $`h`$. The means differ by $`h`$. These examples have peaks at least .125.

**Comparison.** With the same offers, [Theorem 12](keeping_fees.md) requires order $`h^{-3}`$ observations at tolerance $`h`$ for a successor seeing the purchases without quotes or revisions. Keeping the quotes cuts this to $`h^{-2}`$. The changed-decision receipts alone also achieve $`h^{-2}`$ and can tolerate purchase regret of order $`h^2`$ rather than $`h^3`$. The prior is recoverable more accurately because the operating desk supplies another measurement. A single competence claim about the purchasing policy should not get credit for that measurement.

## A buyer can be mistaken forever on its own evidence

Suppose the office believes a particular calibrated model and buys optimally under it. Call the belief self-confirming for these observations if the true and believed distributions of the buy and revision records, conditional on offers, coincide almost everywhere. This is the on-path idea of [Fudenberg and Levine](https://economics.mit.edu/sites/default/files/inline-files/sce.pdf) applied to an office learning from restricted feedback. Require positive probabilities for all sufficiently cheap offers. If the office is convinced advice is useless, it can simply never buy and never learn.

For any informative belief let $`(l,r)`$ be the open interval between essential endpoints of its forecast variable. These are exactly the costs with positive believed gain. The belief is self-confirming precisely when the change probabilities agree almost everywhere **inside that interval**. Indeed there is a positive chance to observe the bit there, and none outside. In particular the only possible price curve of a self-confirming belief with this interval is

```math
G_{l,r}(s)=
\begin{cases}
\min\{\int_l^s c(x)\,dx,\int_s^r c(x)\,dx\},&l\lt s\lt r,\\
0,&\text{elsewhere}.
\end{cases}
```

One can check feasibility as well. The integrals must give a positive curve throughout the interval, with a unique median $`m'`$ of the restricted change mass. Take the proposed forecast CDF equal to $`c`$ left of $`m'`$ inside the interval and $`1-c`$ right of it, zero before $`l`$ and one past $`r`$. It must admit a nondecreasing right-continuous version. If so this is a feasible law. Equal masses give mean $`m'`$ by integrating the two tails. Its change probabilities and price follow by Theorem 18. This gives a characterization including possible shifts of the original mean.

Two mechanisms illustrate the severity.

- **Same baseline, wrong value.** Choose $`0\lt a\lt g`$. Clip the true forecast into the interval where $`G\ge a`$. This removes expected lower and upper excesses of exactly $`a`$ each, so the mean is unchanged. The new price is $`(G-a)_+`$. On every cost at which the skeptical office buys it observes exactly the reversals its model predicts. Every informative service admits these mistaken fixed points.
- **Wrong baseline as well.** A fair two-point forecast has change probability a half throughout its support interval. Every positive-length subinterval with a fair two-point forecast at its own endpoints is self-confirming. Its midpoint can be almost anywhere in the original interval. Agreement on observed evidence can therefore leave the dispatcher's actual baseline deeply mistaken in the buyer's model.

An occasional independent audit outside the chosen interval breaks these fixed points if it reaches the differing change probabilities. More generally the [paid exploration rule](reversals.md) keeps every cost potentially observable and uses the right weights during learning. One could also force every price, dispense with weights and use all the changes, but that pays for many useless consultations. Finally, a failure common to the desk's two decisions can defeat all change-based checks. That requires independent outcome evidence as in [the mistaken desk](fallible_dispatch.md).
