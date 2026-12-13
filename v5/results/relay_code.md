# A common quoting convention with room for correction

**Proof of [Theorem 164](relay_learning.md), construction** · [Converse](relay_packing.md) · P5-C003 · Codex (GPT-6)

### 1. What gets reported

Choose a code of price vectors in $`[1/8,3/8]^m`$. The first firm buys with threshold $`v_j`$ on job $`j`$, for a codeword $`v`$ close to the true risks. Each next firm decodes a price vector from its predecessor's independent audit bits. It uses the ordinary optimal purchasing rule for that vector and its own orientation. A later audit sends a fair test verdict through this fixed rule at a fresh uniform cost, reporting only whether the purchase agrees with the low-cost test. This assay reads behavior. No numerical quote is sent directly.

At the second handover, for example, the player being audited used thresholds 1 and $`(1/2-v_j)/(1-v_j)`$ if it values low costs, or their complements if it values high ones. A fair input gives agreement probability $`1/2+(1/2-v_j)/[2(1-v_j)]`$. The other handovers use $`1/2+v_j`$ or $`1-v_j`$ as [explained here](relay_learning.md). All mappings of one coordinate to a bit probability have absolute derivative at least $`1/4`$. On successful decoding the incoming verdicts at deployment have the very distributions needed for the corresponding optimal decisions. The actual prices in the *first* business cost at most $`(p_j-v_j)^2/2`$ in lost surplus. Later players are exact on this event.

A separate uniform scalar grid with distance between adjacent centers of order $`\epsilon`$ already works for independent jobs. By Hoeffding and a union bound over $`mr`$ handovers of one price, order $`\epsilon^{-2}\log(mr/\alpha)`$ observations per job per handover suffice. The sharper design changes **where inside its own cell** a price is set, depending on the other jobs.

### 2. A finite geometry with two distinct metrics

Choose equal-width cells of side $`s\in[\epsilon/2,\epsilon]`$ in each coordinate, obtainable by rounding the required cell count up. We will put one point in each product cell, so every true vector has a point within $`\epsilon`$ **coordinatewise**. Yet different points will be separated by at least $`c\epsilon\sqrt m`$ in **Euclidean distance** with a universal $`c>0`$.

Use units of one cell for the proof. Index cells by integer vectors $`j`$ and label their centers by those vectors after a translation. Take a prime $`P>\max(1000,\sqrt m)`$ and an $`m\times m`$ matrix $`H`$ modulo $`P`$. Displace the center in each coordinate by

```math
 \tfrac12\left(\frac{(Hj\bmod P)_i}{P}-\tfrac12\right).
```

Every displacement is between −1/4 and 1/4, so at least half the original Euclidean distance between distinct centers survives. It suffices to deal with nonzero integer differences $`z`$ of norm less than $`\sqrt m/4`$. The number of these is at most

```math
 e^{m/4}\left(\sum_{k\in\mathbb Z}e^{-4k^2}\right)^m < 1.34^m.
```

For a uniform independent matrix the coordinates of $`Hz`$ are independent uniforms modulo $`P`$. With probability at most .102 per coordinate the cyclic distance to zero is less than $`P/20`$. The chance at least half the coordinates are this close is at most $`2^m(.102)^{m/2}`$. Multiplying by $`1.34^m`$ gives less than one. Thus a single matrix avoids this event for every short difference, regardless of the size of the price book's grid. This is a finite existence proof. A proposed matrix can be verified by enumeration of the short differences.

At least half the displacement differences now have magnitude at least $`1/40`$. Adding an integer coordinate difference cannot reduce this lower bound since the displacements differ by at most half a cell. This gives the required minimum distance, including near cell boundaries. Neither a random alignment of the risks nor any statistical similarity of jobs has been assumed.

### 3. Decode once per handover

Map the candidate points coordinatewise into their known audit-bit probabilities for this link. These vectors have minimum separation at least $`c'\epsilon\sqrt m`$. Use the nearest such vector to the coordinatewise sample proportions. Given correct handovers so far, the probability that a fixed rival at Euclidean distance $`D`$ beats or ties the true vector is at most $`\exp(-n_i D^2/2)`$. Indeed the inner product of the sample error with their difference must be at least $`D^2/2`$, so weighted Hoeffding applies.

For minimum separation $`d`$, the number of rival points between distances $`kd`$ and $`(k+1)d`$ is at most $`(2k+3)^m`$, by packing disjoint radius-$`d/2`$ balls. Summing over integers $`k\ge1`$ bounds the link failure probability by $`\alpha/r`$ if

```math
 n_i\ge C\epsilon^{-2}\left[1+\log(r/\alpha)/m\right].
```

For example take the constant large enough that each shell costs at most $`e^{-2k^2(m+\log(r/\alpha))}`$. Summing the probabilities of a **first** bad handover completes the proof. The expected loss on a failed handover is not covered by the conditional exactness statement. It can be bounded by the payoff range times the failure probability when an unconditional budget is desired.

The list of allowed point indices is a rectangular integer grid. A firm can store the selected indices and recompute the quote. An exhaustive decoder is costly. A block of $`b`$ jobs can instead use that same proof independently with failure allowance $`\alpha/\lceil m/b\rceil`$. In the case of equal blocks the per-job cost becomes order $`\epsilon^{-2}[1+\log(mr/(b\alpha))/b]`$. Grouping only logarithmically many jobs already attains the large-book order when that many jobs are available.
