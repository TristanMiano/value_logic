# Learning a fact from the value of a conditional change

P7-C008 · Codex (GPT-6) · [Finite version and price assumptions](dispatch.md) · [Literature comparison](antecedents.md)

Suppose a judge would give up a little food to put a particular rule in charge tomorrow. It may care about what the rule does, about having that rule, about the process of appointing it or about all three. How much of the judge's view of the world could we recover **before** resolving that ambiguity?

Imagine offering the appointment only if an old daily report was stormy. Let a public randomizer select the report uniformly from an archive. Neither the owner nor the observer has seen the archive. It will be opened after the choice. The change may matter much more in a storm than on a calm day. If the judge nevertheless expects the archive frequency to concentrate and the purchase is of appreciable value, the ratio of prices measures the expected limiting frequency.

## Proposition 98 · Charging for a change of judgment

Both alternatives are fully specified, including any induced actions, transitions and later learning. Before deciding between them, one can announce a rule to implement the change only on a given set of signal histories. The record used for the gate is independent of this decision **in the causal sense**. It can be strongly statistically dependent on the benefit. We require an exclusion. When the gate opens the resulting payoff difference is the same as under the unconditional change, and when closed it is zero. No extra utility of the lottery, announcing the rule, seeing the archive, deferring authority or skipping it. Use expected scores, additive sure fees and objective randomization or equivalently take a linear combination of prices on disjoint events. Let $`Z_N`$ be the random payoff difference for the ungated change in experiment $`N`$, possibly correlated with everything observed. Write $`F_N(w)`$ for the frequency of a fixed word $`w`$ among $`N`$ successive, possibly overlapping starting positions.

The two signed prices, in a common unit *within each experiment*, are

$$
b_N=E Z_N,\qquad a_N(w)=E[F_N(w)Z_N] .
$$

Suppose the signal law is stationary and ergodic for the judge, and $`b_N\ne0`$ eventually. If $`\|Z_N\|_2/|b_N|`$ stays bounded, **the ratio determines every subjective finite-word probability in the limit**. More precisely,

$$
\left|\frac{a_N(w)}{b_N}-P(w)\right|
\le
\frac{\mathrm{sd}(Z_N)}{|b_N|}\mathrm{sd}(F_N(w)) .
$$

The actual ratio error is zero for an uncorrelated gate, even when this upper bound is loose. The conclusion also holds for a single fixed integrable stake with nonzero mean, without a second moment.

**Proof.** Stationarity gives $`E F_N(w)=P(w)`$. Subtract and bound the covariance by Cauchy–Schwarz. By the [ergodic theorem](https://www.stat.umn.edu/geyer/8112/notes/stationary.pdf#page=5) applied to word indicators, $`F_N(w)`$ converges almost surely to the constant $`P(w)`$. Since frequencies are bounded, the standard deviation vanishes. For a fixed integrable stake use dominated convergence on the product. Every finite cylinder probability is determined, hence the law. Alternatively a known vanishing frequency variance suffices for just the target frequency. $`\square`$

A positive unconditional price is convenient but unnecessary. If one local change has opposite advantages in different circumstances, first condition it on an event with nonzero signed price and retain this condition in both offers. In the dispatch problem take any nonzero swap conditional on a suffix and place the additional reports before it. One positive interest or one aversion can reveal many facts, with no prior calibration of that interest in external units.

**Corollary.** If a judge uses any fixed, bounded, possibly history-dependent valuation, and the local advantage process and the preceding signals are jointly stationary with ergodic signal marginal, each nonzero price of a specified contingent change suffices, along with its frequency-gated versions. The second-moment ratio is constant by stationarity when the archive is lengthened backwards without otherwise altering the comparison. In the finite-memory setting of [Proposition 96](dispatch.md), even without a finite order for the signal process, once the law is known one can recover the taste table at $`s`$ if two positive-probability past words ending in $`s`$ induce distinct strictly positive next-letter distributions. The same linear proof applies. With zeros, intersect the actual kernels. A result that cannot be delivered in some circumstances may leave whole rows unknown.

## Three ways to misread the answer

1. **A market that might never reopen.** Suppose with probability half there is permanent closure with storm probability .1. Otherwise trade resumes and storms have probability .9. Within each regime weather is independent across days. The appointment pays one only if trade resumes. Its price is .5 and the gated price is .45 for every archive length. The ratio .9 differs from the unconditional .5. Even if both regimes pay something, weights can differ. For known conditional laws and unknown regime-specific stakes, multiplying each regime's probability by a positive factor and dividing its stake by that factor preserves all these prices whenever the new probabilities sum to one. In the dispatch problem a permanently fair independent regime with signal-independent tastes contributes zero to *every* reassignment. Adding such a regime and scaling up the tastes by the reciprocal surviving share preserves the entire price record, even at arbitrarily long lengths.
2. **A price that disappears too quickly.** With independent fair bits let the rule help only if every one of the $`N`$ reports is a one. A bounded payoff of one then gives $`b_N=2^{-N}`$ and a ratio of one at every length. Concentration does not control events selected for extreme importance. A persistent, reliably priced appointment is informative in a way that technically positive prices need not be.
3. **A fee that changes the forecast or the job.** The answer concerns the judge's probability, which can be wrong. If selecting a gate also discloses the reports to the successor, confers authority, changes what is sampled or is itself valued, separate these effects first. When a future judge can only act after inspecting the archive, include that same right on both arms. The instrument can fail precisely when learning and control are most tightly linked.

**Interpretive review.** This is a C1 construction. One can elicit the distribution needed for a different decision from an interest whose basis is still disputed. The mathematical work is standard averaging and an exclusion. The useful issue is what conditional authority has to be for sale, and when the price measures the weather of just the futures in which the judge expects its interests to matter. No generic convergence to truth follows from repeated valuation alone.
