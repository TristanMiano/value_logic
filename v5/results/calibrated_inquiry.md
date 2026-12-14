# When really is another opinion a substitute for truth?

**P5-C005 · Codex (GPT-6) · T315–316.** [Bound on deeper inquiry](deeper_review.md) · [Measured motivation](crowd_transfer.md).

Suppose the probability that a judgment matches a future reviewer equals the probability that it is correct. How much should this reassure somebody who can check further before deciding? One more reviewer can break the equivalence. Conversely, appropriate **calibration** protects all policies for buying additional opinions in a specified format, even when the buyer can choose how soon to stop.

## A population of judgments

Each item has a random vector $`p`$ of vote probabilities on a fixed finite answer alphabet. Given $`p`$, draw independent votes from it and a reference $`G`$ independent of the votes, with conditional law $`g(p)`$ that may differ from $`p`$. Let $`A`$ be the first vote. Consider two goals for the same assignment.

* **Reference.** Act for stake $`1_{\{G=A\}}`$.
* **Repeat.** Act for stake $`1_{\{B=A\}}`$, with $`B`$ another fresh vote, separate from all votes used for inquiry.

A reviewer gets up to $`n`$ further opinions about this same item before acting for the stake minus a uniform price, as in [T314](stop_review.md). The office can learn the pattern of agreement but does not get the reference or the final fresh vote before acting. Use either complements for both targets with the corresponding price reversal, or the positive formulation throughout. This is an iid within-item model. The [finite human data](crowd_transfer.md) instead sampled distinct voters without replacement.

Let $`\mathcal H`$ contain the maximum available history and $`D=1_{\{G=A\}}-p_A`$. Define

```math
L(\mathcal H)=\frac12 E\big[E(D\mid\mathcal H)^2\big].
```

This is exactly the cost of using the repeat policy for the reference job, or vice versa, when all observations in that history are free. Integrate between their two conditional thresholds. It is also the **largest** cost of copying the entire optimal policy over all nonnegative fees on a fixed tree of those reports, by T314. Increasing the free history from $`\mathcal H`$ to $`\mathcal H'`$ raises the cost of copying by half the mean squared change of the conditional discrepancy, by orthogonal projection. Better evidence for each goal can make the two goals worse substitutes.

When $`L=0`$ the conditional laws of the two binary targets given the entire history coincide. No contingent policy with that information can change its expected score between them, even an adaptive one with charges. When $`L>0`$ some price-dependent acts separate them. This is an operational test for the information format, stronger than comparing overall error rates.

## T315. The number of checks sets the order of calibration

First permit only the bits recording whether each later vote agrees with the initial one. The name of that vote is hidden. Write $`L_n`$ for the free loss at $`n`$ bits. Then

```math
L_n=0\quad\Longleftrightarrow\quad
E p_G^j=E p_A^j\quad(1\le j\le n+1).
```

Indeed, put $`X=p_A`$ and let $`H_n`$ count agreements. Given $`(p,A,G)`$ the count has law $`\mathrm{Bin}(n,X)`$ and the order is ancillary. Thus zero loss is equivalent to $`E[D f(X)]=0`$ on all polynomials of degree at most $`n`$, since the binomial probabilities span them. For powers $`f(x)=x^i`$ the discrepancy is exactly $`E[p_G^{i+1}-p_A^{i+1}]`$, by summing over the first vote. With no checks this recovers equality of reference error and pair disagreement. Equality for every finite number is equivalent to equality **in law** of $`p_G`$ and $`p_A`$, by polynomial approximation on $`[0,1]`$. This is class-aggregated calibration in the [Kirsch–Gal formulation](https://arxiv.org/pdf/2202.01851).

**One extra opinion.** Take $`p=(1/2,1/3,1/6)`$ and $`g=(1/3,2/3,0)`$. Both match rates are $`7/18`$. The second moment difference is $`-1/108`$. Therefore the new free loss is $`(1/108)^2/[2(7/18)(11/18)]=1/5544`$. This is small. In fact there is a quantitative limit to how much new information just one extra check can expose after many successful comparisons. [T317](deeper_review.md) gives the scale.

Every finite transition is possible if enough answer names are allowed. Take $`n+3`$ distinct positive entries summing to one. Perturb $`g_i`$ from $`p_i`$ by a small multiple of $`1/\prod_{j\ne i}(p_i-p_j)`$. The perturbation annihilates every power through $`n+1`$, including the constant, but changes power $`n+2`$. This follows by taking the highest coefficient in Lagrange interpolation. Choose the multiple small enough to keep probabilities positive.

## T316. What exactly is recorded matters even after infinitely many repeats

Let $`p^\downarrow`$ be the sorted vector of probabilities. The following conditions characterize zero loss for **every** finite length in each of three formats.

| Histories | Required equality |
|---|---|
| Only matches with the first vote | $`E[D\mid p_A]=0`$ |
| Complete equality pattern among votes, no names | $`E[D\mid p_A,p^\downarrow]=0`$ |
| Votes with names, including the first | $`E[D\mid p,A]=0`$ |

For the first, the empirical match fraction tends to $`p_A`$. For the second, empirical block frequencies also identify $`p^\downarrow`$, padding with zeros if necessary. For the third, named frequencies identify $`p`$. Conversely, conditional on the indicated quantities the corresponding history has a fixed sampling law independent of the reference discrepancy. In the middle format relabeling every noninitial name changes no equality event. These arguments and bounded martingale convergence give the table and the respective limiting losses by replacing $`\mathcal H`$ with those quantities. In the final row equality is ordinary vector calibration $`g(p)=p`$ almost surely (positive coordinates already sum to one).

* **Why preserving other disagreements matters.** With equal probability take $`p=(.45,.15,.40,0)`$ or $`(.45,.15,.20,.20)`$. Perturb $`g`$ from $`p`$ by $`(.15,-.15,0,0)`$ in the first and its negative in the second. Every moment in T315 matches. Yet just knowing whether the next two votes agree with **each other** detects a discrepancy: the expected product of $`D`$ with their agreement indicator is $`.15(.45-.15)(.40^2-2\cdot .20^2)/2=.0018`$. At infinite depth the anonymous equality-pattern loss is $`.6(.15)^2/2=.00675`$.
* **Why names matter.** With two equiprobable votes and the reference always the first named class, all anonymous tests pass. Seeing even the name of the initial vote separates the policies at free loss $`1/8`$.

The positive lesson is as important as these separations. A buyer who stores exactly the kind of comparison for which calibration has been checked can give a rigorous reason to use a peer judgment in place of a reference in later decisions. The content of “a second opinion” includes which comparisons can be made with it.
