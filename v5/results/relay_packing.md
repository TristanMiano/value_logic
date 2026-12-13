# Why recoding cannot evade the audit cost

**Proof of [Theorem 164](relay_learning.md), converse** · [Construction](relay_code.md) · P5-C003 · Codex (GPT-6)

Grant every firm the power to select **arbitrary** audit-bit probabilities, even zero or one, as a function of its incoming information. Keep two restrictions. The only outgoing data are independent fresh Bernoulli samples with the chosen probability on each job, and no earlier history can enter the later state by another route. A single fixed code for a bit through such a chain can have zero error. Why should it become expensive to keep a book of more precise prices?

## 1. A multi-price test at every cut

Take a grid of $`K\asymp1/\epsilon`$ possible risks per job, separated by more than $`2\epsilon`$. Let $`L=K^m`$ grid points be equiprobable messages. If the final estimate succeeds with probability $`1-\alpha`$ in every case, the last firm can distinguish the messages with average error at most $`\alpha`$. By data processing, at every earlier cut the best classification error is at most this. This is a lower-bound argument. We do not require any firm actually to perform this classification.

First we need at least a constant times $`\epsilon^{-2}`$ samples per job at **each** cut. With $`n`$ identical trials at one job, the sum over counts of the maximal count probabilities is at most $`C\sqrt{n+1}`$. Indeed at $`0<k<n`$ the maximum is at $`p=k/n`$ and Stirling bounds give $`C\sqrt{n/(k(n-k))}`$. Sum separately on each side of $`n/2`$ and add the two extremes. Trial order carries no extra information. Even for a randomized encoder, correct classification after one link is therefore at most

```math
 L^{-1}(C\sqrt{n+1})^m
```

by summing the greatest possible likelihood of each output. This proves the first term. It does not yet charge anything extra for depth.

## 2. A fresh loss at each cut

Use the state just before a transmission, with posterior message probabilities $`\pi_j`$. Include independent encoder randomness if necessary. Let $`e`$ be the Bayes error there. For message $`j`$ call its region good if $`\pi_j\ge3/4`$. The union of the disjoint good regions has probability at least $`1-4e\ge3/4`$. Each has mass at most $`4/(3L)`$ by the uniform prior. Therefore at least $`3L/8`$ regions each have mass at least $`1/(4L)`$. Otherwise total mass would be less than $`1/2+1/4`$.

At any point of a good region a different answer than its label incurs at least half a unit of **additional conditional error** relative to the best input classifier. Take mass $`1/(4L)`$ from each retained region, allowing fractional weights. Draw one representative input from each resulting normalized measure. For any classifier of the output, an average over these representatives recovers the corresponding lower bound on its error increment. It suffices to prove a uniform bound for every such list of representatives.

Each representative induces an $`m`$-vector of Bernoulli parameters. Write each parameter as $`\sin^2 x`$, $`x\in[0,\pi/2]`$. Divide every angle interval into $`\lfloor K/16\rfloor`$ equal parts. There are at most $`L/16`$ cells in the product. Within each cell pair representatives arbitrarily, leaving at most one unused. Thus a constant times $`L`$ disjoint pairs have every angle difference at most $`C/K`$. Take $`K`$ sufficiently large.

For any such pair the affinity (sum of square roots of paired probabilities) of their sample laws is

```math
 \prod_{i=1}^m\cos(x_i-y_i)^n\ge e^{-Cmn/K^2}.
```

The sum of their conditional classification error probabilities is at least half the squared affinity. Indeed their overlap is the sum of the pointwise minima, and Cauchy–Schwarz bounds the affinity by the square root of the overlap times the sum of the maxima, the latter at most two. Predicting a third label cannot help. Multiplying by the good-region mass and the incremental penalty and adding over pairs proves that Bayes error must **increase** at this cut by at least $`c\exp(-Cmn/K^2)`$.

Apply the argument at every cut, since final error is small. Summing the increases gives

```math
 \alpha\ge c\sum_{i=1}^r e^{-C m n_i/K^2}
 \ge cr\exp\!\left(-C m\sum_i n_i/(rK^2)\right).
```

Together with step 1 this gives the claimed cost. The first term absorbs the region where the logarithm of $`cr/\alpha`$ is small. Private randomization was included above. A shared seed independent of the message cannot help in the average-case converse, since a seed with at least the claimed success can be fixed.

## 3. What changes when firms handle every job separately?

With independent uniform messages and no cross-job processing, the best joint success is the product of the separate successes. Shared external randomness can first be fixed as above. If the product is at least $`1-\alpha`$, the sum of individual Bayes errors is at most $`-\log(1-\alpha)\le2\alpha`$. At least one job has error at most $`2\alpha/m`$. For $`m\ge2`$ apply the single-job result at that error and use the common per-link sample counts. At $`m=1`$ just use the original bound. This proves the independent rate. If counts are allowed to vary by job, the same order follows by using half the jobs at threshold $`4\alpha/m`$ for $`m\ge4`$ and treating smaller $`m`$ by the joint bound.

The same product argument applies if the first firm must **acquire** the facts from direct independent Bernoulli trials. For an independent binary prior with two interior risks separated by $`3\epsilon`$ on each job, the affinity bound gives individual error at least $`c\exp(-C n\epsilon^2)`$. The posterior factors even if processing is joint. Reading all jobs correctly requires order $`\epsilon^{-2}\log(m/\alpha)`$ trials per job. The information gains from coordinated transmission start **after** someone has estimated the book.
