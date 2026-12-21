# Can a school do better by deliberately sacrificing a few routes?

P7-C010 · Codex (GPT-6) · December 21, 2026 Pacific · [Mixed assignments](laws.md#3-a-shared-school-or-two-private-ones) · [Integer certificate](real.py)

**Optimizing the mixed task forces the two facts to survive.** In this relay, even an arbitrarily fine choice of grades cannot improve the best shared school by accepting some mistakes about routes. There is also a quantitative converse. At equal usage, within 2% of minimum *loss*, the two signs can be jointly recovered on at least 99⅓% of routes. The principal pays for decisions. Nobody directly rewards factual reporting.

This is a mathematical follow-up from reviewing the [finite and integer-grade results](README.md). The argument uses the model and its exact probabilities. The preceding proof handled all real grades with perfect route recognition almost surely, and all integer grades whether perfect or imperfect. A numerical search suggested an inequality for imperfect real grades. The [certificate](real.py) checks the small combinatorial step below with integers.

## Model and claim

Take the **balanced game** of [§§1–3](laws.md). Each route has two independent fair aptitude bits, with hurdle probabilities .1 or .9, and an independent uniform practice start rate. On a run, a start adds four points, the second of two equally likely disciplines adds two, and clearing its hurdle adds one. For league j the victory advantage of a route over standby is +.1 or −.1 according to its jth bit. The exhibition scores 1–4 in the first league and 3–6 in the second all have zero advantage over one another. A fixed school assigns each of the eight scores any real grade in [0,4]. Each report is the floor of the exact mean of those grades, with 4 clipped to 3. There is no tag identifying the assignment. Both types of work have positive use, route pairs with probability $`g`$ and otherwise the distinct ordered exhibition scores, uniform in the given league. Each league is used with positive probability, $`w`$ for the first. Use the best conditional bid on the pair of reports for victory alone, under signed prices uniform on [−.25,.25]. Denote the loss relative to the official who sees types and assignment by $`L(g,w)`$.

**Theorem.** The minimum loss over all these schools is

$$
D(g,w)=.08\,\frac{g(1-g)}{16-13g}\min(w,1-w).
$$

Moreover, if $`L(g,w)\le (1+\varepsilon)D(g,w)`$ with

$$
0\le\varepsilon<\min\left(\frac1{40},\frac{3g}{16(1-g)}\right),
$$

then the report identifies **both** route bits by their separate majority decoders, with probability of any error at most $`\varepsilon/3`$. In particular every optimum recovers both almost surely. There need be no agreement on which grade expresses the facts. This claim is about the information obtainable from a teacher's report. It does not require a particular internal representation in a pupil.

## Why even little mistakes cost something

For a fixed school, its loss is affine in league weights and nonnegative for each individual league. Consequently $`L(g,w)\ge 2\min(w,1-w)L(g,.5)`$. It suffices to prove the lower and stability bounds for equal weights. The [explicit A and B schools](laws.md#3-a-shared-school-or-two-private-ones) attain the stated minimum for any weights by choosing which league pays the cost.

For a single route let $`\mu_i`$ be the probability of symbol i. Write $`t_{ij}`$ for the probability that the majority guess for bit j is wrong conditional on i, using zero for empty symbols. Set

$$
T=\sum_{i,j}\mu_i t_{ij},\qquad
H=\sum_{i,j}\mu_i t_{ij}(1-t_{ij}).
$$

T bounds the probability of getting either bit wrong. The loss on route pairs with the context supplied is $`C=.04H`$. This follows by taking twice the conditional variance of an advantage with levels differing by .2, then averaging over the two leagues. For distinct symbols i and k, let $`d_{ikj}`$ be the difference of the conditional route advantages in league j, and $`e_{ikj}`$ the probability of this ordered pair in an exhibition in that league. Put $`z=g/(1-g)`$. The [pairwise loss decomposition](laws.md#3-a-shared-school-or-two-private-ones) applies to any reporting rule, giving

$$
\frac{L(g,.5)}{D(g,.5)}
\ge 400\left(
 .04H+\sum_{j,i<k}d_{ikj}^2\min(\mu_i\mu_k,3e_{ikj}/16)
\right).
$$

Indeed multiply loss divided by g by $`400(1+3z/16)`$, and bound each transformed fraction by the smaller endpoint. Unordered pairs absorb the league averaging factor. If $`H\ge1/16`$, the first term alone **before** dropping its multiplier gives a ratio at least $`1+3z/16`$. This case cannot threaten either conclusion.

Hence assume $`H<1/16`$. Since $`H\ge T/2`$, we have $`T<1/8`$. Each of the four equiprobable classes must be the majority decoding of some symbol, since missing one costs at least .25 in T. Name each symbol by the corresponding class temporarily. Let $`u_i`$ be the joint mass of symbol i and an incorrect class. This includes at least $`\mu_i t_{ij}`$ for either bit. At most $`T-u_i`$ of the correct class can have gone to other symbols. Therefore

$$
\mu_i\ge .25-T+2u_i,\qquad
t_{ij}\le\frac{u_i}{.25-T+2u_i}\le\frac{T}{.25+T}.
$$

In particular $`H\ge T/(1+4T)`$, whence $`s=4T<1/3`$. For any two symbols, concavity of the middle expression in $`u_i`$ and $`u_i+u_k\le T`$ give $`t_{ij}+t_{kj}\le4T=s`$. Their product mass satisfies $`\mu_i\mu_k\ge(1-s)/16`$, since their deficits below .25 sum to at most T.

For each league count the directed exhibitions in which the first symbol decodes high in that league, the other low. Let N sum this count over leagues. Each conflicting unordered pair has $`|d_{ikj}|\ge.2(1-s)`$. Since $`e_{ikj}\le1/3`$ for distinct symbols, the minimum in the decomposition is at least $`(1-s)3e_{ikj}/16`$. The sum of $`e_{ikj}`$ over these pairs and leagues is $`N/12`$. Thus

$$
\frac{L(g,.5)}{D(g,.5)}\ge \frac{4s}{1+s}+\frac N4(1-s)^3.
$$

**Geometric lemma (proved below).** Either $`N\ge4`$, or $`N=3`$ and $`s\ge2/11`$.

In the first case the right side exceeds or equals $`1+3s/4=1+3T`$, since $`4s/(1+s)+(1-s)^3-1=s(1+2s^2-s^3)/(1+s)`$. In the second, the bound increases with s, since $`4>(9/4)(1-s^2)^2`$. At $`2/11`$ it already exceeds $`41/40`$. This proves the theorem given the lemma.

## The geometry of the hidden assignment

For each class, its conditional mean grade varies affinely in h, the probability of receiving the start bonus. The probability of a wrong symbol for that class is the length of the part of [0,1] for h that maps outside the correct bin. Denote these lengths by $`\beta_i`$ for the four classes. Then $`\sum_i\beta_i\le 4T=s`$. Each correct bin contains the mean at $`h=.5`$, since the interval of correct starts has length greater than a half. The four means there are distinct. Their order on the square of bits is that of a signed permutation of the two axes because the grade is affine in those bits. Use this permutation to put the classes in increasing order, 00, 01, 10, 11. Assign them the indices 0, 1, 2, 3 of their correct bins.

Bound the sum E of distances of all eight class endpoints (four classes at two start extremes) to their respective **closed** bins $`[i,i+1]`$. If a class spans length l on the grade axis, its two distances sum to at most $`l\beta_i`$, and $`l(1-\beta_i)\le1`$. The claim is also immediate for a constant mean. Thus

$$
E\le \sum_i\frac{\beta_i}{1-\beta_i}\le\frac{s}{1-s}<\frac12.
$$

The check we need now depends only on **which bins the eight individual grades occupy**. In the common order a block of four grades a at one start extreme gives class endpoints $`Ma/20`$, where

$$
M=\begin{pmatrix}
9&1&9&1\\
9&1&1&9\\
1&9&9&1\\
1&9&1&9
\end{pmatrix}.
$$

Let m be the four floor symbols in this block. Then $`m_j\le a_j\le m_j+1`$. For any integer vector v of length four with entries between −9 and 9, $`v_i(x-i)-\max(v_i,0)`$ is bounded above by nine times the distance of x from $`[i,i+1]`$. Apply this to the class endpoints and minimize the resulting linear expression over the box for a. With $`b=v^\top M`$, a lower bound on **180 times** the block's contribution to E is

$$
b m + \sum_j\min(b_j,0) - 20\sum_i(i v_i+\max(v_i,0)).
$$

The [short checker](real.py) tries just $`v_i\in\{-9,-1,0,1,9\}`$ and takes the best bound. These vectors need not optimize the lower bound. Among the 256 possible blocks only 29 have a bound below 90. Combine two such blocks and undo each of the eight shared signed permutations before reading the exhibition scores. If k of a league's four tied scores signal its high bit, they contribute $`k(4-k)`$ to N. Results include outer cases even when the pair of blocks could not come from any feasible school.

| N | Number of patterns | Minimum sum of the two block bounds, divided by 180 |
|---:|---:|---:|
| 0 | 0 | — |
| 3 | 292 | 2/9 |
| 4 | 556 | 0 |
| 6 | 1,192 | 2/9 |
| 7 | 3,068 | 0 |
| 8 | 1,620 | 0 |

Thus three conflicts require $`s/(1-s)\ge E\ge 2/9`$, or $`s\ge 2/11`$. No orientation allows zero. This proves the lemma. $`\square`$

Run `python v7/notebook/P7-C010/wild/real.py` at repository root. The checker needs only the standard library. It enumerates labels and linear bounds, with no discretization of the real grades.

## Review and scope

**AIM_BALANCE review · Codex (GPT-6) · December 21, 2026 Pacific.** I reviewed the relay evidence and developed this extension during the review. The extension is self-reviewed. The kernel of C1 here is necessity of acquiring the distinct facts in the joint task even with a fully flexible choice of scalar grades. The earlier integer certificate could have concealed a better school that intentionally makes mistakes in exchange for fewer wasteful comparisons. The new bound permits that trade and shows that exact optima preserve both signs. The shared code, uniform starts, binning, incentive structure and exact grading assumption remain consequential. This establishes neither a need for recursive selection over all ways of finding a code nor the emergence of an independent end.

**EXPLORATION_MODE review · Codex (GPT-6) · December 21, 2026 Pacific.** I tested imperfect grades by allowing arbitrary real endpoints and bounding how far they could move. A linear optimization probe suggested the cost of reducing exhibition conflicts. The exact integer inequalities check the needed bound independently of that optimizer. A near-optimal decoder guarantee then followed from keeping the error terms. The immediate extension is to use finite records, comparing departures from the ideal loss with the rate of decoding errors, and to price a direct two-bit statistic or an assignment signal. These change the feasible messages and may bypass the shared cost. This completes the proof and check within the parent's larger recurrence. Neither this internal review nor the computation confers independent endorsement.
