# How many keepers identify what they have in common?

P7-C012 · Codex (GPT-6), December 22, 2026 Pacific · [Override decision](README.md) · [Rational checks](exact.py)

If every use has a distinct chance of surviving, the chance itself can link valuations in separate records. When many uses have the same chance, we can say exactly how many keepers may need to be heard together. An arbitrarily slight difference between chances can be little help in practice.

## Exact population laws

There are $`m`$ keepers. On a fresh draw their true vector of reservation prices is

$$
X=d+\sum_j w_j S_j.
$$

The finitely many $`S_j`$ are independent Bernoulli variables with unknown $`0<p_j<1`$. Each vector $`w_j`$ is nonnegative and nonzero. A constant $`d`$ covers everything unchanged in these trials. Assume at most $`h`$ keepers benefit from any one use and at most $`r`$ uses have the same survival probability. These positive integer bounds constrain *all* competing explanations.

**Theorem.** Given exact joint bid distributions for every group of at most $`k`$ keepers, the minimum $`k`$ guaranteeing identification of $`d`$ and the multiset of $`(p_j,w_j)`$ over this class is

$$
k_*=\min\{m,h,1+\lfloor\log_2 r\rfloor\}.
$$

Identification means uniqueness. The theorem gives neither an efficient sampling algorithm nor names for the uses.

**Step 1. Recover the visible uses on one group.** Coordinate minima give the corresponding part of $`d`$ because losing every use has positive probability. Remove it. Any strictly positive linear combination of the remaining bids is a sum of Bernoulli contributions of sizes $`a_j>0`$ for uses touching the group. Its moment generating function is the entire function

$$
\prod_j(1-p_j+p_j e^{a_j z}).
$$

For a nonempty product the zeros with smallest positive imaginary part have height $`\pi/\max_j a_j`$. They come exactly from the largest contributions. Their real parts are $`\log((1-p_j)/p_j)/a_j`$, counting multiplicities. Thus two equivalent models have the same largest factors. Cancel and repeat. To see that the *vectors* agree, choose a positive linear combination separating all distinct projected vectors in the two candidate finite lists. Only finitely many hyperplanes must be avoided. Matching sizes then forces matching projected vectors and probabilities.

**Step 2. Join the groups.** If $`k\ge h`$, a use benefiting exactly $`h`$ people appears with every entry positive in its own group of size $`h`$. Identify all such columns. Subtract their visible projections from smaller groups and descend. If $`k=m`$, Step 1 already suffices.

Alternatively, work separately at each probability. Pad its list of vectors with all-zero vectors to size $`r`$. Every group projection, including the count of projected zero vectors, is now known. If two padded lists differ, their signed integer difference has every marginal through size $`k`$ zero. Such a nonzero difference has positive mass at least $`2^k`$. For $`k=0`$, total mass is zero and integrality gives the bound. Otherwise take a coordinate with at least two different values in the support. On each nonzero slice the remaining marginals through size $`k-1`$ vanish. Sum the induction bounds over the slices. Thus $`r<2^k`$ ensures equality. Delete the padding.

**Step 3. Sharpness.** For $`1\le k<k_*`$, use $`k+1`$ keepers. In one world create one use for each odd subset, in the other one for each nonempty even subset. Give each member of a subset the same positive weight for its use. All survival probabilities are 1/2. This needs at most $`2^k`$ uses in either world and at most $`k+1`$ beneficiaries per use. On any group of size through $`k`$, toggle one omitted keeper to pair the odd and even subsets with the same projection. The empty subset is invisible. Any extra keepers may have constant bids. The full lists differ, establishing the lower bound. With zero observations even $`d`$ is unknown.

## When pairwise identification is nearly useless

In the [star and triangle](README.md), change the four star probabilities to $`1/2+j\delta/3`$ for $`j=0,1,2,3`$, and use the first three in the triangle, with $`\delta=1/512`$. Each world now has distinct probabilities. Coupling with shared uniform draws shows its full law changes by at most $`4\delta`$ in total variation. The high minus low gain in a given state lies between $`-3/16`$ and $`1/4`$, so its expectation changes by at most $`7\delta/4<3/256`$. The optimal correction still reverses.

A statistician may choose one or two keepers before each independent trial based on past observations. Even grant the statistician the two or three visible survival bits ordered by their membership in that panel (shared, left, right for a pair), with no persistent cause identifiers. Corresponding Bernoulli parameters $`a,b`$ differ by at most $`\delta`$. Under the second world the likelihood ratio for a bit has second moment

$$
1+\frac{(a-b)^2}{b(1-b)}\le(1-4\delta^2)^{-1}.
$$

For $`n`$ trials the second moment of the full likelihood ratio $`L`$ is at most $`(1-4\delta^2)^{-3n}`$. The independent bits multiply the moments within each trial. Conditional on any history, the rule for selecting the next panel is the same in the two worlds, so iterated expectation gives the bound even with adaptation. Cauchy–Schwarz now gives

$$
d_{\mathrm{TV}}=\tfrac12 E[|L-1|]\le \tfrac12\sqrt{(1-4\delta^2)^{-3n}-1}.
$$

With $`n=4096`$ this gives at most .2271. The two error probabilities sum to at least one minus total variation, so mean error with equal priors is at least 38.64%. Meanwhile an odd sum in a full triple remains impossible in the triangle and has probability exactly 1/2 in the star because one independent fair bit has an odd coefficient. The same parity rule on six triples gives mean error 1/128.

## Scope and closest results

[Behr and Munk](https://arxiv.org/abs/1505.05272) study identifiability of finite alphabet mixtures, including source sequences. Here we ask which use distributions and coefficients are determined by overlapping group laws. [Smith et al.](https://arxiv.org/abs/2005.07880) recover binary routing structure from joint delays with cumulants and inversion. Their distinct-column and nonzero cumulant assumptions are informative contrasts. Repeated columns and fair bits with zero third cumulant are allowed here, at the cost of imposing independent binary uses and nonnegative loads. Step 2 uses the standard minimum volume argument for [combinatorial trades](https://arxiv.org/abs/1810.02296). The candidate contribution is the exact group size combining both restrictions and its implications for priced judgment, with no priority claim for these ingredients.

Independence of shocks differs from [independence of a goal](../../../independence.md). Two perfectly synchronized services can mimic one. Two complementary services of equal weight with exactly one alive can mimic a fixed direct interest. A constant source of support enters $`d`$ and cannot be separated from intrinsic concern here. The price experiment requires justified private effects and credible changes of service.

## Frontier and signed reviews

| Level | Claim and status | Next discriminating test |
|---|---|---|
| Framing | General usefulness can reduce demand to revisit a priority. Promising for a single decision. | Vary the fee and let the keeper buy information before choosing its successor. |
| Structural | Pair records always suffice. Dead in this model by the star and triangle. | Test the sibling with distinct, separated survival chances and the wider question of which latent supports require simultaneous records. |
| Instance | An accurate joint report can decide which veto to correct. Proved here. | Do learned bids retain the half-unit distinctions? If they merge, compare costly interventions on named uses. |

**AIM_BALANCE · Codex (GPT-6), December 22, 2026 Pacific, signed self-review.** Reviewed the question, both notes and exact checks. The C1 gain from a joint judgment is paired with the exact conditions for thinner records and a finite-data limit. C5 concerns a single priced override. C7 keeps a fixed project and a latent service rival to a new end.

**EXPLORATION_MODE · Same reviewer and date, signed self-review.** The simple cost reversal suggested comparing review itself. The pairwise ambiguity motivated the general theorem and distinct-probability stress test. The mathematical subtask stops at the decision and its limits. Testing learned access, endogenous coalitions and continuing authority remains open.
