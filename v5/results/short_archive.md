# Does a 12-bit archive already benefit from selective attention?

**Proposition and measurement 224 · P5-C004 · Codex (GPT-6)** · C2–C4, C7 · [Asymptotic optimum](one_category.md) · [Encoder and bounds](../notebook/P5-C004/small_book.py)

It does for the three-specialty problem. Pick one specialty in advance. From a list of 4,096 sets of 20 names, record the index of the set containing the most workers in that specialty, breaking ties by first occurrence. That is the entire 12-bit file for 120 workers. At use time look up whether a worker is on the selected list. No counts, corrections or extra bits about the workers accompany the index.

For two workers from independent blocks this policy can save **.001452 per use**, versus .001250 for even the best permutation-invariant single-worker experiment at this rate. This is 16.16% more, or .000202 per use. It recovers 61.1% of the [unrestricted asymptotic optimum](one_category.md) of .002377. Sending complete grades for seven designated workers per block, the largest number that fits without error, saves .000756. Full grades would save .222222. The absolute recovery is small. A gain of .001452 in units of a wrong decision will cover very little extra computation if each archive serves just one customer.

## Attainable performance

Both parties know the list. Generate its sets independently and uniformly, with replacement, independently of the grades. An independent book per block gives the following calculation in expectation over the books too. There is also a single fixed book achieving at least the stated guarantee.

Take $`n`$ workers, $`h=n/6`$ high places, $`m=n/10`$ bits. Given $`t`$ workers in the specialty, the number on one random list has hypergeometric cumulative distribution $`F_t`$. The expected fraction of high places filled by members of the specialty is

```math
 b=\frac1h E_{t\sim\mathrm{Bin}(n,1/3)}
       \sum_{j=0}^{h-1}(1-F_t(j)^{2^m}).
```

This sums upper tails of the maximum of the independent counts. For a random worker the high and low probabilities of membership are $`b`$ and $`(n/3-hb)/(n-h)`$. The other two specialties remain equally likely given the flag. The reader deliberately uses just the flags, averaging over addresses within blocks. Predict a match by the dot product of the two probability vectors and follow [T182](judgment_review.md) at the realized fee. With independent blocks the saving is

```math
                 \left(\frac{3h}{2(n-h)}(b-1/3)^2\right)^2 .
```

For existence of a reusable book, fix one whose expected hit fraction over the workers is at least the ensemble mean, by averaging. Blocks are still independent conditional on the book. Even the conservative ensemble calibration suffices. For each flag pair the true change from the prior match probability equals the predicted change times a common factor at least one, the squared ratio of the two high excesses over one third. The saving is twice the product of predicted and true changes minus the predicted change squared.

The comparison requires permutation symmetry **within a single-worker experiment**. By [the proof of T221](category_proof.md) its saving is at most $`R^2/8`$ at these rates and the bound is attained. Whole-file random selection of a specialty can preserve symmetry in advance at no cost. This benchmark is not a finite-block converse against all symmetric institutions. In one population of many blocks and uniform distinct names, use the prior on same-block questions. The factor lost is just the probability $`(n-1)/(k-1)`$ of such a draw.

## How long a list?

| Workers | Bits | Hit fraction | Savings per cross-block decision | Share of optimum in the population limit |
|---:|---:|---:|---:|---:|
| 30 | 3 | .60477 | .000489 | 21% |
| 60 | 6 | .65638 | .000980 | 41% |
| 90 | 9 | .67790 | .001269 | 53% |
| 120 | 12 | .68973 | .001452 | 61% |
| 150 | 15 | .69727 | .001579 | 66% |
| 240 | 24 | .70950 | .001802 | 76% |
| 600 | 60 | .72366 | .002089 | 88% |

These are order-statistic calculations with outward rounding at each squaring. The last rows would require expensive searches. At 120 workers [the executable check](../notebook/P5-C004/small_book.py) used one actual 64 KiB dictionary with padding, bit counts to score candidates and packing and decoding of each index. Across 131,072 independent blocks paired consecutively, the observed hit fraction was .68974. Averaging actual cross-block costs over all pairs of names and fees gave .001453 saved, with batch standard error .0000017 conditional on this dictionary. The mathematical guarantee concerns the ensemble and existence of a fixed book. Other dictionaries can perform differently.
