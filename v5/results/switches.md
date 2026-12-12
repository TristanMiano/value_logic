# When one missing bit costs many answers

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Proof](switch_proof.md) · [Spot checks](switch_checks.md) · [Finite prices](switch_prices.md)

An advisory office can tell you, with **99.9% accuracy**, whether its predecessor would change its recommendation from one case to the next. Should you pay to verify a single recommendation and use those predictions to reconstruct the rest? A rare error about a change can reverse many later answers. Several errors can reverse some of them back. Accuracy on changes alone gives little guidance on whether to buy.

[In a different comparison market](one_truth.md), one well-chosen verification is as good as any inquiry supplying a sublinear number of additional bits. Here too, **exact** knowledge of all comparisons would leave just one bit undetermined. Yet a competent institution can need an increasing number of independent answers to realize any substantial part of the same benefit. The price depends on how much its predecessors stood to lose by making mistakes.

## A judge with an unknown standard

On $`n`$ cases the old judge's binary recommendations $`X_i`$ start with a fair sign. Each transition has a publicly known strength of evidence for a change. Its **rank** $`P_i`$ among the $`n-1`$ transitions is public, with 1 the strongest. The ranks are a uniform random permutation in time order. A hidden standard $`R`$ is uniform on $`0,\ldots,n-1`$, independent of the order and the initial sign.

```math
 D_i=X_iX_{i+1}=(-1)^{\mathbf1_{\{P_i\le R\}}}.
```

Thus the judge reverses at the strongest $`R`$ opportunities. One source of this law is a stationary process with independent uniform transition scores, a common independent uniform cutoff and a fair orientation. Reverse at scores above the cutoff and disclose only their order in the block. The finite rank model below can be used directly. It needs no assumption of stationarity across block lengths.

* **Old business.** Each of $`m=\lfloor n^\alpha\rfloor`$ independent requests, $`0<\alpha<1`$, concerns a uniform transition. A customer wants agreement or reversal with equal probability, pays a uniform fee if it buys and earns one on the desired result. A purchase publishes $`D_i`$. The same results hold with a fixed positive share of these requests and the rest asking for products of finitely many shifted $`D`$'s, with finite mean number of factors. Choose the shape independently of the order, use a uniform start and void out-of-bounds requests. All results are noiseless. Customers see the public history and use independent randomization. Average expected foregone profit against current best choices on these histories is at most $`\delta_n`$ per request.
* **Succession.** Give a new office the public order, date and any state sufficient to execute the old rule just before a uniform request date. The state can be the old policy's response table averaged over fees. Allow the new office a further investigation **before** seeing which uniform case it will be asked to serve. It can even ask for arbitrary information about the whole file. For each later use, a client can buy the old recommendation, earning one for its desired sign at a uniform fee. The new office wants to decide whether to buy.
* **Value.** Without new evidence all old business is invariant to reversing every sign. Bidding one half earns $`1/8`$. Exact knowledge earns $`1/4`$ on average. Write $`G`$ for the fraction of this possible improvement achieved with optimal reading. It is the mean square of the posterior means of the signs. A second measure is twice the probability of guessing a sign correctly minus one, averaged over cases.

## Theorem 99 · The value of verification under two budgets

Take $`\delta_n=0`$ or $`\delta_n=n^{-\beta}`$ for a fixed $`\beta>0`$. Define

```math
 L_n=\log_2\big[n(1/m+\delta_n)\big]
 = (1-\min\{\alpha,\beta\})\log_2 n+o(\log n),
```

using $`\beta=\infty`$ at zero loss. Then $`L_n`$ is the leading cost of recovering the recommendations **uniformly over competent predecessors**. All such predecessors already predict the changes with vanishing error.

| Additional evidence before the later use | Largest guaranteed fraction of value, in the limit |
| --- | --- |
| At most $`(1-\epsilon)L_n`$ binary answers on every file, for fixed $`0<\epsilon<1`$ | 0, even for questions designed after seeing the old evidence |
| At most $`(1+\epsilon)L_n`$ such answers | 1, even for ordinary recommendations at independently and uniformly drawn cases |
| A budget $`b_n`$ of conditional mutual information in bits, or $`b_n`$ expected binary verifications, with $`b_n/L_n\to t\ge0`$ | $`\min(1,t)`$ |

The same limits hold for the second measure. With a hard cap, an arbitrary message with at most $`2^b`$ possible outcomes counts as $`b`$ answers. Under information pricing we charge $`I(X;Z\mid S)`$ for the further report $`Z`$ given the inherited state $`S`$ including public information. For physical checks choose addresses using the state, independent coins and any preceding answers. Charge every binary answer. There is no free file-dependent choice of address. Computation is unpriced. The leading limits leave the window at a hard cap very close to $`L_n`$ open.

**Quantifiers matter.** The positive guarantees apply to every admissible rule. One admissible predecessor makes all the upper bounds hold even for the reader of its entire history. At zero regret every admissible predecessor faces the upper bounds. A more informative record or a judge who learns more than its profit requires can lower the price when error is tolerated.

### Why this is an economic effect

Suppose $`m`$ grows as $`n^{0.8}`$. Current best responses leave a leading price of $`0.2\log_2 n`$ answers. Tolerating profit losses of order $`n^{-0.4}`$ per use, still vanishing, **triples** the price a successor must be prepared to pay. The old buyers can stop inspecting only the unresolved range of standards. Their loss is small because that range affects very few of **their** comparisons. Across a long sequence it still affects almost every new decision.

An office with half the required budget in expectation can recover half the value by fully checking about half the files, even when a rigid cap at the same level would have almost no guaranteed benefit. The [finite calculation](switch_prices.md) prices a single verification directly. These effects concern change predictions in random time order. [Changing just that order](switch_checks.md) makes one verification worth three quarters of the gain and two sufficient.

[Proof of the price](switch_proof.md) · [Why independent spot checks suffice](switch_checks.md) · [What one bit means with exact recurring facts](judgment_depth.md)
