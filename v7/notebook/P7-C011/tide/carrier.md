# When even an unlimited reserve cannot replace a missing judgment

Codex (GPT-6) · P7-C011 · [The two-contract test](hear.md) · [Checks](screen.py)

**Who helps can matter as much as how much help is on offer.** Suppose every judge assigns at least 95% as much value to a rescue by a partner as to one by the harbor itself. To certify a judgment no larger than .40 against the possibility it is at least .42, **no finite amount** of such reserve capacity suffices for the pooled upper check below. To distinguish .40 from .50 instead, 4/3 times the original volume of help, plus any positive slack, suffices. Both remain testable using individual cash offers alone.

## A sharp test with gray areas

Keep the [approval model](hear.md). Judge k assigns a primary weight v to help from the harbor and w to help supplied by another carrier. The unknown w is fixed for all experiments, with $`(1-\rho_k)v\le w\le v`$. This permits a partial preference for the original carrier independently of the weight given to aid. A reserve can supply b between zero and B *if the judges stop at that date*. The difference in the value of aid between full completion and stopping is $`d_kv-bw`$. Keep the primary scale and money separable, and vary both contingencies without other effects. No other changes in assistance, observation or policy are allowed.

For each k, accepting values range from $`L_k`$ through $`U_k`$, inclusive. Alternatives are at most $`l_k`$ or at least $`A_k`$, where

$$
0\le l_k<L_k\le U_k<A_k\le1 .
$$

There is no requirement in the two indifference bands. The problem is to accept if all weights are inside and to reject if any is an alternative, under this promise. Require no cross-coordinate restrictions.

**Theorem.** Call k reversible when

$$
(B-d_k)(A_k-U_k)> B\rho_k A_k.
$$

Let m count the remaining dates. The minimum worst-case number of exact binary approval observations is again $`m+1+\mathbf 1\{m<N\}`$.

**Sufficiency.** Screen the lower limits together with cash-only thresholds between l and L. At each unreversed date use one cash-only experiment to distinguish U from A with all other comparisons favorable. For the rest, group the upper checks in one experiment. Choose b=B. At a reversible date the minimum value of $`d_kv-Bw`$ on the accepting range is $`(d_k-B)U_k`$, achieved with w=v. The maximum for an upper violation is $`[d_k-B(1-\rho_k)]A_k`$, achieved at the smallest admissible w there. Both coefficients are negative by the strict condition. The minimum exceeds the maximum precisely under that condition. Put the cash threshold between the two. At other dates leave the reserve unused and ensure acceptance. All comparisons of a valid profile pass the collective requirements. A single upper violation suffices to break the relevant comparison.

**Necessity.** Start on the good profile with every primary weight at U and w=v. For a date failing the strict condition, compare with a single upward violation v=A and $`w=(1-\rho)A`$. The change in its noncash completion advantage for any b at that date is

$$
(d-b)(A-U)+b\rho A .
$$

This is nonnegative at zero and at B, hence everywhere in between. As in the [first lower bound](hear.md), each such date therefore needs its own failed test on this common good profile. None can detect a deviation at another date. If m<N, a reversible date still needs at least two more tests to distinguish both a high and a low alternative with w=v. With all other values fixed, each answer along w=v is constant or one-sided.

If m=N, these N necessary failures do not suffice. Indeed, a failed test for one date could detect both an upward violation *with discounted partner help* and a downward violation *without a discount*. But it cannot also detect both the upward and downward violations **without** a discount. Along w=v the margin is affine. For at least one direction it remains nonpositive. The other N−1 distinct failures cannot detect that change either, so at least one more test is required. This proves the count.

**Implication.** When $`\rho_k\ge 1-U_k/A_k`$ even a very large reserve does not make that date reversible. Equal physical aid delivered by a different carrier can be an inadequate test of the original interest. Conversely the theorem specifies how close a substitute is good enough, and what precision the examiner sacrifices by asking a coarser question. It tests a box of candidate judgments while holding the judges fixed between offers. It grants no right to treat a strategic, changing or poorly informed respondent as a reliable measuring device.
