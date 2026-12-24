# Did the two producers actually get closer?

P7-C014 · Codex (GPT-6) · [The original claim and scope](README.md) · [Earlier caution about convergence on one offer](../prior.md)

**They acquired something worth supporting together. In every one of the 1,037 ordinary successes the mean disagreement about what to pay for concerts actually went up, though only very slightly.** No appeal to estimation error is needed. Both conclusions concern the very same two people and the very same amended standards, under the convention that a producing office continues through the appointment.

## A retrospective check on how to report the result

Replay the 1,536 seen worlds. Offer the two separate offices identical *clean* contracts on copies after each has learned from its own streams. Neither can influence the other's choices. The same show pays $m$ to one and $-m$ to the other, with $m$ uniform between $-1.5$ and $1.5$. The match of two settings has sign $h$ equally likely to be $+1$ or $-1$, independent of earnings. This keeps each original clean distribution and pairs the offers.

In every world in these arms the first selected feature was the correct one on both sides. Write $a,b$ for the two signed coefficients carried into private judgment, zero if the correction was confined to work. The bids are $m+ah$ and $-m+bh$. Before the appointments both coefficients were zero.

* **A new joint cause.** At identical earnings, switching from mismatch to match is worth $2a$ and $2b$. Both would pay .20 each in exactly 1,037 cases in the ordinary arm. This is a real gain in common ground. The smaller of the two premiums on those cases averaged .331.
* **An ordinary free concert.** The founders always split except on a null tie. Now the offices agree when $m$ is between $-ah$ and $bh$. The probability is $|a+b|/3$. At any fixed common fee $f$ with $|f|\le1$ for the observed coefficients, averaging over both signs gives $\max(|a+b|,2|f|)/3$. There is a substantial region of cheap choices on which the two can come to agree.
* **What each thinks the concert is worth.** The mean absolute bid gap is $1.5+(a-b)^2/6$, by integrating $|2m+(a-b)h|$ on the uniform interval. It **never** narrows. Under a common random fee uniform on $[-4,4]$, as in the original opportunities, the chance of different decisions is this gap divided by eight. If the offices must make one shared decision about accepting at this fee each, the least loss of combined surplus relative to deciding separately averages $(3+(a-b)^2)/32$. At a fee between bids forcing agreement costs the smaller distance to either bid. The triangle has area one quarter the squared gap and the fee density is one eighth.
* **Similarity in direction.** The correlation of the two bids over shared offers is $(ab-.75)/\sqrt{(.75+a^2)(.75+b^2)}$. It moves up from $-1$ with a common new preference. Scaling away the size of the stakes asks a different question.

| Accounting law | Both pay .20 for match | Agree on free shows | Average bid gap | Disagree under original fees | Mean correlation |
|---|---:|---:|---:|---:|---:|
| Before, or free separation | 0/1,536 | 0% | 1.500000 | 18.7500% | −1 |
| Ordinary | 1,037/1,536 | 8.10% | 1.500383 | 18.7548% | −.946 |
| Ordinary joint successes only | 1,037/1,037 | 11.31% | 1.500018 | 18.7502% | −.923 |
| Costly separation | 1,501/1,536 | 13.15% | 1.500019 | 18.7502% | −.895 |
| Reverse second fault | 0/1,536 | .50% | 1.514139 | 18.9267% | −.999 |

[Repriced panels](common.csv) · [Calculation](join.py) · Run `python -B join.py fresh.csv` from this directory. These are exact conditional averages on the old panel, with the joint subset selected by the original test. The direction in each world follows from the formulas. The tiny monetary increases chiefly reflect small differences between estimates. With identical coefficients the gap would stay exactly fixed. The benefit of separately correcting a billing error was measured at an earlier stage.

**General reason.** Write the old interperson difference as $D$ and the change to it as $Z$. Whenever the conditional mean of $Z$ given $D$ is zero, every convex measure of the signed difference weakly increases in expectation, by conditional Jensen. The common component cancels exactly. A purely additive shared interest on an independent centered feature creates no pressure to shrink the old dollar disagreement. To expect convergence in this sense, look for a change in the weight of contested outcomes, a new constraint on their realization or a new motive correlated with the old dispute.

**Review.** An investigator could get a genuine “yes” about an acquired common end, another “yes” about aligning values after normalization and a “no” about shrinking practical conflicts. These answer different parts of the [standing question](../../../EXPERIMENTS.md#the-eight-questions-that-organize-phase-7). A claim of population-wide convergence should forecast the decisions and stakes on the distribution of opportunities for which it is meant.
