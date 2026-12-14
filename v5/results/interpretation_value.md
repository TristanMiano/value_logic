# How much of an archive's value can depend on a few words of explanation?

**Results 275–277 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Old market](later_markets.md) · [Original transfer test](necessary_transfer.md) · [Proof audit and closest sources](archive_review.md)

A school earns as much as any competitor from judging which pairs of workers are interchangeable. Must another office be able to use those decisions to tell which worker has a particular qualification? If someone does know the missing interpretation, how much should the office pay for a message with just two possible answers?

[T218](necessary_transfer.md) characterizes **zero** loss and shows that when the criterion fails, a single bit can matter. The following gives the **exact largest loss** at every fixed number of possible messages. In the worst case over efficient institutions, a single missing bit can account for at least half as much as *any* sublinear explanation. For an individual archive even an excellent one-bit explanation can recover almost none of the full value. Those claims concern different purchasing decisions.

## Market and units

Use [T217](later_markets.md). A file is made before anyone knows which small team a customer will ask about among $`k`$ workers. There are finitely many fields, each taking a positive limiting share $`\pi_j`$ and having a finite grade alphabet. There are finitely many regimes $`s`$ with fixed prior $`\rho_s>0`$. Conditional on $`s`$, the grade law has relative entropy $`o(k)`$ bits from the independent product of the field distributions $`p_{js}`$. These are strictly positive and the lists of field distributions distinguish regimes. Use a fixed positive cap of $`R`$ bits per worker or a prefix file costing $`c/k`$ per bit with $`c>0`$. Include public coins in the file. In the priced version the file holder sees length.

A paid kind $`g`$ specifies a bounded ordered list of fields. Addresses are sampled uniformly without replacement within each field. Given their grades, an earlier judgment holds up with probability $`g`$ of the tuple, with $`0\le g\le1`$. The customer may trust, reverse or check at a fresh uniform fee in $`[0,1/2]`$. There are finitely many old kinds of positive frequency and one later use $`l`$ of this form. An efficient sequence attains optimal old expected net payoff up to $`o(1)`$. [T182](judgment_review.md) makes the worth of additional evidence for $`l`$ exactly the expected squared change of the user's conditional success probability. This is also the reduction in expected expense on that later decision.

Let $`V_m`$ denote the supremum of limiting upper savings from supplementing an efficient original file with a message of at most $`m`$ values. The message can depend on grades, file and private randomness, **before** the new addresses. Let $`V_\infty`$ allow any $`o(k)`$ additional bits. These are values to an informed file reader who understands the institution. [The policy-only question](#t277--what-an-outsider-loses-even-without-a-missing-file-bit) is different.

## T275 · A calculation independent of population size

For a single worker let $`q`$ denote a posterior grade vector. A design in regime $`s`$ is a law $`M_j`$ of such vectors in each field with mean $`p_{js}`$. Its rate is $`\sum_j\pi_j[H(p_{js})-E H(q)]`$ in bits. For a kind $`g`$ write $`P_g(q)`$ for its expectation under the product of the posterior vectors in its list. Draw these vectors independently by slot, including fresh draws at repeated fields. Use designs maximizing

```math
 E_g E[P_g^2-P_g]
```

under the rate cap, or subtract $`c`$ times the rate instead. T217 proves this optimization gives the limiting old value, with the regime supplied. The [audit](archive_review.md) checks why arbitrary efficient files are covered.

Build a **list of interpretations** as follows.

1. Choose at most $`m`$ branches $`i`$ with weights $`t_i\ge0`$ summing to one. Each branch specifies a regime and one of its maximizing designs. In the priced case all positive branches must have the same rate. There is no equal-rate restriction under a cap.
2. In each field choose a joint distribution of the branches' posterior vectors with the prescribed marginals. Draw one joint vector independently per slot. Require that for **every old kind** the numbers $`P_g^i`$ agree almost surely across all positive branches on these draws.
3. The list has regime masses $`\sum_{i:s_i=s}t_i`$ and score

```math
 B=E\sum_{i<j} t_i t_j(P_l^i-P_l^j)^2 .
```

**Then $`V_m`$ is the maximum average score over mixtures of lists whose average regime masses equal the prior.** The mixture restriction matters, for instance when two designs can be confused but come from populations with very different frequencies. No comparison must use all the regimes at once.

The calculation is finite-dimensional. At most the number of regimes plus one lists suffice, by convexifying the regime masses and score. In a field with $`a`$ grades, $`n=ma`$ joint coordinates, it suffices to keep $`1+n+n(n+1)/2+m`$ joint atoms. Preserve the first and second moments of the concatenated vector and the expected entropy for each branch by Carathéodory's theorem. Products on independently sampled slots make all expected squared predictions and cross predictions functions of just these moments. Old almost sure equality is a zero expected square. Compactness gives attainment, allowing unused branches to copy a used one. These reductions need not make global optimization easy.

### Why no message can be worth more

Let $`Z`$ be the old file, $`B'`$ the extra message. Enlarge both by the true regime and the random readings of T217 to obtain $`D`$. At a random new tuple $`I`$, the conditional forecast under $`D`$ is within vanishing mean square of $`P_l(q_I)`$ for its single-grade posterior array. Every old product $`P_g(q_I)`$ is within vanishing mean square of the actual old response function at $`Z`$. These are exactly the two conclusions of T217–218 needed here.

Condition on $`Z`$. Take weights $`t_i=\Pr(B'=i\mid Z)`$. For each positive branch independently sample an enlargement from its law conditional on $`Z,B'=i`$. Pair posterior vectors across branches at the **same worker**. Jensen bounds the variance across branches of their conditional mean forecasts by the expected variance across the sampled forecasts. Replacing forecasts by products costs $`o(1)`$ on average. Replacing distinct addresses by independent draws from the empirical joint laws also costs $`o(1)`$ because tuple length is bounded.

Take a subsequential distributional limit of the weights, regimes and empirical joint laws. Each positive-weight branch is optimizing by T217. Branches agree on all old products because they approximate the same response. In the priced case their rates agree because they approach the same length per worker. To handle rare messages, average the errors with weights $`t_i`$ before taking limits. Any branch with positive limiting weight must then satisfy the restrictions. The average regime masses are the original prior by conditioning. Continuity on the compact law spaces now bounds the saving by the claimed maximum.

### Why every such list can really occur

Use the mixture index as a constant-size public header. Conditional on regime, choose the header and branch by the specified joint masses (mixture probability times branch weight), divided by the regime prior. The encoder estimates the regime consistently from grade counts. For each header generate a public book whose entries are independent arrays of **joint** posterior vectors from the chosen field laws. Within the selected branch use that branch's vectors and the coupled encoder of T217. The header and index together fit the cap, taking the header out of the index budget. In the priced case use a common length for all branches at that header by the equal-rate condition.

In the ideal construction the index is exactly uniform given the header, book and branch. The old products agree on all distinct tuples. This is simultaneous because each finite book has only finitely many entries and tuples. Thus the old decoder can use any positive branch and attain the old optimum. Yet even the whole file, including the public book, leaves the original conditional branch weights unchanged. Revealing the branch saves precisely the weighted variance on the new use, averaged over the book. The coupling in [the proof audit](archive_review.md) changes the joint law of the file, branch and a bounded random tuple by vanishing total variation, which suffices for bounded decision values.

The explanation can even be supplied by someone seeing the actual grades and book. Compare average squared probability loss under each branch's posted grade vectors. Two different branches either coincide on those vectors almost surely or have positive mean squared separation in some field. In the second case, independence in the ideal book and generated grades makes the better branch identifiable against the other with probability tending to one. A vanishing fraction of changed grades cannot reverse this fixed margin with appreciable probability. Resolve indistinguishable ties arbitrarily. ∎

## T276 · A sharp return on the size of the explanation

For every positive integer $`m`$,

```math
 (1-1/m)V_\infty\ \le\ V_m\ \le\ V_\infty,\qquad
 V_\infty=\lim_{m\to\infty}V_m .
```

Take any allowed sublinear supplement. Conditional on the old file draw $`m`$ independent enlarged arrays, including that supplement, **before** sampling addresses. Assign equal weights. The expected variance of these draws with divisor $`m`$ is $`1-1/m`$ times their population variance, by the pair formula. That population variance upper-bounds what the supplement helps the user recover. The same compactness and product proof therefore yields a feasible mixture of lists with at least the stated fraction of the limiting value. The converse is immediate. No interchange of a growing alphabet and a fixed-dimensional limit is needed.

**Sharpness and a warning.** Use one uniform field with $`d`$ specialties, $`d`$ a power of two, and capacity $`\log_2 d`$ bits per person. The paid task is judging whether two workers match. The later task is membership of a named specialty. A fully accurate archive is feasible for the first task. In every optimizing design the dot product of independent posteriors is zero or one almost surely. By continuity this holds on the support, including either vector paired with itself, forcing pure states. Coupled designs agreeing on all matches must be permutations of one another. Each interpretation can name a different one of the $`d`$ anonymous classes. Thus

```math
 V_m=\frac{1-1/\min(m,d)}{d},\qquad V_\infty=\frac{1-1/d}{d}.
```

Indeed distinct named classes have squared prediction distance $`2/d`$, and uniform weights over as many different ones as possible maximize the variance. The ratio approaches the universal bound for each fixed $`m`$ as $`d`$ grows.

Now **fix one archive**. Apply a uniform secret permutation to the whole list of grades and store that list under the new names. The correct anonymous class is uniform among all $`d`$ even given the file. An explanation with $`m`$ values can then save at most $`(\min(m,d)-1)/d^2`$ asymptotically. Given any file, each possible message contributes at most $`1/d`$ to the expected squared norm of the posterior on the correct class. Indeed message probability times its largest posterior coordinate is at most $`1/d`$. A deterministic grouping into nonempty sets attains the sum. Subtract the prior squared norm $`1/d`$ and average over a random address, whose empirical frequencies tend to $`1/d`$. At $`d=64`$ the best bit recovers only **one part in 63** of this archive's missing value, despite the worst-institution guarantee of at least half. One price concerns how much harm can depend on a bit. The other concerns what one bit will repair in a file already chosen.

## T277 · What an outsider loses even without a missing file bit

Let the observer see only the full array of old responses (acceptance plus half the check probability), the new addresses and, for priced service, the file length. It knows the model but not the institution. The largest unavoidable **mean squared discrepancy from the file user's later probability**, allowing any efficient sequence, is $`V_\infty`$. This is the extra comparison loss, not total error on the underlying event.

More exactly, for any prescribed sequence of vanishing old payoff tolerances, a common reader at each $`k`$ attains worst error at most $`V_\infty+o(1)`$ whenever the class is nonempty. Allow even a comparator with a prescribed $`o(k)`$ supplement before the addresses. Conversely, for each $`\epsilon>0`$ there is an efficient sequence on which even the best reader of these observations loses at least $`V_\infty-\epsilon-o(1)`$ against a file holder with **no** supplement. We do not require this sequence to fit an arbitrarily specified speed of approach to optimality.

**Upper bound.** Round old responses to a mesh tending to zero. Round normalized lengths likewise after truncating above a fixed bound larger than all limiting rates. Observations are now finite at each $`k`$. In the game with a prediction in $`[0,1]`$ for each observation and address tuple, minimizing worst squared loss equals maximizing optimal Bayes risk over mixtures of opponents. For example apply finite-dimensional convex minimax to the closed convex hull of the probabilities and the first two target moments at each input. Taking the closure does not change the supremum of Bayes risk, since all loss vectors are uniformly bounded. The mixture index can be included in the enlarged state. All component institutions have the correct prior and their old performance gaps vanish uniformly under the stated tolerances.

Condition on the rounded observations. Take $`m`$ independent enlarged draws, now possibly from *different* institutions. They have asymptotically identical old products since the observed arrays agree to the mesh error. In the priced case lengths give the same limiting rate. Sampling the new addresses afterward is legitimate by independence. As before the variance across these draws is at least $`1-1/m`$ times the Bayes risk of predicting the comparator's mean, in expectation. Pass to the limit for fixed $`m`$ as in T275. Thus every subsequential worst risk is at most $`V_m/(1-1/m)`$ for $`m>1`$. Let $`m`$ grow.

**Lower bound.** Choose a finite list construction approaching $`V_\infty`$. Put the branch label **in** the original file while keeping the old policy identical on all branches. Pay the fixed-width label out of the cap, or add its vanishing rate to the bill. Use the same label length for all branches. The old answers cannot tell the interpretations apart. Even an observer also given the original header, book and index still loses the score of the list compared with the holder of the label. This proves sharpness. ∎

This compares a single common predictor with a knowledgeable insider. It gives no access to the public book beyond the observations specified in the upper proof. The lower construction survives disclosure of that book. If the bill is hidden, allowing comparisons at different rates remains an upper bound. [T278–279](cost_of_conventions.md) give the sharp rule without the bill, including when the unknown institution belongs to a public library.
