# What a one-bit key unlocks depends on who chose the lock

**Sharp cases for T244 · P5-C004 · Codex (GPT-6)** · [The value of missing context](context_price.md) · [Earlier low-rate comparison](one_category.md)

Suppose a school is paid only to say whether two randomly chosen people have the same qualification. Later someone wants to know whether a randomly chosen worker has a given characteristic of their qualification. One bit of context can be worth half of all the available improvement, or less than a thousandth, in the **same market**.

Take $`d=2^h`$ equally common grades, represented by binary strings of length $`h`$. Grades of different people are independent. Use a rate cap of $`h`$ bits per name. High capacity isolates the missing dictionary from the cost of mistakes in compression. Old questions ask equality, with the [option to check](judgment_review.md). For each new question draw a uniform nonzero binary mask and one uniform name. Ask for the dot product of grade and mask modulo two. Each mask divides the grades into two equal camps. On each question full knowledge saves $`1/4`$ against guessing from the prior.

## How valuable can a short note be?

Using the notation of [T244](context_price.md),

```math
        \Phi_m=\frac{d}{4(d-1)}
                     \left(1-\frac1{\min(m,d)}\right).
```

Full filing solves the old problem perfectly. Every optimizing individual experiment must give singleton grades. Otherwise, with a positive probability two independent posterior vectors would both put positive mass on the same two grades, leaving agreement uncertain. Coupled optimal experiments with identical equality predictions thus differ only by grade permutations. Indeed conditional on a fixed grade in one experiment, two independent repetitions must give the same grade in the other, and the uniform marginals make this map a permutation.

For two distinct grades the probability of different answers over masks is $`d/(2(d-1))`$ by counting. Variance is half the mean squared discrepancy of two independent draws. For a fixed name with $`m`$ possible meanings the probability of different grades is at most $`1-1/\min(m,d)`$ by Cauchy–Schwarz. This proves the upper bound. For equality, before filing add a common random offset modulo two to all grades, uniformly among $`\min(m,d)`$ distinct offsets. Send the changed grades, then reveal the offset in the note. The archive alone gives no clue to the offset and comparisons work perfectly. Every name attains the bound. Thus $`\Phi_\infty=1/4`$ and the ratio $`\Phi_2/\Phi_\infty`$ tends to one half as $`d`$ grows.

## What if the existing archive chose a different convention?

Instead file the grades after a common **uniformly random permutation** of all $`d`$ labels. An archivist could still recover the full quarter with a dictionary of at most $`\lceil\log_2(d!)\rceil`$ bits, a constant in the population limit. But the best $`m`$-message note for this archive, $`1\le m\le d`$, saves only

```math
                         \frac{m-1}{4(d-1)^2}+o(1).
```

Thus with 64 grades, even the best single bit saves only $`1/3969`$ of the available improvement. Old performance is identical. For comparison, the best one-bit design above recovers $`32/63`$ of it.

**Proof.** Conditional on the filed names, the reverse permutation is uniform. Represent it by the permutation matrix minus the matrix of all entries $`1/d`$, calling the result $`A`$. For any note $`Z`$ write $`P=E[A\mid Z,\text{file}]`$. The empirical distribution of filed labels tends to uniform. Replacing it by uniform changes the score by $`o(1)`$ uniformly in the note since predictions are bounded. The mean squared shift in the new probability given the note, averaged over filed labels and masks, is

```math
                           E\|P\|_F^2/(4(d-1)).
```

Indeed on each row use the $`d-1`$ nonconstant sign characters as orthogonal vectors of squared norm $`d`$. The row sum is zero. Dividing by four converts sign prediction to probability prediction.

On the subspace of matrices with all row and column sums zero the covariance of $`A`$ is $`1/(d-1)`$ times identity, conditional on the file. For any matrix $`T`$ in that space, the diagonal terms in $`E(\sum_i T_{i,\sigma(i)})^2`$ sum to $`\|T\|_F^2/d`$. The cross terms add $`\|T\|_F^2/(d(d-1))`$ by drawing two different columns and using the zero sums. On the orthogonal complement the covariance vanishes. Conditional expectation cannot increase it. The conditional means from $`m`$ messages span at most $`m-1`$ dimensions because their weighted sum vanishes. Taking traces proves the bound even for randomized messages chosen with knowledge of the whole archive.

For equality, partition the possible original labels of just **one** filed label into $`m`$ nonempty sets and report its set. If a set has size $`s`$, the posterior row is uniform on it, with centered squared norm $`1/s-1/d`$. Every other centered row equals minus that row divided by $`d-1`$. Averaging with probabilities $`s/d`$ gives exactly $`(m-1)/(d-1)`$ for the expected squared matrix norm, as required.

Both limits take population size first, with $`d`$ fixed. If a later customer could specify the name and mask before the archivist answered, one bit tailored to that customer would always suffice. The price difference concerns a common record meant for future users with different purposes.
