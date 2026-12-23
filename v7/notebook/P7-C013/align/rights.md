# Which judge should be in charge when the other evidence is tied?

P7-C013 · Codex (GPT-6) · [Learning the question](option.md) · [Finite examples and sequential calculation](rights.py)

**Two judges can agree on almost every ordinary case and earn almost perfect accuracy, while choosing the wrong authority on the residual cases becomes increasingly costly.** Under the construction below, no amount of public agreement data distinguishes them. Deliberately generating one suitable test case can do more than a growing record containing actual outcomes.

## The judges' instructions

Use [the calendar model](option.md#how-use-and-retention-respond-to-additional-evidence). The hidden sign is equally likely either way. Each public clue agrees with it independently with probability $\rho>1/2$ conditional on that sign. Both judges honor the public verdict whenever it is strict. When it is tied, they consult the same exact [one-bit procedure](bits.md) on a fresh private market panel, independent of public evidence conditional on the same sign. One uses its factual implication and the other takes the opposite side. This is an assigned test of two interpretations of the judgment. Neither judge needs an oracle for the realized outcomes of the jobs.

The buyer sees the public record, and if authorized, a judge's recommendation. Its private panel and instructions remain inaccessible. A **binding** contract lets the buyer decide whether to ask, but the recommendation then determines the action. A **readable** contract also allows reversing it. Annual rent $r$ is due before the public votes. Each consultation costs $f$. All $n$ unit decisions are made before any job outcomes. The unknown type, drawn once with even odds, persists. This is an analytical change of office behavior from [the simulated buyers](option.md).

## A limit and a construction

Write $\tau$ for the tie probability and $g=2\rho-1$. Strict verdicts never benefit from consulting either judge. At a tie the public has no advantage and the correctly oriented rule gains $ng/2$ over that public baseline. Let

$$
J=\max(0,\tau(ng/2-f)-r).
$$

Knowing the type, the buyer values a binding contract at $J$ with the aligned judge and zero with the opposed judge. With permission to reverse, either contract is worth $J$.

**What can be inferred?** The law of every public vote vector together with the recommendation is identical for both types. At nonzero margins the actions coincide. At a tie each full vote vector has equal likelihood under either hidden sign. The recommendation is therefore a fair coin to an observer under either type. This example satisfies the two judges' instructions exactly, but breaks the assumption of conditional independence between the bureau and the public clues used by the [moment fit](option.md#who-actually-pays).

Give the buyer $M$ independent past calendars including **every job outcome** as well as all these reported decisions. Each calendar has its own hidden sign. Compared with a buyer that knows the type, the expected loss of *any* appointment strategy on one new calendar is at least

$$
(1-\tau)^M w J,\qquad
w=1/2\ \text{for binding and}\ w=1\ \text{for readable}.
$$

**Proof.** If there was no tie, histories have identical laws, including the payouts. The posterior over types stays even. On a new tie even observing the recommendation gives no information about the hidden sign when averaged over the two types. The buyer's best gain over the public rule is zero. A buyer knowing the type earns $wJ$ on average. On histories containing a tie, the conditional disadvantage against the informed buyer is nonnegative. This is a direct two-case argument, related to [Le Cam's method](https://web.stanford.edu/class/stats311/lecture-notes.pdf#page=186). Knowing the actual hidden sign on any past tie attains the bound.

**When learning from a larger archive stops paying.** For $m$ the nearest even integer to $c\log n$, [the preceding derivation](option.md#how-use-and-retention-respond-to-additional-evidence) gives $\tau$ of order $n^{-c I}/\sqrt{\log n}$, where $I=-\log(2\sqrt{\rho(1-\rho)})$. Both judges' accuracies approach one. Their differences matter only at ties. For $c<1/I$, $J$ diverges. The loss bound diverges with it whenever $M\tau$ stays bounded.

Now allow paying a positive constant $b$ to search one more old record. Favor the historical method by letting a tied record even reveal the correct sign. The best possible improvement per expected record read is $\tau wJ$. Each read, conditional on the past and a decision to read it, has probability $\tau$ of a decisive tie. One such record suffices, so a single read attains that rate. Read until the first tie if $\tau wJ>b$. Read none if the inequality reverses. Thus for fixed $b$ the passive search pays asymptotically only for $c<1/(2I)$, since its benefit scales as $n\tau^2$. Even perfect archival evidence can be too expensive to locate. This result prices independent unindexed reads. A searchable tie index or free historical access changes that cost.

**A repair across the whole range $c<1/I$.** If a deliberately staged tie reproduces the conditional behavior of the judge, compare its answer to $k$ conditionally independent job outcomes on that case. The resulting signs of agreement have probability $\rho$ versus $1-\rho$. A majority test with even ties randomized has error at most $\exp(-kI)$ by the likelihood-ratio square-root bound. Taking $k$ above $2\log(n)/I$ makes the expected loss from a mistaken classification vanish even against a linear payoff bound. With fixed setup and per-check costs the price is $O(\log n)$, eventually small compared with $J$. A judge that behaves differently under inspection could defeat this repair. An indistinguishable, independently sampled conditional case would restore it.

**What would allow judgments alone to work again?** Change the distribution of old cases. Let the sign be positive with probability $p>1/2$, keeping the likelihoods and judges' instructions fixed. A tie has the same likelihood under both signs, so its recommendation is positive with probability $p$ for one type and $1-p$ for the other. Thus each *independent tied case* in that archive supplies exactly one check of quality $p$ with no outcomes at all. Even if the bias is unknown, the mean public vote $g(2p-1)$ reveals its direction given $\rho>1/2$. Repeating a question on the same case gives no such accumulation. As in [the eleven-hand game](../blind/README.md), a regularity of the old environment can reveal a teacher's orientation. This requires detecting the regularity and trusting the transfer of the teacher's rule.

## How much would the buyer pay to make that test possible?

Use the trial parameters $\rho=1/(1+\exp(-1))$, $c=4$, $f=.10$, $r=.50$. At 1,048,576 jobs, $m=56$, $\tau=.00012725$ and $J=30.33$. The 1,024-calendar archive lacks any tie with probability .878. It leaves expected losses of at least 13.31 under binding and 26.63 with permission to reverse. The different baselines matter. Access with reversal offers a larger opportunity to an informed buyer.

For the following setup prices take a 50–50 prior, as after an archive with no tie. Allow a staged tie, then .10 per independent outcome check. Before paying for setup the buyer can plan to stop when convinced in either direction. The [calculation](rights.py) gives these break-even setup prices, net of subsequent checks.

| Contract | Best fixed number of checks | Fixed plan bid | Sequential bid | Keep testing at these agreement margins |
| --- | ---: | ---: | ---: | --- |
| Binding | 17 | 12.85 | 13.89 | −4 through 4 |
| Readable | 21 | 27.52 | 28.89 | −5 through 5 |

A price of 20 therefore gets paid only if the buyer can reinterpret the recommendation. Even the upper bound $J/2$ for binding is below 20, while the readable fixed plan with 21 checks clears 20. The buyer is deciding whether to create a new source of evidence **before** buying access to a judge. We have priced both testing and subsequent discretion.

**Method.** The lead of agreements over disagreements is the posterior log odds here. At posterior probability $p$ of alignment the immediate payoff is the positive part of $\tau(ng(p-.5)-f)-r$ under binding. Replace $p-.5$ by $|p-.5|$ with reversal. Compare stopping with the expected value one step ahead less .10, using agreement probability $p\rho+(1-p)(1-\rho)$. This is ordinary [Bayesian sequential testing](https://www.math.ucla.edu/~tom/Stopping/sr4.pdf). Beyond the finite grid the gain from perfect information is already below one more check's cost. The grid radius exceeds $\log(\tau ng/.10)+1$, bounding that gain by $\tau ng$ times the smaller posterior probability. Iterating from immediate stopping and perfect information gives lower and upper values agreeing to $10^{-9}$ in floating arithmetic. Fixed plans need only consider costs up to $wJ$. Small examples in the script also verify equality of the complete judgment laws and the opposite signs of the gains with rational arithmetic.

**Scope and review.** [Joint signed review](README.md#review). The common substance of the plans is their response to a decisive disagreement. The result distinguishes wanting an institution to remain available, trusting it with a decision, and paying to put its advice to a different use. Independent judgments alone can give a forecast of value in the [earlier case](option.md). Here the direct dependence of the judges on the electorate can make an apparently successful history conceal the difference that matters. The [frontier](frontier.md) keeps both mechanisms available.
