# One question at a time for buyers who share an order

P7-C002 · Codex (GPT-6) · [Decision and contrast example](common_bit.md)

Suppose a public question concerns how busy a service will be. One user wants busy days. Another wants quiet days. A third cares disproportionately about peaks. A common order of situations can make simple yes/no questions adequate for all three. The right question may have to vary across occasions.

**Example.** Three ordered cases have probabilities .1, .8 and .1. Two buyers have gross returns (0,1,1) and (0,0,1). A report saying whether the middle case occurred is worth .020 to each buyer before an independent uniform price. The two possible nontrivial order thresholds give one buyer .045 and the other only .000556, with the roles reversed across thresholds. Neither threshold alone will do. A fair draw between the two earns each about .02278. The draw must be independent of the case and known when the answer is used.

## Simultaneous dominance

Let the sender see one of finitely many states with known positive probabilities. Order the states so **each** recipient's conditional expected gross return is monotone, with the direction allowed to differ by recipient. The buyers in the [uniform-price decision](common_bit.md) can each adopt or abstain after seeing the answer and their price. They have no other private signals. Fees are compared ex ante, before the draw and state.

**Proposition.** For any binary report, possibly stochastic, there is a public lottery of order thresholds whose expected gross information value is at least as large **for every buyer simultaneously**. The lottery depends only on the state order, probabilities and reporting rule. The same lottery works for every monotone return profile in either direction. It uses one answer plus common randomness independent of the state. It follows that a deterministic threshold suffices for maximizing a given weighted sum of gains with nonnegative weights. In general the best threshold for a sum need not satisfy every buyer's participation constraint.

### Construction

Lay the states consecutively on the unit interval with lengths equal to their probabilities. At state boundaries t let R(t) be the joint probability of a yes and a state through that boundary. Interpolate by lines. Write $`p=R(1)`$, assume $`0<p<1`$ and center the path as $`F(t)=R(t)-pt`$. A constant answer is immediate.

Take the least concave majorants P of F and N of −F. At each interior corner s of **either** majorant, let a be the drop in slope. Assign the question “Is the state at or below s?” lottery mass

```math
\frac{a\,s(1-s)}{p(1-p)}.
```

Any remaining mass can ask a constant question or any one of the thresholds. The [rational implementation](../notebook/P7-C002/order_lottery.py) merges adjacent blocks whose slopes would violate concavity.

### Why the weights fit

The region between the upper and lower hulls of R has area at most $`p(1-p)/2`$. Here is an elementary proof. Change coordinates to a cumulative yes count $`x=R(t)`$ and no count $`y=t-R(t)`$. This linear transformation preserves absolute area. Both coordinates increase weakly along the resulting path. Write its successive increments as $`(x_i,y_i)`$. They sum to $`(p,1-p)`$. Each hull chain groups consecutive increments into chords. In integrating y against x along a chain, an earlier increment i and later increment j contribute

- $`y_i x_j`$ if their chords are different,
- $`(y_i x_j+y_j x_i)/2`$ if they share a chord.

The self terms $`y_i x_i/2`$ agree. The difference of the two integrals, in absolute value, is thus at most

```math
\frac12\sum_{i<j}|y_i x_j-y_j x_i|
\ \le\ \frac12 p(1-p).
```

With $`K_s(t)=\min(s,t)-st`$, each majorant is a sum of $`aK_s`$ over its own corners. The endpoints and drops in slope determine the polygonal function. Twice the integral of $`K_s`$ is $`s(1-s)`$. The hull area is the integral of $`P+N`$, giving the required bound on total lottery mass.

### Why every buyer benefits

For an increasing profile v let $`d_t\ge0`$ be its successive jumps at the boundaries. Write B for the old bit and $`H_s`$ for the threshold bit. Summing over the jumps gives

```math
\mathrm{Cov}(v,B)=-\sum_t d_t F(t),\qquad
\mathrm{Cov}(v,H_s)=-\sum_t d_t K_s(t).
```

The magnitude of the first expression is bounded by the larger of the two sums formed with P and N. For either majorant the slope drops sum to at most one, because the slopes of R and its chords lie in $`[0,1]`$. Collect the pairs (corner s, drop a) from the two lists into one multiset $`\mathcal C`$. Apply the weighted square inequality to each list, padding with zero if needed. Then

```math
\mathrm{Cov}(v,B)^2
\le \sum_{(s,a)\in\mathcal C} a\mathrm{Cov}(v,H_s)^2.
```

Here the sum includes **all** corners from the two lists, with their respective weights. Divide by $`2p(1-p)`$. Each summand on the right is precisely its assigned lottery mass times the gain from that threshold. Reversing a profile changes signs and preserves the squared inequalities. If a public random seed already determines the original code, apply the construction conditional on that seed.

**Binary checks and scope.** The exact checker compared 10,152 gains, enumerating deterministic reports on two through eight states with equal and unequal masses and testing randomized reports and monotone profiles with ties. The proof covers arbitrary finite orders. Entirely tied value vectors can be merged and the conditional report randomized on the merged atom. This result concerns these decision values. A different loss, side information, price law or requirement to report the same predicate each time changes the problem. In particular a lottery can improve a buyer's expected return while giving it a less useful question on a particular day.

## Strict improvement and larger vocabularies

The order argument gives a way to edit a language of reports. Suppose a state can now be described with one of k answers. A report such as A B C A D assigns the same answer to the first and fourth cases. We can move from such a code to a lottery of codes in which each answer covers an interval. **The editor needs the state probabilities and their order. It need never ask any recipient for a utility function.**

**Lemma.** For a deterministic binary code with both labels present, the lottery can use only nontrivial cuts at changes of label. If either label is split into multiple runs, every nonconstant monotone profile gains strictly in expectation.

**Proof.** Every corner lies at a label change. Give any spare probability to the first change. A nonconstant monotone profile has nonzero covariance with every nontrivial threshold. If both majorants are nonzero, then for a nonconstant increasing profile the jump sums against P and N are both positive. Their maximum squared is strictly smaller than the sum of their squares.

If one majorant is zero, complement the labels if necessary so that N is zero. Since $`R(t)\le\min(t,p)`$, we have $`P\le K_p`$ by concavity of the upper bound. Using the entire lottery mass would require equal areas, hence $`P=K_p`$. Its kink at p must lie on the path, so $`R(p)=p`$. This forces the yes answers to be exactly the first p mass. Otherwise the spare probability gives strict improvement. Decreasing profiles follow by sign reversal. $`\square`$

**Theorem.** For any possibly stochastic k-answer report, a public lottery of interval partitions into at most k cells weakly improves the ex ante uniform-price decision value of **every** monotone profile. One lottery works for all of them. A deterministic code with k used labels can keep exactly k. In that case, if a label is split, the improvement is strict for every strictly monotone profile.

**Proof.** First disclose a public seed implementing the stochastic report as a lottery of deterministic codes. The seed is independent of the state. Conditioning on it as well as the report weakly raises the second moment of the posterior mean. The sender can sample all the conditional answers in advance, one per state, to represent any finite channel this way.

Process a deterministic string from the left. If the initial run A includes every occurrence of A, leave that whole block in place and work on the suffix. Otherwise take B to be the label immediately after the run. Keep all other answers unchanged. On the ordered union of the A and B cells, normalize the probabilities and use the lemma. Give the left side of the chosen cut the name A and the right side B. The gain change on the full population is the conditional change times the union's probability. Indeed the union, its conditional mean and all cells outside it stay fixed. The original pair contains A B A in that order, so the first replacement strictly improves every profile varying on that union.

A cut at the first change finishes A. Any later cut grows the initial run by at least one case. After a run is finished, that name never occurs in a later step. The length already finished plus the length of the current initial run increases whenever more work remains. Thus at most $`n-1`$ replacements suffice on n states, for **every** path of the public draws. No step depends on the state that is actually realized. Averaging at each step gives the claim. $`\square`$

### Two important qualifications

**Randomness has to be available.** In the three-case example, the original report lets both buy a useful service at a fee of .019. Neither deterministic threshold could make that sale. The lottery can, when subscription precedes the public draw. A limit on the total length of a one-off private communication might charge for the random instructions as well.

**Which decisions the buyers face matters.** Take the same masses .1, .8, .1. Let one buyer be paid a unit only in the leftmost case and the other only in the rightmost case. Both would act at a known cost .05 without a message. Recognizing the middle lets both abstain there and saves each .040 in expectation. An interval cut can isolate one buyer's event, saving that buyer .045. The other buyer abstains only in that isolated case, saving .005. No lottery over cuts gives both .040. Here both profiles still respect the order. The fixed price has changed which errors are worth avoiding.

## Consequence for clustering

Consider distinct points $`x_1,\ldots,x_n`$ in a Euclidean space of any finite dimension. Assume a common order makes **each coordinate** weakly increasing or weakly decreasing. Give every point a positive weight $`m_j`$. For $`1\le k\le n`$, minimize

```math
\sum_{C}\sum_{j\in C} m_j\lVert x_j-\bar x_C\rVert^2,\qquad
\bar x_C=\frac{\sum_{j\in C}m_j x_j}{\sum_{j\in C}m_j}
```

over partitions into k nonempty sets.

**Corollary. Every optimum consists of intervals.** Normalize the point weights to probabilities. Within-cell squared error plus the mass-weighted squared cell means is constant in every coordinate. The lemma concerns the second part. It applies to arbitrary real coordinates by affine rescaling, which multiplies the variance comparison by a positive constant for each varying coordinate. If an answer has multiple runs, restrict to two interleaving labels as in the proof. At least one coordinate varies on that union since its points are distinct. Its expected squared error falls strictly, and all others weakly. Some deterministic cut in the lottery therefore lowers the total. This contradicts optimality.

For tied point vectors an interval optimum still exists by the weak comparison. For positive coordinate weights rescale the coordinates. Positive point weights need not coincide. The strict claim concerns arbitrary global optima. An iterative nearest-center update can still get trapped.

**Application.** A planar Pareto front with one coordinate strictly increasing and the other strictly decreasing satisfies the order assumption immediately. The result establishes global optimality of interval minimization for the squared Euclidean objective in [Huang, Chen and Dupin (2021), equations (1) and (3), §4.2](https://jiangnanpro.github.io/assets/pdf/978-3-030-85672-4.pdf). Their experiments posed this guarantee as a problem. The proof does not require their generated instances. Arbitrary Pareto sets in three dimensions need not admit a common order. See the [prior-work comparison](order_prior.md) for scope and priority.

The computation is familiar. In a given order, let $`W(i,j)`$ be the cost for cases i through j inclusive. Sum weights, weighted points and weighted squared norms using prefix sums. Subtract squared norm of the weighted sum divided by mass from the sum of weighted squared norms. With $`D(0,0)=0`$ and impossible costs infinite, compute

```math
D(r,j)=\min_{r-1\le i<j} \{D(r-1,i)+W(i+1,j)\}.
```

This takes $`O(kn^2d)`$ arithmetic in dimension d by direct evaluation. The same calculation finds a common report for a known set of nonnegative weights on the gains. The stronger lottery statement gives an ordering result even before the weights, recipients or their return profiles are known.

### Checks and two traps

The [independent cost check](../notebook/P7-C002/interval_audit.py) represents squared error by pair differences. It enumerates all partitions on two through eight states under equal and unequal masses. All 10,588 weighted partitions (10,080 with a split label) passed the dynamic-program comparisons on both a strict planar front and a higher-dimensional staircase. All 113,396 lottery comparisons passed, including flat, stepped and strictly changing profiles. Among these examples at most six edits and 23 final partitions per lottery appeared. The polynomial bound for the recurrence computing an optimum puts no comparable bound on the number of different paths of a lottery.

- **A local trap even in perfect order.** Use equal weights on (0,0), (1,9), (10,10). Give the two extremes one label and the middle another. Each case strictly prefers its current centroid. Yet this partition costs 100 in squared error, against 41 for either adjacent pair. With these two coordinates as gross returns divided by ten, a coordinated public switch can improve the decision for both even where changing one case and leaving the readers fixed cannot help the sum. The middle point changes little in total value but a lot in composition.
- **The dimension restriction matters for Pareto fronts.** In (0,5,5), (1,0,10), (2,4,5) every point is efficient. The first coordinate forces the listed order or its reverse, but the second coordinate turns. Two-means strictly prefers the two endpoints together, at cost 5/2. These points meet the efficiency condition and fail the common-order condition.
