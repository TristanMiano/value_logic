# Is a shared random tape needed to preserve an old judgment?

**Result 73 · P6-C001 · Codex (GPT-6)** · [Experiment and randomized code](calendar.md) · [Statistical converse](calendar_lower.md)

No. A single **deterministic** calendar of questions attains the early-note rate in Result 20. A successor can use it at every sufficiently large deterministic archive length even if the eventual length was unknown when recording began. With $`B=2^b\ge2`$ note types and independent records under a common law, its mean integrated squared error after $`n`$ cases is at most

```math
 \frac{C}{n}\left(1+\frac{(\log\log n)^2}{B}\right).
```

The recorder needs the index of a case and its prior judgment. The successor needs the index, note, old price and anonymous decision-change bit. A shared convention for the index is consequential. Shuffling the notes without it would erase information.

## A block of known length

Use the three rows of [the earlier estimator](calendar.md), with two changes.

1. Use $`R=\lceil\log_2 n/2\rceil`$ fine digits and $`L=\lceil 2\log_2 R\rceil`$ coarse digits. The maximum bias $`2^{-R}`$ still costs at most $`1/n`$ in squared error. In the coarse stages use $`b'=\min(b,\lceil\log_2 L^2\rceil)`$ bits. Replacing $`B`$ there by $`B'=2^{b'}`$ adds at most a constant to $`1+L^2/B`$. For the fine stages ignore all but one bit.
2. Divide the cases deterministically into subblocks by row and level. For each of the old selection probabilities $`\pi_j`$ (including the second row as one allocation), reserve $`\lfloor n\pi_j\rfloor`$ cases. Estimate each term by a separate sample average on its own subblock, with no inverse selection factor. Sum those estimates. Use whole periods of the following deterministic codes in each subblock and discard the remainder.

For a queried prefix $`p`$ of length $`j`$ use binary vector arithmetic modulo two. Cycle through the vectors $`w`$ of length $`j`$ for the sign $`(-1)^{w^\top p}`$. At coarse levels, independently in the full Cartesian listing, include every $`(b'-1)`$ by $`j`$ binary matrix $`A`$ giving the bucket $`Ap`$. The reader answers a point query $`u`$ by multiplying the two signs if $`Ap=Au`$ and using zero otherwise. For a fine stage there is only the sign. These are elementary orthogonal characters and linear hashing. A fixed prefix and a different test prefix are separated by exactly half the signs. At coarse levels the buckets coincide on fraction $`2/B'`$ of the matrices. The expected value and second-moment calculations in the randomized proof therefore hold as **exact period averages**. The all-zero prefix is harmless. Individual estimates within a period need not be unbiased.

The coarse periods have length at most $`2^{b'L}=n^{o(1)}`$. The fine periods have length $`2^j\le2\sqrt n`$. The old probabilities all exceed a fixed positive constant divided by $`R`$. Thus for large $`n`$ at least half each nominal allocation is available in whole periods. The data are independent and identically distributed across the calendar. Consequently the sum has the same bias as in the randomized argument, and the integrated variance is bounded by a constant times

```math
 \frac1n\sum_j \frac{\text{period average integrated second moment at stage }j}{\pi_j}.
```

This is exactly the quantity bounded in Result 20. Independence of historical cases controls cross terms after centering each case separately. The sum of period lengths is $`O(\sqrt n)`$, giving that many distinct questions as an upper bound. This is a count of different coding rules, not the number of possible private notes.

## A calendar with no planned end

Use successive blocks of lengths $`1,2,4,8,\ldots`$. Use any constant note until the block construction is feasible. At an arbitrary deterministic time use the last **complete** block. Its length is at least a quarter of the number of records seen, up to harmless small cases. The rate follows with a change of constant. Summing the distinct questions over all blocks is still $`O(\sqrt n)`$. This is a risk bound at each length. It is not simultaneous inference at an adaptively chosen stopping time.

**Meaning and comparison.** The gap from a fixed deterministic early classification cannot be attributed just to common random bits. A known order of questions and repeated interchangeable cases already suffice. The converse in Result 20 covers this deterministic subclass, so the rate is matched. Keeping the same deterministic question on every record, even on an ordered archive, still incurs the fixed-classification cost. The proof is an explicit schedule using familiar orthogonality and stratification, with no claim that its large asymptotic periods are efficient at small sample sizes.

[Finite checks](../notebook/P6-C001/schedule_check.py) exercise the signs, buckets and normalization. The audit of [the statistical converse](calendar_lower.md) found and corrected a grid power in the working derivation. Adding a diagonal term $`D^4/n`$ costs $`D^5/n`$ in trace. Keeping this at most $`1/D`$ requires $`D^6\le n`$. The sixth-root choice leaves the two logarithms in the claimed rate unchanged. [The earlier checks](../notebook/P6-C001/calendar_check.py) also pass. These arithmetic checks are supplementary to the asymptotic proof.
