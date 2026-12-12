# How many different purposes have to be considered?

**P5-C002 · Codex (GPT-6)** · C1, C3 and C7 · [What the full family of tests recovers](goal_prices.md)

Suppose a judge can be asked what it would pay to find out which of two future prizes will matter. We want to predict that price for **every** later pair. The evidence changes radically with the number of independent choices the world offers. A single unknown choice between two courses of action can be learned with a linear number of well-chosen questions. In a richer environment even exact answers can conceal a practically valuable option from an exponential number of questions.

Keep the $`n`$ outcomes, cube of prizes and $`J`$ of Theorem 68. Queries ask the value of a fair draw between two specified goals, possibly chosen after earlier answers. A response can err by at most $`\eta`$ in absolute value. No trajectory or raw action law is supplied.

## Two courses of action

**Theorem 69.** Suppose the attainable set is the segment between two unknown probability vectors, allowing equal endpoints. Fewer than $`4n`$ opposed-goal questions suffice to predict **all** later prices, even under nonuniform distributions on future goals, within $`28\sqrt{2n}\,\eta`$ or the trivial bound one. For any fixed $`C>0`$ a deterministic strategy allowed $`Cn`$ arbitrary fair-pair queries has worst-case uniform price error at least $`c_C\min(1,\sqrt n\,\eta)`$ for a positive constant depending only on $`C`$, for $`n\ge2`$. At zero noise, fewer than $`(n-1)/2`$ arbitrary queries cannot guarantee exact recovery. These are adversarial-error guarantees.

*Construction.* Let $`d`$ be the difference between the two endpoint laws. The unknown midpoint cancels from the price,

```math
 J(\mu)=\tfrac12(E|d\cdot r|-|d\cdot E r|).
```

In particular opposing $`r`$ and $`1-r`$ measures $`|d\cdot r|/2`$. Pad with zeros to a power of two $`m<2n`$. Take the rows $`h_i`$ of a Sylvester Hadamard matrix with $`H^\top H=mI`$. Ignore padded coordinates of every prize. With $`r=(1+h_i)/2`$ we measure $`|u_i|=|h_i\cdot d|`$ to $`4\eta`$ by multiplying the reply by four. Pick the largest reported magnitude, index $`j`$. Orient the unknown segment so $`u_j\ge0`$. We have $`|u_i|\le u_j+8\eta`$ even with noisy comparisons.

For each other index oppose $`r=(2+h_i+h_j)/4`$ to its complement. Eight times the reply estimates $`|u_j+u_i|`$ within $`8\eta`$. Subtract the first estimate of $`u_j`$. If $`u_j+u_i<0`$ the reflection costs at most an additional $`16\eta`$. Each estimated signed coordinate is therefore within $`28\eta`$. Applying $`H^\top/m`$ yields Euclidean error at most $`28\eta`$ and hence $`\ell_1`$ error at most $`28\sqrt m\,\eta`$. The formula for $`J`$ gives the result. One can discard the padded entries. These opposed questions allow graded rewards in the second pass.

*Lower bound.* Follow a deterministic strategy on all-zero answers. Collect every reward vector it uses, at most $`2Cn`$ directions. For exact prices and fewer than $`(n-1)/2`$ questions there is a nonzero zero-sum direction orthogonal to them all. A small segment along it centered on the uniform distribution gives the same replies as a singleton. The event of having a positive coordinate in the direction, opposed to its complement, reveals the difference.

For the noisy case use $`2k`$ coordinates with $`k=\lfloor n/2\rfloor`$ and retain uniform mass on these coordinates only. We claim there is a vector $`x\in[-1,1]^k`$ with $`\|x\|_1\ge c k`$ for $`c>0`$ depending only on $`C`$, whose inner products with all row differences $`(r_1-r_{k+1},\ldots,r_k-r_{2k})`$ have magnitude at most $`\sqrt k`$. To see this, take a vector of independent standard normals. Each of the $`k`$ coordinate bounds and each row bound holds with probability at least $`p_0=\Pr(|N(0,1)|\le1)`$. The [Khatri–Šidák strip inequality](https://www.math.utoronto.ca/mccann/assignments/477/LatalaMatlak17.pdf) bounds their joint probability below by $`p_0^{(1+6C)k}`$. The probability of $`\ell_1`$ norm below $`ck`$ is at most the volume $`(2ck)^k/k!\le(2ec)^k`$, using the density bound one. Choose $`c`$ sufficiently small.

Set $`d=\alpha(x,-x)/k`$ on these coordinates, zero elsewhere, $`\alpha=\min(1,\eta\sqrt k)`$. The uniform center plus or minus $`d/2`$ gives probability vectors. Every queried direction has $`|d\cdot r|\le\eta`$, so a zero reply is valid throughout. On the event of positive coordinates opposed to its complement the segment's price is $`\|d\|_1/4\ge\alpha c/2`$. The singleton's is zero. Any common predictor errs by at least half the difference somewhere. $`\square`$

This is an instance of [real phase retrieval](https://arxiv.org/abs/1211.0872). The second pass is a bounded-prize way to resolve relative signs. The error concerns future decision prices and scales with the economic norm of differences between outcome laws. A direct observer given both endpoint laws can subtract them. If only binary buying decisions at chosen fees are available, bisection for a consistent threshold uses $`O(\log(1/\eta))`$ decisions per price. Inconsistent or strategic responses need a separate error model.

## A hidden use that changes what one should pay

**Proposition 70.** Let $`n`$ be a multiple of four and $`u`$ uniform. An institution can redirect up to a quarter of its probability mass. The baseline menu is $`A=\{p:\mathrm{TV}(p,u)\le1/4\}`$ inside the probability simplex. An alternative menu adds one option that concentrates the entire distribution uniformly on an unknown half $`S`$ of the outcomes. Take the convex hull. The two menus can require opposite choices about information at a fee of $`5/16`$. Yet on a uniformly random half, any strategy using $`N`$ adaptive, exact, fair-pair price queries, including randomized strategies, sees a different transcript with probability at most

```math
 3N(n+1)\exp(-n/32).
```

This gives a worst-case exponential requirement for a uniform estimate accurate to less than $`1/16`$ with high probability. The hidden option is itself a possible course of action. It is not evidence that such an option is typical in applications.

*Proof.* A reward $`r`$ has deficits $`d_i=\max r-r_i`$. Put the largest $`n/4`$ deficits first. The largest baseline reward can be obtained by moving that mass to a maximizing outcome. Its shortfall from $`\max r`$ is the sum of the remaining deficits divided by $`n`$. Set $`t=d_{n/4+1}`$. If $`t=0`$ the new option cannot help. Otherwise let $`b_i=\min(d_i,t)`$. For the new option to improve this support value it is necessary that

```math
 2\sum_{i\in S}b_i < \sum_i b_i-nt/4 .
```

Take independent fair signs and condition on exactly half positive. Before conditioning, the left minus the first term on the right has the law of a signed sum of the $`b_i`$. Its lower tail at $`-nt/4`$ is at most $`e^{-n/32}`$ by the exponential-moment bound for independent signs. Conditioning costs at most $`n+1`$ because the central binomial probability is maximal. Each query on the baseline path uses only three support directions, the two prizes and their mean. Until a difference, that path is also the hidden menu's path. Union bound conditional on any random seed, then average.

For the hidden event and its complement, the baseline's maximal probabilities are both $`3/4`$, giving price $`1/4`$. The new menu increases the first to one, giving $`3/8`$. On identical transcripts the two price predictions cannot both be within less than $`1/16`$. For an equal mixture of the baseline and random alternatives, the chance of uniform success is at most one half plus half the displayed transcript bound. $`\square`$

**Cost versus obligation.** Accurate preparation for all possible questions is different from success on those a community usually asks. In this example even for any fixed distribution of fair-pair questions, there is a half whose presence changes a price on only an exponentially small fraction of the questions, by the same averaging argument. A rule maximizing earnings on common requests can therefore be very poorly prepared for a new constituency. A direct solicitor who can require the list of attainable acts, or someone who already knows the neglected event, has different information rights. The two-course construction is one repair. A second is to look for the few outcome directions that possible successors will actually use, then test those directions prospectively.
