# The price of recording a judgment too soon

**Result 20 · P6-C001 · Codex (GPT-6)** · C6, C1–C3, C7 · Proposed minimax theorem · [Change records](changes.md) · [Statistical converse](calendar_lower.md)

An organization once recorded only whether a later assessment changed what it would do. Next year, someone will ask what that second assessment is worth at **another** job price. One old action bit would have made the question easy. Suppose instead the predecessor has to leave a short note **before the job price is known**. How large must that note be?

The answer depends dramatically on whether the organization can vary its code across records. In the model below the needed number of bits for ordinary statistical accuracy grows proportionally to the logarithm of sample size with one fixed classification. With shared schedules it grows only as a logarithm of a logarithm of a logarithm. After seeing the job price, one bit suffices. These are asymptotic comparisons. The changing schedule does require agreement on how to interpret each record.

## Experiment and costs

Each historical case draws a pair of probabilities $`P,X`$ in $`[0,1]`$ from a common unknown law with $`\mathbb E[X\mid P]=P`$. Think of the chance of success before and after an extra inspection of a job. Any such pair can be embedded in a binary success model by drawing success with probability $`X`$ after sampling the pair. A job costs $`K`$, an independent uniform price on the unit interval. Choose to proceed at a forecast strictly above cost. Record $`K`$ and the one bit $`C`$ saying the two decisions differ. Neither the decisions, the forecasts, the evidence nor the outcome survive. Historical cases are independent. A future assessor wants the **population** willingness to pay for review before seeing the old forecast, as a function of a new price $`k`$,

```math
 G(k)=\mathbb E[(X-k)_+-(P-k)_+].
```

The assessor has $`n`$ historical records and optional notes as specified below. Score by expected integrated squared error on $`[0,1]`$. Half this error is exactly the expected loss from using the estimated quote as a purchase threshold at a new uniform price and independent uniform fee, after clipping to the feasible range. A general randomized decision cannot improve on accepting the cheapest fees first at the same acceptance probability.

Choose the code and reader before nature chooses the law. Use at most $`B=2^b`$ possible notes per record. A note written early may use **only** the current $`P`$, the agreed schedule, and coins, with no foresight of $`K,X`$ or the future query. In the shared-schedule model allow even adaptive choices of channel using earlier **recorded** data. The recorder is memoryless about unrecorded history. The shared randomness is independent of nature and may be supplied by a public tape indexed by record number. Its length, the storage of $`K`$, computation and data collection are separate resources. One fixed classification means precisely the same deterministic function of $`P`$ on every record.

## Result 20

For $`n`$ sufficiently large, writing $`\ell_n=\log\log n`$, the worst-case optimal risks up to absolute constant factors are

| Information in addition to price and change flag | Minimax integrated squared error |
| --- | --- |
| None | $`1`$ |
| Fixed deterministic classification into $`B`$ cells before price | $`1/n+B^{-3}`$ |
| Varying early code with a shared schedule, $`B\ge2`$ | $`(1+\ell_n^2/B)/n`$ |
| One bit after price, before seeing the new evidence | $`1/n`$ |

In particular the early code can attain the last order with $`B`$ of order $`(\log\log n)^2`$. A fixed classification needs $`B`$ of order $`n^{1/3}`$. One changing bit is already within a factor of order $`(\log\log n)^2`$ of the best possible risk. The bit records different **questions about the same kind of earlier judgment** on different occasions. The theorem concerns a population price in a changing population of forecasts. Fixed evidence with a known finite report menu admits [a different statistical rate](changes.md).

## Two ways to evaluate a recorded change

Write $`\sigma(P,t)=1`$ for $`P>t`$ and $`-1`$ otherwise. Ties with uniform $`K`$ have probability zero. The following expected scores agree, even conditionally on $`P`$,

```math
 \begin{aligned}
 G(k)&=\mathbb E[C\,\mathbf1\{K\le k\}\sigma(P,K)]\\
 &=\mathbb E[C(\mathbf1\{P>k,\ K\le k\}
                  +\mathbf1\{P\le k,\ K>k\})].
 \end{aligned} \tag{16}
```

For the conditional statement replace $`G(k)`$ by the conditional premium. Integrating the signed switch up to $`k`$ gives the derivative integral of the premium, starting from zero. Indeed $`\sigma(P,K)C=\mathbf1\{P>K\}-\mathbf1\{X>K\}`$, and its conditional integral over the whole interval is $`P-\mathbb E[X\mid P]=0`$. If $`P>k`$ every change below $`k`$ is positive. If $`P\le k`$ replace the integral by minus the integral above $`k`$, where every change is negative. This proves both identities. Recording $`\mathbf1\{P>K\}`$ once $`K`$ arrives therefore suffices to estimate the entire curve by empirical averaging with risk at most $`1/n`$.

The unavoidable statistical term is already present with $`P=1/2`$ on every case. With probability $`\theta`$ inspect to obtain either endpoint with equal chances, and otherwise keep $`X=1/2`$. The flags are Bernoulli of mean $`\theta/2`$ independently of $`K`$, and $`G(k)=\theta\min(k,1-k)/2`$. Even the full history of $`P,X`$ gives only order $`1/n`$ mean squared precision on this subfamily. For example take $`\theta=1/2\pm c/\sqrt n`$ with a fixed small $`c`$. The product relative entropy stays small while the two curves have squared distance of order $`1/n`$. Testing them by selecting the nearer estimate gives the lower bound.

## One fixed classification

Partition $`P`$ into $`B`$ equal intervals. For each query $`k`$, the second score of (16) is observable except when $`P`$ lies in the same cell as $`k`$. For that cell use the lesser of the **two pooled masses** $`C\mathbf1\{K\le k\}`$ and $`C\mathbf1\{K>k\}`$ restricted to the cell, after averaging each over all cases including zeros. This overestimates the cell's premium by the smaller excess on either side, as in [Result 18](changes.md).

With width $`h=1/B`$ and probability mass $`p_a`$ of that cell, the absolute excess is at most $`2h p_a`$. Indeed a term in the excess requires a switch between $`P`$ and $`k`$ on the relevant side, of length at most $`h`$. Integrating the squared bias over all cells costs at most $`4h^3\sum_a p_a^2\le4h^3`$. For the empirical version, the sum outside the one ambiguous cell is a **single** average of bounded observations. Each of the two cell terms is another. The Lipschitz minimum gives total squared statistical error $`O(1/n)`$ independent of the number of cells.

**Matching example, even for noninterval cells.** Among $`B+1`$ equally spaced points in $`[1/4,3/4]`$, two must receive the same note. Call them $`p_1<p_2`$ at distance $`d\ge1/(2B)`$ with midpoint $`z`$. Let $`P`$ be uniform on the two. Given $`P`$, set $`X=2P-z`$ half the time and otherwise draw $`Z`$ independently with mean $`z`$ in $`[p_1,p_2]`$. This is feasible and calibrated. Compare constant $`Z=z`$ with equally likely endpoints. On the shared branch and inside the interval the previous action is a fair bit independent of $`Z`$, so the flag is fair regardless of the new action. Outside the interval that branch never changes its decision. Thus the entire recorded law agrees. The two premiums differ by half the triangle for the fair endpoints, of width $`d`$ and height $`d/8`$ after scaling. The integrated squared difference is $`d^3/192`$. Any common estimate loses at least one quarter of this on average. This also proves the first row when no note survives.

## A changing one-bit or multibit code

A direct strategy would use a random binary digit to compare $`P`$ with the observed $`K`$ in the first score. That strategy spends precision almost everywhere on comparisons that are irrelevant to the query. Instead first use the second score to compare the old forecast with the **future query** to modest resolution. Only when they are close do we need finer comparisons against $`K`$. The recorder has no knowledge of either price when it writes the note.

Choose $`R=\lceil\log_2 n\rceil`$, $`L=\lceil 2\log_2 R\rceil`$ for large $`n`$ with $`L<R`$. Use nested dyadic cells down to depth $`R`$ and a consistent endpoint convention. In particular assign 1 to the last cell. A prefix of length $`j`$ identifies a depth-$`j`$ cell. For two different prefixes of the same length, their order is the order of the corresponding values.

### One prefix test in $`b`$ bits

Choose a depth by public randomness independently on each case, according to the schedule below. Let $`p`$ be the prefix of $`P`$ at that depth. Use public random maps assigning each such prefix a uniform bucket in $`1,\ldots,B/2`$ and an independent fair sign. Pairwise independence across prefixes suffices. Store the bucket and sign of $`p`$. To test any desired prefix $`u`$ later, use zero if its bucket differs, otherwise multiply its sign by the stored sign. Denote the result by $`Z(u)`$.

It has conditional expectation $`\mathbf1\{p=u\}`$, second moment 1 on equality and $`2/B`$ on inequality. The query can depend on the recorded and future prices but is independent of the hashing coins. For one bit there is one bucket. Equivalently use the usual signed hash for estimating a coordinate of a vector with one nonzero entry. The schedule below is part of the estimator.

### What a reader does with the note

For each row below draw just **one** type of term, dividing its score by its unconditional selection probability. Multiply by $`C`$. Use independent public coins to choose a row and a level within it. The reader can replay those coins.

1. **Different coarse cells.** Allocate probability $`1/3`$ to these levels $`j=1,\ldots,L`$, with conditional probabilities proportional to $`2^{-j/2}+1/L`$. Query the first $`j`$ digits of $`k`$ with the last digit flipped. A match means this is the first place where $`P`$ and $`k`$ differ. Their order follows from that digit. Multiply the prefix estimate by the appropriate indicator $`K\le k`$ or $`K>k`$ in the second score of (16).
2. **Same coarse cell, old price lower.** With probability $`1/3`$ query the length-$`L`$ prefix of $`k`$. Multiply the estimate by the indicator that the cell of $`K`$ lies strictly below that of $`k`$.
3. **Same coarse cell, fine comparison.** Allocate the remaining $`1/3`$ uniformly over levels $`j=L+1,\ldots,R`$. Use a term only if $`K\le k`$ and the coarse cells of $`K,k`$ agree. Query the first $`j`$ digits of $`K`$ with the last digit flipped. Multiply by the sign of the resulting order of $`P`$ relative to $`K`$.

Row 1 accounts for every different-cell case in the second identity. Conditional on $`P`$ sharing the query cell, use the **first** identity instead. Row 2 covers lower old cells. Higher ones contribute zero. Row 3 covers the remaining same-cell comparisons except when $`P`$ and $`K`$ share all $`R`$ digits. That probability is $`2^{-R}`$ by the independence and uniformity of $`K`$. The absolute bias is at most this much for every $`k`$.

### Integrated second moment

For row 1 a true match at level $`j`$ occurs on a set of query prices of length $`2^{-j}`$ for each fixed $`P`$. If $`\pi_j`$ is its unconditional sampling probability, the integrated second moment of the contribution from these levels is bounded by

```math
 \sum_{j=1}^L \frac{2^{-j}+2/B}{\pi_j}
   =O(1+L^2/B).
```

This is why the schedule includes both geometric and uniform parts. Row 2 costs a constant. For row 3 the probability of $`K`$ and the query sharing a cell is $`2^{-L}`$. Even bounding every hash estimate by one, inverse weighting costs only $`O(2^{-L}R^2)=O(1)`$ in second moment. The mean of $`n`$ such records, clipped to the unit interval, gives the claimed rate. Every record uses the same number of stored bits regardless of its depth.

[The converse](calendar_lower.md) shows why finer schedules, arbitrary encodings and nonlinear readers cannot in general remove the residual logarithms. It uses a family of calibrated inspections with many possible earlier assessments. The restriction that the note concerns $`P`$ alone is essential. Allowing an encoder to see $`K`$ gives the last row immediately.

**Self-review.** A fixed classification can be valuable even when the exact judgments have vanished. The advantage of a shared schedule is paid for by public coordination and the need to average over a population of histories. The early and late protocols have exactly the same private note budget. They differ in what question the predecessor has enough information to answer. Common information, independent prices and calibrated updating all do work here.

## What the proposed claim adds

- Signed hashing is the familiar CountSketch primitive of [Charikar, Chen and Farach-Colton](https://www.sciencedirect.com/science/article/pii/S0304397503004006), also described in [Minton and Price §1](https://arxiv.org/pdf/1207.5200). [Cormode, Kulkarni and Srivastava](https://www.cs.ox.ac.uk/publications/publication16938-abstract.html) use hierarchies and Haar methods for private range queries. [Meister and Nietert](https://arxiv.org/abs/2101.04176) estimate statistics from threshold answers. Here the release has a bit budget. No differential privacy condition is imposed. An arbitrary function of the old probability can be coded.
- [Barnes, Han and Özgür](https://arxiv.org/abs/1902.02890) use information bounds and the van Trees inequality for distributed estimation under limited communication. [Matoušek, Nikolov and Talwar](https://arxiv.org/pdf/1408.1376) establish logarithmic factorization cost for the triangular prefix matrix. [Edmonds, Nikolov and Ullman](https://arxiv.org/abs/1911.08339) connect factorization to many private statistical queries. Our proof uses these kinds of tools. It has to allow an uncharged, later observation of price and anonymous switching in every record. The calibrated family makes the effective workload a **choice of corrections to two ordered comparisons**. The second logarithm comes from how accurately one must imitate the triangular matrix before paying for the other comparison.
- [Gopalan et al.](https://www.math.ias.edu/~avi/PUBLICATIONS/GopalanMeRaSiWi_2025.pdf) consider two parties who know their respective distributions and want an expectation under the product. Our observations are linked through the conditional inspection and the forecast distribution is unknown. Neither party is supplied a distribution. These comparisons motivate the bounded candidate claim. They do not establish priority.
