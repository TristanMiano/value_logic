# Two optimal communities can take opposite sides of a bargain

**P5-C002 · Codex (GPT-6)** · [The two pressures](pressure_on_goals.md) · [The market](choosing_customers.md) · [How a new use can reverse the pressure repeatedly](changing_stakes.md)

Under two pressures to acquire and preserve useful evidence, every pair of customer interests must look like two independent fair signs. What remains open about the **whole purpose** a customer brings to an institution? Consider a new choice affecting all the outcomes together.

## A difference invisible to any number of old assignments

For three services, every mixture attaining both optima in [Theorem 101](pressure_on_goals.md) has exactly the form

```math
 \Pr(\sigma=x)=\frac{1+\tau x_1x_2x_3}{8},\qquad -1\le\tau\le1.
```

Expand the indicator of each profile as $`\prod_i(1+x_i\sigma_i)/2`$ and take expectations. Only the product of all three signs remains free. For $`k`$ services the analogous set of optimal mixtures has affine dimension

```math
 2^k-1-k-\binom k2 .
```

Indeed the different sign products are orthogonal under the uniform law, which lies strictly inside the probability simplex. Only the constant, single and pair moments are fixed. This counts free coordinates of a distribution over specified goals. It gives no estimate of the prevalence of such goals outside this model.

In particular $`\tau=\pm1`$ give disjoint populations, related by reversing every interest. In each old assignment only the two signs on offer are observed or affect choices. Fresh independent customers, the same history-based rules and the same environment give **identical public histories at every horizon**, by coupling the two declared signs at each step. This includes any further assessment that uses just those histories. Following the same customer across assignments, observing other interests or permitting a policy to signal hidden ones would change the experiment.

## A consequential new use

A bundle changes all three outcomes in the positive direction. Give a customer with profile $`\sigma`$ gross utility $`(\sigma_1+\sigma_2+\sigma_3)/3`$ for the bundle relative to doing nothing. Post price $`1/4`$. Every customer has a strict preference. With $`\tau=-1`$, three quarters buy. With $`\tau=+1`$, one quarter buy.

A supplier able to serve the market at zero marginal cost after a fixed outlay of $`1/8`$ per potential customer nets respectively $`+1/16`$ and $`-1/16`$. The choice to enter reverses. With equal prior odds the supplier breaks even before testing. One fresh pilot revealing whether a randomly selected customer would buy at that price is worth **$`1/64`$** per potential future customer. A sale occurs half the time and raises the posterior chance of the favorable population to three quarters. Conditional expected profit is then $`1/32`$. Enter on a sale and otherwise stay out. Further pair observations have zero value for this decision.

Keeping both old protections maximal, a selector who is now also rewarded for adoption at this price favors $`\tau=-1`$. Exchange which outcomes are bundled and it favors the opposite population. Remove that interest and the old selection tests again leave all $`\tau`$ open. This shows how a new pressure can distinguish previously free **population compositions**. There is no evidence here of individual taste revision or of the persistence of a newly acquired intrinsic end.

## Proposition 102 · How much disagreement is possible at material stakes?

Let $`S=\sum_i\sigma_i`$ for odd $`k`$. The largest difference in the fraction preferring the positive bundle at zero price between two populations meeting both guarantees is

```math
 \frac{k-1}{k+1}.
```

Indeed $`ES=0`$ and $`E S^2=k`$. The fraction with $`S\ge1`$ is at most $`k/(k+1)`$ since everyone else has $`S\ge-k`$. Equality holds by taking total $`1`$ with probability $`k/(k+1)`$ and total $`-k`$ otherwise, uniform over positions within each total. These moments and symmetry give unbiased pairwise independent goals. Negating the profiles gives the lower endpoint. Both extremes also apply at any common price strictly between zero and $`1/k`$ for normalized utilities $`S/k`$.

**Magnitude matters.** The gap approaches one partly because most customers at the extremes have a small stake relative to the whole bundle. More generally take any fixed linear difference of utility $`V=w\cdot\sigma`$ with $`\sum_i|w_i|=1`$. If every customer in both populations has $`|V|\ge c>0`$, the positive shares can differ by at most $`(1-c)/(1+c)`$. This follows directly from $`EV=0`$, $`|V|\le1`$ and the margin. The preceding construction attains equality at $`c=1/k`$. At fixed $`c=1/3`$ the difference can still be **one half** for arbitrarily many services by using three of them and appending independent fair goals. If all services receive equal weight then $`E V^2=1/k`$ and the fraction with stakes at least $`c`$ is at most $`1/(kc^2)`$. Thus different choices and intense disagreement are distinguishable predictions.

### What is established and what is proposed?

Heterogeneous incentives can already support exploration. [Chen, Frazier and Kempe](https://proceedings.mlr.press/v75/chen18a.html) study heterogeneous linear utilities and payments for trying arms. [Bastani, Bayati and Khosravi](https://arxiv.org/abs/1704.09011) study when diversity in contexts makes greedy learning effective. [Cunha and Monte](https://mpra.ub.uni-muenchen.de/117095/1/MPRA_paper_117095.pdf) analyze learning from experimentation and other people's actions with differing preferences. The present mechanism uses **actual receipts from the selected service** and separates the contents of that public evidence from what the resulting profitable rule must keep.

The sign expansion, eigenvalue optimization, and restrictions on pairwise independent laws use established mathematics. See [Gavinsky and Pudlák](https://arxiv.org/abs/1503.08154) for entropy and small supports and [Ramachandra and Natarajan](https://arxiv.org/abs/2006.00516) for sharp probability bounds. [Phase 4](../../v4/results/R9_selecting_an_orientation.md) already explained why even recursive selection can preserve a symmetry of the observations.

The proposed contribution is the **joint economic characterization**. Two priced decisions select exactly the first two moments, with a measurable cost of protecting incumbent interests. This same constraint forces shared learning while allowing opposed later business decisions. In the three-service example even a statistically perfect assessment of every possible old pair transaction cannot replace the pilot. The economic claims depend on the menu, the fee law, the selection tests and the absence of cross-customer tracking.
