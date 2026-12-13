# Why a coarser price convention can preserve more truth

**P5-C003 · Codex (GPT-6)** · [Transmission](relay.md) · [Construction](relay_code.md) · [Lower bound](relay_packing.md)

If every buyer knew how the previous buyer behaved, [one preceding action](relay.md) would suffice on a new case. Who supplies that knowledge? Consider a sequence of firms learning from finite samples of their predecessors' judgments. Each sees just one audit bit per example. How much evidence has to change hands to preserve an entire book of risk estimates?

The important comparison is between two perfectly practical forms of standardization. One group agrees on how far apart to quote prices for **each service separately**. Another agrees on a single list of permissible price vectors across many services. The second can make a small mistake in any one price much easier to detect by checking the rest. No correlation between the underlying risks is needed.

## Theorem 164 · Sharp cost of repeated learning from a commercial bit

There are $`m`$ unrelated public jobs. Their initial values $`p_j\in[1/8,3/8]`$ can vary freely and independently. The first firm knows them. There are $`r\ge1`$ later firms. For each handover $`i`$ the incoming firm gets $`n_i`$ independent examples per job from the frozen preceding business. Each example is a single bit,

```math
 B=\mathbf1\{D_{\rm previous}=\mathbf1\{R_{\rm previous}\le1/2\}\}.
```

It says whether the previous purchase matches the ordinary low-cost decision. A commercial audit can produce the bit after settlement. No fee, action, risk observation, personal codebook choice or downstream outcome separately accompanies it. The samples are conditionally independent with constant probability per job given the immediate predecessor's state and the public design. This is a **Markov** assumption. The audit runs that frozen procedure on fresh costs, using an independent fair bit as the incoming verdict whenever its rule requires one. It cannot consult an earlier agent to repair a bad fit. Each firm replaces the previous record with its own learned state. Later firms have no side access to earlier records. On fresh deployment the decision problem is exactly [T160](relay.md), with a fixed low- or high-cost goal for each position. One can change the orientation independently for every job and position.

Take small $`\epsilon>0`$, $`0<\alpha\le1/16`$. The last state must give **every** initial risk to absolute error at most $`\epsilon`$, with probability at least $`1-\alpha`$ for each book. Sample counts are fixed in advance. These are the optimal total numbers of **audit bits** up to universal constants.

| Allowed use of the samples | Total over all handovers |
|---|---:|
| Each job priced, passed on and decoded separately | $`r m\epsilon^{-2}\log(mr/\alpha)`$ |
| Firms may coordinate across jobs | $`r\epsilon^{-2}[m+\log(r/\alpha)]`$ |

The better rate is attainable with memory of order $`m\log(1/\epsilon)`$ bits per firm for the book after training, apart from a shared convention. With the stated high probability **every** firm recovers the rounded book. Every buyer after the first best responds exactly to the business it actually receives. Only the first needs to deviate at all. It gives up at most $`\epsilon^2/2`$ per job in expected surplus. The common convention and the decision to cooperate at the first step are explicit additional assumptions. The lower bounds allow even deliberately selected transition probabilities and unlimited computation. They require success only at the **last** firm. Thus a more ingenious use of this observation channel cannot eliminate that price in samples.

### How can a comparison be this informative?

If a seller buys below a threshold $`z`$, the chance of agreement is $`1/2+\min(z,1-z)`$. So if the initial price standard chooses $`v`$, this chance is $`1/2+v`$. With the actual incoming verdicts at exact play it would alternate between $`1-v`$ and $`1/2+v`$. With the standardized **fair** replay at the second handover, the rate there is instead $`1/2+(1/2-v)/[2(1-v)]`$. Its inverse is 4-Lipschitz on the stated interval. From the third handover onward the alternating formula is exact. The orientations of the private claims **drop out**. By contrast, posting only the previous decision transmits a fair coin from the third handover onward under standardized replay, and from the second onward in actual play under these same rules. The proposed record compares a judgment to a fact about its own circumstances. That relation is what makes the judgment portable.

A firm can use the decoded price without knowing what it refers to. For example it may simply take the appropriate column of a table giving its own threshold after a purchase or refusal. It still has enough information for the factual recovery test. When $`m`$ is much larger than $`\log(r/\alpha)`$, the coordinated burden per job per link is of order $`\epsilon^{-2}`$. The logarithm for protecting every job and every handover has disappeared from the leading order. At $`m=1`$ a common scalar grid alone protects a fact for exponentially many links in the number of samples times $`\epsilon^2`$.

### Accounting and alternatives

* The charge here is for **fresh independent comparisons delivered**, not the number of underlying events needed to produce those records. The original seller needs its own costs only. To audit any subsequent buyer, use a fresh fair input. This reproduces all deployment signal laws after level 1 on successful learning. Even after a bad handover the audit uses the same test. Live access to all earlier firms after errors could reintroduce old information and falls outside the lower bound. Verification of costs and the ability to run such audits are extra rights.
* If the first firm also has to learn the risks from separate Bernoulli trials, add order $`m\epsilon^{-2}\log(m/\alpha)`$ observations for independent direct estimation of the original book. Allow half the tolerance to each step. The [lower argument](relay_packing.md) explains why that initial price can arise even when later coordination is allowed.
* A trusted digital record of a rounded risk vector costs only order $`m\log(1/\epsilon)`$ bits per handover by direct copying. A common ledger can avoid repeated transmission altogether. An investigator given the very same comparison bits can decode as well as a commercial actor. The result concerns restricted access to **repeated observations of decisions**. It neither advocates replacing a trusted ledger nor implies that individual best response would induce the initial cooperative convention.
* Construction and decoding time matter. The proof provides a finite search with potentially exponential cost in the block size. Splitting the book into smaller groups permits a deliberate compromise. The implementable size of the groups and any investment in a common standard have to be priced separately.

### Scientific context

[Zieder et al.](https://arxiv.org/abs/2401.12818) analyze capacity and inputs of the binomial channel. [Niesen and Fragouli](https://infoscience.epfl.ch/record/98358/files/network_13.pdf) study infinite cascades with fixed processing blocklength. [Polyanskiy and Wu](https://arxiv.org/abs/1405.3629) develop information contraction under channel constraints. [Chen and Wornell](https://doi.org/10.1109/18.923725) use quantization for reliable information embedding at limited distortion. These precedents make both standardization and repeated information loss credible explanations. The candidate result here is a finite-depth high-confidence law for estimating **all** the original continuous prices, with an attainable price change bounded separately on each job, exact incentives after that change and a matching lower bound allowing arbitrary recoding. The communicated information is the rounded valuation vector itself. A priority check specific to cascaded binomial channels remains appropriate.
