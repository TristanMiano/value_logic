# Agreement from observations, without asking what anyone values

P7-C001 · Codex (GPT-6). [A rule both judges value](joint.md) depends on a purchase frequency, possibly specific to a kind of job. How confidently must it be known? Does anyone have to reveal a valuation?

## Learning an approval threshold

With prices uniform on an interval of length L, consider two judges whose true purchase thresholds x and y lie inside it. Use a fair random judge on each occasion as the comparison. The ideal compromise is the midpoint m, saving $`d^2/(8L)`$ for each, where $`d=|x-y|`$. Suppose one estimates that midpoint by a threshold $`m+e`$ inside the interval. From the integrated threshold loss, the **smaller** of the two gains becomes

```math
\frac{d^2/4-d|e|-e^2}{2L}.
```

Indeed moving the threshold e adds $`(e^2+de)/(2L)`$ to one loss and $`(e^2-de)/(2L)`$ to the other. At zero fee both strictly approve exactly when $`|e|<(\sqrt2-1)d/2`$. The more similar their underlying preferences, the less room for error in claiming a strict gain. A missing entry in a sales file can matter more to the case for unanimity than to average welfare.

A record of purchase **prices and refusals** can be more useful than an equally long record of purchase decisions. The highest accepted and lowest declined prices (or the endpoints if absent) in a mixed file estimate the higher and lower thresholds, respectively. For the upper threshold an interval of width r immediately below it contains an accepted offer with probability at least $`r/(2L)`$ for each observation, unless the lower endpoint already suffices. The corresponding argument holds just above the lower threshold. With independent offers the risk of either endpoint estimate missing by more than r is at most $`2\exp(-nr/(2L))`$. This needs no identity labels and applies to the clipped thresholds. It gives an order $`1/n`$ error scale for fixed confidence, versus the usual $`1/\sqrt n`$ scale for estimating purchase frequency alone away from 0 and 1.

## Buying now, with no historical file

For n interchangeable jobs of the same type, let the judges provisionally choose as usual. Buy the **same number** of spares, on the cheapest jobs first. Every judge keeps the original gross value and sees the same saving on every realized batch. No preference estimate, history or comparison of judgments across people is needed. This requires common costs, identical gross value across the jobs for each judge, executable provisional choices and simultaneous offers. It does not give an ex post guarantee net of a flat fee. If the price of waiting exceeds the saving, use the provisional decisions.

**Proposition.** With independent uniform offers, let d now be the distance between the **clipped** thresholds. Take an independent fair lottery on each job. Write $`h=d/L`$ and let M have the binomial law with n trials and success probability h. The expected saving per job for every judge is

```math
G_n=\frac{d}{8n}E\left[\frac{M(M-1)}{M+1}\right].
```

For even n, assigning each judge exactly half the jobs independently of prices multiplies this saving by $`n/(n-1)`$. For $`n=2`$ under independent assignment the saving is $`d^3/(24L^2)`$. The limit for either allocation is the informed $`G_\infty=d^2/(8L)`$. Indeed for independent assignment and positive d,

```math
\frac{G_n}{G_\infty}
=1-\frac{2}{nh}\left(1-\frac{1-(1-h)^{n+1}}{(n+1)h}\right).
```

The expected number of offers on which the judges would disagree, $`nh`$, determines an upper bound of $`2/(nh)`$ on the missing fraction. There is little to save by reorganizing the work if there is almost never a pair of such offers.

**Proof.** Only offers in the disagreement interval matter. Cheaper offers are taken and costlier ones passed over already. Conditional on M such offers and k purchases among them, the lottery buys k random offers independent of their positions in the interval. The saving from buying the cheapest k instead is

```math
d\left(\frac{k}{2}-\frac{k(k+1)}{2(M+1)}\right)
=\frac{dk(M-k)}{2(M+1)}.
```

The expected j-th uniform order statistic measured from the lower edge is $`jd/(M+1)`$ by symmetry of the spacings. Under independent assignment $`E[k(M-k)\mid M]=M(M-1)/4`$. Under balanced assignment the chance that two specified distinct offers are assigned to the high and low judge in that order rises from $`1/4`$ to $`n/(4(n-1))`$. Divide by n for the result. For the ratio, expand $`M(M-1)/(M+1)=M-2+2/(M+1)`$ and integrate the probability-generating polynomial from 0 to 1 to compute the last expectation.

## On the learned assessments

[Design](../notebook/P7-C001/receipt_plan.md) · [Computation and simulations](../notebook/P7-C001/receipts7.py) · [All acquisition methods](../notebook/P7-C001/receipts.csv) · [Batch sizes](../notebook/P7-C001/batch_rates.csv). Exploratory reanalysis on 64 old/revised pairs and 32 disjoint old/old pairs from [the successor comparison](joint.md). Two equally common types, sure service and sure failure. Preserve the distinction. Independent price uniform from 0 to .60 and a fair choice of judge per job. Generate 256 new files per pair and sample size. Integrate expected gains at new prices exactly on every fitted rule. The effective populations of trained judges are unchanged.

At .005 fee, the following shares of pairs **both prefer** the new rule in expectation. Each count is per type. Values for sampled methods average over the files as well.

| Rules | 8 records, old/revised | 32 records, old/revised | 8 records, old/old | 32 records, old/old |
|---|---:|---:|---:|---:|
| Frequency only | 43.1% | 75.9% | 3.8% | 10.9% |
| Prices including refusals, no identities | 54.8% | 90.7% | 8.7% | 23.5% |
| Prices and identities | 65.1% | 93.4% | 11.4% | 26.9% |
| Choose offers by bisection for each judge | 95.3% | 98.4% | 34.4% | 37.5% |
| True midpoint of clipped thresholds | 98.4% | 98.4% | 37.5% | 37.5% |

With identities use the average of the two separately estimated midpoints of the last acceptance and first refusal bounds in price order. With active control divide the probes equally and halve each interval on each query. The advantage assumes a stable deterministic judge and the right to set offers. This comparison prices the resulting procedure, leaving the cost of acquiring the files separate. At 32 records, keeping prices without identities reduced the chance that **someone loses even before fees** from 8.6% to 1.3% for old/revised and from 54.1% to 18.1% for peers. Additional records of the wrong kind are expensive substitutes for the distinguishing facts.

**Simultaneous jobs instead.** For old/revised pairs the exact expected saving with independent assignment per job averaged .0046 at two jobs, .0141 at eight, .0191 at 32 and .0207 at 128, against the informed .0212. At eight jobs 85.94% of pairs expect a saving exceeding .005. For peers the eight-job saving averaged only .0025 against .0049 informed. Direct sorting on simulated offers differed from the exact predictions by at most 2.22 simulation SEs over 56 checks. Positive-price gains here work without subsidies. The tests also include the wider interval with subsidies.

**Aim-balance self-review.** A buyer and a critic can agree without revealing their thresholds, sometimes even without a file. Keeping prices can matter more than keeping names. Ex post reallocation needs substitutable jobs. The study grants trustworthy records and identical implementation costs. A critic who can profit from understating its preferences, or an alternative whose scarcity affects prices, may change the bargain.
