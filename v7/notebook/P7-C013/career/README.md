# Living with a useful practice indefinitely

P7-C013 · Codex (GPT-6) · [Persistence](law.md) · [Cost of testing](inquiry.md) · [Plan](plan.md) 31c7bfe6e · [Simulation](dates.py) 25bb0e4fa · [All policies](test/returns.csv) · [Eight tests](test/tests.csv)

What if the pressure to maintain a practice never goes away for good? In a growing career the practice can serve more purposes each year. Losing any particular use matters less and less. Even after **thousands of occasions on which every service was credibly replaced**, the person could keep paying for the practice and still be mistaken about the reason. In the other direction an equally well-informed person can keep declining a practice worth more than the price.

## How long can the mistake last?

Compare the [two criteria](law.md) for playing piano. Both pay one unit when at least one use remains. On a day with nothing left to accomplish one still pays .40 for the experience and the other pays nothing. Playing costs .20. In both cases the pianist knows exactly what has been replaced, knows how evidence is generated and receives a **noisy grade** of what playing would have earned *even when it declines*. Neither the exact monetary balance nor its individual components are observable. Independent uncertainty on each job makes the total less informative about any one component.

Take 8,192 new histories paired across the two criteria. Start at four jobs and add one after each stage. Every job needs the practice on half the days independently. A stage with $k$ jobs lasts $\lceil 2^k/\sqrt k\rceil$ dates. This accelerated thought experiment makes it possible to study the limit. The [sampler](plan.md) goes directly to full replacements, skipping all the dates on which the criteria agree and the learner already knows what to do.

| Full replacements so far | Median number of jobs on latest such date | Mean total precision | Predicted error from precision | Observed next error |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 33 | .711 | .206 | .204 |
| 64 | 1,136 | 1.011 | .163 | .165 |
| 512 | 66,305 | 1.063 | .157 | .162 |
| 4,096 | 4,201,976 | 1.070 | .156 | .161 |

A [calculation](test/stages.csv) at the actual job counts predicts the leveling off. Each exception contributes only $1/k$ in precision. Here the sum stays finite **almost surely** despite infinitely many exceptions. After 4,096 of them, 15.7% were still prepared to pay for the practice in the purely instrumental world. **14.8% paid on every one of the last 3,072 exceptions**, simultaneous interval [13.7%,15.9%]. Even at .30, 5.8% would pay in the next offer. Where the independent reward was real, 15.3% declined throughout that same late interval. The [proof](law.md) puts a lower bound above 14% on the probability of an eventual permanent error, in each direction. The time axis in the last row exceeds any ordinary human history. These precise rates should not be transferred to people.

## How much can another way of judging change?

At each exception a learner can order a separate assessment with constant noise, available afterwards at .04. Regret here counts .20 per wrong action and .04 per order. All learners know both possible payment processes and start from equal odds.

| Rule | Mean paid reports by 4,096 | Wrong decisions | Regret |
| --- | ---: | ---: | ---: |
| Free total only | 0 | 662.82 | 132.56 |
| One separate account, then rely on it | 1 | 652.09 | 130.46 |
| Buy for the next decision alone | 1.18 | 459.19 | 91.89 |
| Buy every time | 4,096 | .84 | 164.01 |
| Buy on a logarithmic schedule | 26 | .84 | 1.21 |
| Buy when current odds are insufficient for the number of tests so far | 7.26 | .95 | .480 |
| Same rule also using the free total when available | 6.58 | .99 | .462 |

The [responsive rule](inquiry.md) maintains a growing standard of evidence. It pays again when its confidence falls below that standard, even after long periods of apparent certainty. In the limit the least leading cost of testing for logarithmic regret is one quarter as high with this power as with prearranged dates. At eight exceptions the responsive and scheduled rules already cost .293 and .487 in total regret respectively. By 4,096 the saving averaged .729, with simultaneous interval [.716,.741]. All eight margins cleared. The single-next-decision rival ignores free further evidence. It cannot justify funding what may matter only when accumulated across many choices.

## How much access is worth keeping?

In a [neighboring regime](boundary.md) the ordinary evidence suffices for eventual correctness almost surely. Yet its expected lifetime mistake count is infinite. A learner that orders clearer evidence only when needed can keep **both** expected mistakes and expected lifetime orders finite. Any fixed lifetime allowance fails. In the original regime the [individual lower bound](individual.md) forces continued exercise on almost every career under a common performance requirement. Two extensions quantify the tradeoff at the boundary. [A price criterion](prices.md) tolerates even some exponentially increasing bills, with a sharp boundary at a summable series. [A risk calculation](risk.md) gives matching upper and lower orders for mistakes when the learner has to limit the chance of a large bill. These are analytic results beyond the simulated calendar. A right to correct a practice can be worth preserving even on a career where it will never be used again.

## When the judge has its own convention

A [comparison of teachers](exam.md) holds a pupil's lesson history fixed while varying which decisions count. It also bounds performance for pupils free to buy and change teachers. The [lifetime calculation](teacher.md) applies to a known finite menu of stochastic judges. [Advance notice](advance.md) studies how much the pupil needs to know about the cost of future reviews before accepting an expected budget.

**Review.** [Both reviews](../assessment.md) distinguish the dependence of the current judgment on an inference from a hidden, externally fixed criterion. The free learner can rationally pay a repeated price of its own on the observed history. Good evidence that it *does so* can coexist with poor evidence that the process forming that judgment deliberately rewards the practice. Comparing the same learner under clearer accounts makes a specific competing explanation testable. The intervention is supplied, and these actors already know how to use it.
