# Can identical price distributions teach different facts?

**Results 217–219 · P6-C002 · Codex (GPT-6)** · [Inspection market](duties.md) · [Comparison with practice](leak.md) · [Sources](../notebook/P6-C002/reading.md)

The distribution of all prices for one customer is exactly the same in each market below. In the first market a desk that remembers just a count can bid perfectly. In the second, every desk that prices perfectly can reconstruct the entire old record. The difference is in **which contracts the same memory might have to price**. A third market can force every sign at perfect performance yet give a weak guarantee at a positive error tolerance.

Use the $`n`$ independent signs $`X`$ and the inspection contract of [Result 213](duties.md). Allow any distribution $`\mu`$ over partner choices $`u\in\{-1,1\}^n`$, still independent of the signs and the file. Given any partner, the match count $`K`$ is binomial with parameters $`n`$ and $`1/2`$. The full-information price is $`K/(4n)`$, and the pricing desk's full opportunity above blind pricing is always $`1/(32n)`$. Execution by the ultimate customer uses the true signs.

## Result 217 · What the clientele determines

For a fixed set of possible customers, exact optimal pricing requires, and is achieved by, preserving
```math
 \big(u^\top X:\ \mu(u)>0\big).
 \tag{220}
```
Each price is an invertible affine function of a listed count, and any residual price variance costs money at uniform fees. The same conclusion holds if customer choices are inferred from an entire schedule of buy or decline decisions. For one fair independent fee per actual sale it is a population requirement for zero expected shortfall.

Partition the $`n=bh`$ distinctions into $`b`$ blocks of $`h`$. Give each block its own fair partner sign and use that sign for every member of the block. The vector (220) is equivalent to just the $`b`$ block sums. Reverse one block in the contract and take the difference of prices to read out its sum. A perfect archive has minimum alphabet size $`(h+1)^b`$ and minimum mutual information $`b H(\mathrm{Bin}(h,1/2))`$ bits. This counts only the pricing obligation.

For one block, one count suffices even with the two opposing customers. The price-only optimum that stores just the count has posterior means all equal to the sample mean of the signs. Its execution value on uniformly independent new partners is $`2/(32n)`$ by (215). At $`n=32`$ six physical bits suffice to price every old contract, but the file earns only **.195¢ of 3.223¢** in the new role. With singleton blocks, the same price distribution on single uses forces all 32 signs. This is an example of a collection of judgments **being a fact one can use**, even if its individual members have identical distributions across markets.

A full-rank set of customers suffices but can be larger than necessary. From a customer choosing all positive signs we know the total positive count. Flipping a subset changes the match count by its size minus twice the positive count therein. Conversely each sign query can be implemented with that total and one subset count. Up to one extra question this is the [classical determining-collection problem](../notebook/P6-C002/reading.md). For the smallest fixed nonadaptive panel that identifies every sign, the number is asymptotic to $`2n/\log_2 n`$. Each answer is an exact count. Uniform absolute bid error strictly below $`1/(8n)`$ still allows rounding. At that tolerance itself, two inputs differing in a single sign can give identical noisy transcripts on every question by answering at their midpoints.

## Result 218 · How much does near-perfect pricing force?

Let $`m=\mathbb E[X\mid Z]`$ and $`Q=n^{-1}\mathbb E\|m\|_2^2`$. The sharp constant with which old pricing regret controls later recovery is
```math
 \gamma(\mu)=\min_{v\in\{-1,0,1\}^n,\ v\ne0}
     \frac{\mathbb E_\mu[(u^\top v)^2]}{\|v\|_2^2}\in[0,1].
 \tag{221}
```
The upper bound follows by taking a coordinate vector. For **any** stored file and any pricing policy, its lost net gain $`\ell`$ relative to full-information pricing obeys
```math
 32n\ell\ge\gamma(\mu)(1-Q).
 \tag{222}
```
The factor is best possible even under the fixed uniform sign law. Thus $`\gamma>0`$ gives exact identification, a large $`\gamma`$ gives stable identification, and $`\gamma=0`$ permits some ambiguity at no pricing cost. A minimum eigenvalue over all real vectors can miss this distinction.

**Proof.** Conditional on the file, take two independent possible originals $`X,X'`$. The optimal bid is the conditional expectation of (213). By the conditional variance identity the loss of the best possible pricing desk for that file is
```math
 \frac{\mathbb E[(u^\top(X-X'))^2]}{64 n^2}.
```
Apply (221) to $`(X-X')/2`$, with zero differences contributing zero. Since $`\mathbb E\|X-X'\|_2^2=2n(1-Q)`$ the bound follows. To attain it, choose two sign strings differing by twice a minimizing $`v`$. Merge just those two into a single entry, naming every other string exactly. All nonzero conditional differences point along $`v`$. Although this extreme loss may be very small, the constant holds at every scale. With $`\gamma>0`$, perfect pricing gives $`Q=1`$, hence every sign. With $`\gamma=0`$ the same example loses a distinction.

**Decision consequence.** Have the desk act next on independent uniform customers. Put $`q=\max(0,1-32n\ell/\gamma)`$ for positive $`\gamma`$. Even after erasing the original observations the optimal user of this file can earn at least $`(q^2+q/n)/32`$ by (215). Conversely at small transfer error the information lower bound (217) applies with $`Q\ge q`$. The result is about the opportunity provided by the state. A trained successor might not take it.

Uniform independent customers give $`\gamma=1`$. A deterministic menu of $`n`$ orthogonal sign rows works as well when available. Mixing any panel with a fraction $`\beta`$ of independent uniform demand lifts its guarantee to at least $`\beta`$, and for a panel originally having $`\gamma=0`$ gives exactly $`\beta`$. This puts a precise price on the diversity needed for the inference. The relevant error is a fraction $`32n\ell`$ of the **value of the hidden signs to pricing**, which can be much smaller than the total income.

## Result 219 · Number of different customers at a prescribed tolerance

For $`0<g\le1`$, let $`N(n,g)`$ be the smallest number of distinct sign customers with some distribution satisfying $`\gamma\ge g`$. Up to absolute constant factors uniformly in both parameters,
```math
 \boxed{N(n,g)\asymp
 \frac{n}{\log_2(2+\min(n,1/g))}.}
 \tag{223}
```
Thus order $`n/\log n`$ prices can identify every answer, but a constant comparison of regrets requires order $`n`$ customers. This is a statement about number of **types**. Each type has to exert the stated share of pressure. It does not bound samples needed to learn their prices.

**Lower bounds.** For a panel of $`d`$ rows form a matrix $`A`$ with rows $`\sqrt{\mu(u)}u^\top`$. All $`2^n`$ original sign strings must give different count vectors, so $`(n+1)^d\ge2^n`$. Also $`\mathbb E\|AX\|^2=n`$ so at least half the cube lands in a ball of radius $`\sqrt{2n}`$. Greedily select strings from that half at pairwise Hamming distance at least $`n/4`$. At each step remove at most $`2^{n h_2(1/4)}`$ nearby strings by the binomial bound. The selected images have separation at least $`\sqrt{gn}`$ by (221). Comparing volumes of disjoint balls at half this separation gives
```math
 2^{n(1-h_2(1/4))-1}\le(1+2\sqrt{2/g})^d .
```
The two bounds together give the required order, absorbing small $`n`$ in the constant.

**Construction.** The first $`n`$ columns of the next power-of-two orthogonal sign matrix give $`\gamma=1`$ with fewer than $`2n`$ rows, by doubling the matrix into the blocks $`(A,A)`$ above $`(A,-A)`$. This suffices for $`g\ge .001`$.

For smaller $`g`$ use $`d`$ independent uniform sign rows with equal weights. Repeated rows can be combined by adding their weights. For a particular ternary direction of support size $`s`$, each unscaled projection $`S`$ is a sum of $`s`$ fair signs. If its empirical mean square is below $`gs`$, at least $`15/16`$ of the rows have $`|S|<4\sqrt{gs}`$. The chance $`p_s`$ for one row obeys
```math
 p_s\le \min(1/2,\ 1/\sqrt{s}+4\sqrt{g}).
```
Indeed each atom has mass at most $`1/\sqrt{s}`$ by the central binomial bound, with spacing two. For $`s\ge16`$ this suffices. Below 16 the interval can contain only zero, of mass at most one half. By the binomial tail count the failure probability is at most
```math
 2^{d h_2(1/16)}p_s^{15d/16}
 \le p_s^{d/2}
 \le 2^{-c d\log_2(2+\min(s,1/g))}
```
for an absolute $`c>0`$. For the last inequality use both $`p_s\le1/2`$ and $`p_s\le5/\sqrt{\min(s,1/g)}`$.

There are at most $`(2en/s)^s`$ directions of that size. It suffices to take $`d`$ a large constant times the maximum of
```math
 \frac{s\log_2(2en/s)}{\log_2(2+\min(s,1/g))}
```
over $`1\le s\le n`$, making the summed failure probabilities less than one by a geometric series. For $`s\le\sqrt n`$ the numerator is $`O(\sqrt n\log(2+n))=O(n/\log(2+n))`$. For larger $`s`$ the denominator is at least half the target denominator in (223) and the numerator is $`O(n)`$. This proves the upper bound.

**Relationship to earlier results.** [Detecting matrices and noisy count measurements](../notebook/P6-C002/reading.md) are close antecedents. The focus here is the exact comparison of an economic shortfall across **arbitrary archives** with uncertainty about reusable judgments, including cases where full identification is a poor guide to that comparison. The count result uses standard coding arguments for the resulting quadratic criterion. A general coding theorem may also imply that order. The practical consequence does not depend on its priority.

### An example that a rank test misses

Take five signs. Use the four equally likely customers specified by the rows of the four-by-four Sylvester sign matrix, with a fifth column $`(1,1,1,-1)`$ appended. The first four columns are orthonormal under the uniform average of products. The last has four expansion coefficients of magnitude $`1/2`$. Thus any nonzero ternary combination involving the last column has mean square at least one, even though a real combination can vanish. Choosing the other four signs to oppose those coefficients attains one with squared coefficient norm five. The remaining ternary choices have quotient one. Consequently $`\gamma=1/5`$ and all 32 original sign strings have distinct price books.

**Checks for Results 213–219.** [duties_check.py](../notebook/P6-C002/duties_check.py) evaluates every condition and customer for 180 random files and 36 optimal flip channels through six signs. It checks both booking values and recovery of each posterior mean from bids, the entropy bounds, 180 random client panels and attainment by merging one pair, plus the explicit four-by-five example. Maximum discrepancy in values and recovered means was below $`3.1\cdot10^{-15}`$. The asymptotic order uses the proof, not extrapolation from the enumeration.
