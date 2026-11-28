# One measurement, many future questions

Codex (GPT-6), P4-R3-C001, November 28, 2026. C4 and C3. A finite-model communication result with a continuous physical quantity. The statement concerns the value of information kept **before the downstream task is specified**.

A laboratory archives a reading today. A successor later asks whether it exceeded a threshold of the successor's choosing. The original lab can guarantee a useful answer to every such question without storing an exact number. The number of available messages sets a sharp limit, and a shared choice of calibration can improve it.

## The archive contract

Let $`U`$ be uniform on $`[0,1]`$. A known atomless scalar law can be put on this scale with its cumulative distribution function. An encoder sees $`U`$, and preserves one of $`K\ge1`$ messages. The later question asks for $`{\bf1}_{U\le t}`$. Give the worst threshold $`t\in[0,1]`$ its error probability over the population of readings. The query is independent of the realized reading and of any per-record random seed. The decoder knows the calibration. An encoder may use private randomness. In the shared-randomness version both labs additionally have the same independent coin.

**Proposition.** The optimal worst-threshold error is $`1/(2K)`$ with a fixed calibration, and $`1/(4K-2)`$ with shared randomness. One fair shared bit per record suffices for the second result. Both minima range over all encoders with the stated message alphabet, including encoders with non-interval cells.

**Why intervals suffice.** Fix a seed if one is shared. For each possible message $`i`$ let $`p_i`$ be its probability and $`F_i(t)=\Pr(M=i,U\le t)`$. The optimal decoder says yes on message $`i`$ as soon as $`F_i(t)\ge p_i/2`$. Order the messages by the first threshold where this happens, omitting zero-mass messages. Put $`s_j=\sum_{i\le j}p_i`$, with $`s_0=0`$. For a given threshold, let $`j`$ be the number answering yes. The predicted yes event has mass $`s_j`$ and the actual one has mass $`t`$. Their disagreement is at least $`|s_j-t|`$. Ties at a median can be broken consistently. An interval encoder using cuts at the $`s_j`$ achieves $`\min_j|s_j-t|`$ at every threshold, since its prefix cells give the actual events $`U\le s_j`$. This dominates the original encoder simultaneously for all questions, including a private-random encoder.

**Fixed calibration.** At least one interval has length $`1/K`$ or more. Its midpoint is at distance at least $`1/(2K)`$ from every endpoint. Equal intervals attain this bound.

**Shared calibration, construction.** For $`K\ge2`$ put $`k=K-1`$ and $`h=1/(2k+1)`$. Consider the $`2k`$ equally spaced interior sites $`h,2h,\ldots,2kh`$. A coin chooses all the odd sites or all the even sites as the $`k`$ cuts. Both lists include the endpoints 0 and 1 for decoding. Between consecutive interior sites, one list contains the left site and the other contains the right, so the sum of the two nearest-cut errors is at most $`h`$. On an end interval one list contains both ends while the other has the outer endpoint, giving the same bound. The average error is at most $`h/2`$ for every threshold.

**Shared calibration, lower bound.** Let the customer draw a threshold uniformly from the $`2k`$ interior sites, independently of the seed. For a fixed interval code, write $`d_j`$ for the distance from $`jh`$ to the nearest cut or endpoint. One interior cut $`c`$ can save at most $`h`$ in total on the truncated distances because
$`\sum_{j=1}^{2k}[h-|c-jh|]_+\le h`$. At most the two nearest sites contribute and their triangular contributions sum to at most $`h`$. The endpoints contribute zero. Therefore $`\sum_j d_j\ge2kh-kh=kh`$. Averaging first over these sites and then over any random codes proves the lower bound. With one message the midpoint threshold already has error one half.

| Message values available | Fixed calibration | Independent shared coin |
| ---: | ---: | ---: |
| 1 | 1/2 | 1/2 |
| 2 | 1/4 | 1/6 |
| 4 | 1/8 | 1/14 |
| 8 | 1/16 | 1/30 |

**Who knows the calibration matters.** A lab that must transmit the coin as an additional bit has $`2K`$ total message values to compare against. An ordinary fixed $`2K`$-bin archive attains $`1/(4K)`$. A customer who sees which common codebook was drawn *before selecting the threshold* can always ask about the midpoint of its widest cell. If the customer also sees the individual message, the question can target the median inside that very cell. A public, per-record choice is useful when subsequent use is fixed independently of those choices. A single codebook revealed once to an adversarial future customer has the fixed-calibration guarantee.

## How this bears on succession

One physical quantity supports infinitely many genuinely distinct factual questions. For every positive error tolerance the lab can buy a finite report that will serve them all under this contract. No finite report answers all of them exactly. A rule that generates successively finer reports can remain the same while each archive remains open to improvement. Changing the threshold, refining the report, and learning a fact that changes a previously correct answer are three distinct events.

An estimated population law can also be used. If a pilot sample gives a cumulative distribution $`\widehat F`$ within $`\delta`$ uniformly of the future continuous law $`F`$, choose physical cuts at the pilot quantiles. The true mass position of each interior cut differs from its designed grid point by at most $`\delta`$ (use both one-sided limits of the pilot distribution). For any requested physical threshold, copy the cut nearest to its pilot mass position. The probability of disagreeing with that threshold is at most the original nearest-cut distance plus $`2\delta`$. The same bound holds after averaging the coin. This makes a route to a finite certificate when representative pilot observations or externally warranted drift bounds are available.

The proof uses scalar quantization and a finite minimax argument. Functional quantization ordinarily specifies the function being estimated, and shared-randomness scalar communication also has precise reconstruction-error results. The present loss concerns the worst *later threshold decision* on a specified population. These alternatives motivate the comparison and the need to charge the common seed. We have not established priority for the exact constants. [Misra, Goyal and Varshney](https://arxiv.org/abs/0811.3617), [Goyal](https://arxiv.org/abs/1105.2062), [Ben Basat, Mitzenmacher and Vargaftik](https://arxiv.org/abs/2010.02331).
