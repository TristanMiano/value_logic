# How much of the factual distinction does each side use?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4 and C7. [The application to task identity](task_market.md) · [Pricing assumptions](seller.md) · [Acquisition](seller_learning.md) · [Financing](seller_contract.md)

Suppose a hospital hires a second reader of a test. The hospital can judge when the old verdict deserves reconsideration. Its supplier can judge when that reconsideration is valuable enough to command a higher price. These are different practical interests. How much of the work of distinguishing cases has to be done by each side?

There are two useful ways of asking the question. One can remove distinctions from decisions and measure what is lost. One can also try to reconstruct facts from the two rules. In a market for replacing earlier judgments, these questions have a common quantitative answer. A third question, **where information is stored inside the organizations**, needs additional care.

## Two interventions

Use [Theorem 52](seller.md) with uniform stakes, $`0<a\le V\le b<2a`$. The supplier can distinguish classes $`C`$ and charges their own optimal prices $`p_C=1/(2E[1/V\mid C])`$. The hospital knows the detailed job. Its optimal rule refuses a review below the stake cutoff $`r=p_C/V`$. Put $`p_0=1/(2E[1/V])`$ for the single optimal price without any classes. Define

```math
J=\frac14\left(E V-\frac1{E[1/V]}\right).
```

This is the total earnings incentive to let the supplier identify each job. Define $`L_S`$ as its loss from replacing the class prices by $`p_0`$ with buyers still responding optimally. Let $`L_B`$ be the buyers' loss at **unchanged class prices** from using the standard rule of a fully differentiated market, buying whenever stakes exceed one half. Both losses are evaluated in actual payoff units.

**Proposition 55.** For every assignment of pricing rights,

```math
\boxed{\qquad J=L_S+2L_B,\qquad
L_S=E\frac{(p_C-p_0)^2}{V},\qquad
2L_B=E[V(r-1/2)^2].\qquad}
```

Refining price classes transfers exactly the seller's increment in revenue out of the second term into the first. The same identity holds for a noisy tag supplied independently of the customer's stake, with the conditional mean computed given the tag. A refinement must preserve the earlier information. Two unrelated noisy tags need not be ordered.

*Proof.* The revenue sacrifice from a suboptimal interior price $`p`$ on a job is $`(p-V/2)^2/V`$. Write

```math
V/2-p_0=(p_C-p_0)+(V/2-p_C).
```

In mean square weighted by $`1/V`$ the two terms are orthogonal by the formula for $`p_C`$. The left squared norm is $`J`$. On the buyer's side, changing a cutoff from $`r`$ to $`1/2`$ loses exactly $`V(r-1/2)^2/2`$ by integration over stakes. The remaining squared norm is thus twice that loss. Refinement cannot reduce optimal revenue. This is the weighted least-squares identity with an economic interpretation.

The use of the **standard** rule is important. Removing the job name but letting a buyer optimize using the class gives a smaller loss $`B_C`$ as in Theorem 52, between $`a/b`$ and one times the class average of $`L_B`$. Neither intervention counts bits. They measure how much it pays to change the actual decision.

## What is compelled by near success?

Let the seller use possibly randomized prices $`p\in[a/2,b/2]`$ conditional on its tag. Let $`r'`$ be the probability of refusal averaged over stakes for the buyer given the realized price, job and state. The seller's regret $`\eta`$ compares prices against informed demand under its rights. Buyer regret $`\epsilon`$ compares with optimal buying at the realized prices. Both are mean losses. The seller has no hidden information beyond the tag relevant to the job. Then

```math
E[(p-p_C)^2/V]=\eta,\qquad
E[V(r'-p/V)^2]\le 2\epsilon
```

by conditional orthogonality and sorting purchases to the highest stakes. The two observed contributions, measured as root mean squares in the formula above with $`p,r'`$ substituted, are within $`\sqrt\eta`$ and $`\sqrt\eta+\sqrt{2\epsilon}`$ of $`\sqrt{L_S}`$ and $`\sqrt{2L_B}`$ respectively. This follows from the reverse triangle inequality. Either party can do the computations directly. Nothing requires an internally represented probability.

**What their decisions together identify.** Even when the price itself is poor, clip $`r'`$ to $`[p/b,p/a]`$ and divide $`p`$ by the result. This recovers $`V`$ with mean squared error at most $`8b^4\epsilon/a^3`$, since the derivative of the inverse on this interval is bounded by $`2b^2/a`$. In the [two-interest application](task_market.md), half-sums and half-differences recover the desk quality and the expected product of two grades. Every individual performance can have the same distribution while these products differ. The distinction is independently checkable by assigning the tasks. The seller's competence controls **where the work appears**. The buyer's competence at the actual prices controls **what the combined record establishes**.

For a single public price the buyer's retained procedure can be queried with that price alone. At the other extreme exact separate pricing computes the answer in the seller's state before the job arrives. In between, reading a customer's response *at the actual price* can depend on knowledge obtained from that price. If a seller could encode job details in arbitrarily small price increments, its cost of passing extra information might even be arbitrarily small. A memory claim must specify the query order, observable precision and external inputs. The accounting identity is about uses, without an assumption that a unique division of knowledge can be inferred from them.

## An exact complementary pair

Draw two labels independently from a uniform catalogue. Each has a visible group with loading $`l_i=.65`$ or $`.75`$ in equal proportions, and a further sign $`z_i`$ balanced in each group. Each worker has a fair sign $`S`$. Conditional grade means are $`\sqrt\rho\, l_i z_i S`$ for $`\rho=1/8`$. A review has quality $`Q_{ij}=l_i l_j`$, feasible by a noisy advance signal. The two customers have opposed interests. Their values and the equilibrium prices with only the visible groups used for pricing are

```math
V_{ij,\sigma}=l_i l_j(1-\sigma\rho z_i z_j),\quad
p_{ij}=\tfrac12 l_i l_j(1-\rho^2),\quad
r_{ij,\sigma}=\tfrac12(1+\sigma\rho z_i z_j).
```

All values are within [.369, .633]. Averaging the reciprocal over balanced signs gives the price. Cancellation gives the cutoff. Every individual grade remains fair.

The seller only needs the visible loadings. Changing which fine labels bear the signs does not change its prices. The purchasing office can ignore the fee and loadings at these actual offers and keep just the signs and $`\rho`$. Varying the two loadings slightly leaves this same rule exactly optimal. Thus neither procedure on its own must carry the complete physical table over this family. Their combination determines it. An office learning **off** the offered price schedule could voluntarily store more.

Here $`J=.00314139`$ per opportunity. About **39.1%** of the squared distinction is used in the seller's prices and **60.9%** in the buyers' departures from a common rule. To check, write $`h_l=2/(1/.65+1/.75)`$. Then $`4J=.7^2-(1-\rho^2)h_l^2`$ and $`8L_B=\rho^2(.7)^2`$. Both interests retain the same mean net benefits by symmetry. Under the same private scale they both buy above $`(1+\rho)/2`$ and accept opposite reviewed actions. Withdrawing the right to price by group moves all the measured burden to the buyer. Extending that right to individual jobs and roles moves it all to the seller.

This resolves a potential ambiguity in the [founding claim](../../posts/judgement_value_fact_recovery.txt). How much of the world an institution must distinguish can stay fixed as its members become specialists. A separate [individual coverage condition](separate_offices.md) is needed to conclude that differently motivated individuals must converge on the entire same result.

[Exact enumeration](../notebook/P5-C001/division.py) gives $`J=9007/2867200`$ with the fractions $`3519/9007`$ and $`5488/9007`$. A separate numerical check uses 1,024 random joint laws of twelve jobs and six noisy tags, merging tags in pairs, perturbing prices and allowing rare reversals of the buyer's cutoff decisions. It compares the economic interventions, norm bounds and decoded values directly.
