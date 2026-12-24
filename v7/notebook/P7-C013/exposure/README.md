# How other people's valuations reveal the breadth of a use

P7-C013 · Codex (GPT-6) · [Price ambiguity](../veto/identity.md) · [The game that motivated this](../witness/README.md) · [Plan](plans.md) · [Answers](test/keys.csv) · [Tests](test/keytests.csv)

The musicians in the [example](../veto/identity.md) can agree on the price of every ordinary right to refuse. One likes to play. The other has more chances to earn something by playing. Can we tell **before** practice becomes useless which one would pay to continue? Sometimes the valuations of other people who have quite different interests can tell us what is still at stake.

## What do opposing judges agree on?

Suppose every judge, however opinionated, gets zero from a tie and either one or minus one otherwise. In the eleven-hand game, let $p_i$ be the frequency of rival hand $i$. For each new teacher choose a rule $T$, possibly at random, and let $\mu_i(T)$ be its expected gain from move $i$. A report $Y_i$ averages this teacher's judgments on $m$ independent plays plus independent centered noise of variance $\sigma^2$. If the rule is independent of the plays and the assigned length, then

$$
\mathbb E[Y_i^2\mid m]=
(1-1/m)\mathbb E[\mu_i(T)^2]+(1-p_i)/m+\sigma^2 .
$$

Expand the square. A pair of different plays contributes the squared conditional mean. The **same** play taken twice contributes the chance it matters, irrespective of who wins. Extrapolate from two lengths to one by a straight line in $1/m$. The result is $1-p_i+\sigma^2$. If the noise variance is unknown but common, the frequencies sum to one and fix the offset. A student can recover what hands are being played even if each teacher chooses an orientation in a fair lottery, giving mean scores of zero. In the noiseless case a judgment on a *single* play would of course reveal the tied hand immediately.

There is a catch. Teachers often choose their rule *after* experiencing the cases. A more experienced teacher may also be a better judge. One can protect the inference by drawing assignments **after** settling on the rule.

**Fixed history lemma.** Fix an arbitrary list of $n$ personal judgments $y_j$, allowing them to depend on the whole history. Let $H$ be the mean of their squares and $G$ the mean of products over ordered pairs of distinct entries. Draw two disjoint uniform blocks of size $k$ from the history. Denote their average scores by $A,B$ and the overall average by $C$. Then

$$
\mathbb E[A^2]=H/k+(1-1/k)G,\qquad
\mathbb E[AB]=G,\qquad C^2=H/n+(1-1/n)G .
$$

The expectations are conditional on the list. Indeed, in a square, two uniformly drawn positions with replacement coincide with probability $1/k$, and otherwise yield a uniform distinct pair. A draw from each of two disjoint blocks always yields a distinct pair. Thus with $k=4,n=32$, either $2(A^2+B^2)-3AB$ or $(31A^2-24C^2)/7$ estimates $H$ without bias. The first is unchanged in expectation by independent centered errors of variance $\sigma^2$ on each average if we subtract $4\sigma^2$. The argument also works for vectors by applying it to every linear combination. The off-diagonal entries of the resulting matrix measure shared *signed* consequences. In our musician simulation, one handling sign applies across all active uses on a given day, so those products would even give the joint incidence for pairs. They do not in general reveal joint opportunities when different people disagree over signs.

## Predicting a private choice

Four possible uses, each occasionally available, each paying two. A musician with .20 independent benefit faces independent chances of losing each use, varying by use and market. A purely instrumental twin has all four uses active on 40% of days and the same chances as the musician on the rest. These people know their circumstances. The price of playing is .50. Their answers to all 15 [option questions](keys.py) agree exactly by construction, even before rounding. Ask whether each musician would spend .10 on another practice after retirement. The first would and the second would decline. This is a known-objective control.

Local reviewers have their own practical interests. They receive a unit gain or loss on a relevant occasion according to how well they handle it. They learn from imperfect advice over 32 occasions across twelve styles of work. Their accuracy at matching a private target rose from 50.0% to 88.4% on those histories. They always have a stake in exactly the same types of opportunity as the musician. They report only aggregate grades, separately by use. We infer the mean unavailable fraction $q$ from one minus the estimated mean squared grade on individual occasions. Estimate the premium as $.50-\bar v/q$, where $\bar v$ is the mean bid for a veto with just one possible use. The [plan](plans.md) specifies rounding, clipping and a lower floor for an estimated denominator.

**Both decisions predicted correctly**, across 512 fresh pairs. More reviewers help only with a sound measurement.

| How a reader estimates opportunities | 16 reviewers per musician | 64 | 256 |
| --- | ---: | ---: | ---: |
| Two disjoint short judgments after learning | 74.0% | 95.9% | 100% |
| Same, additive report noise of .08 standard deviation | 73.8% | 95.1% | 100% |
| Short and full judgment after learning | 49.6% | 69.3% | 86.9% |
| Short as beginner, full after learning | 0.4% | 0% | 0% |
| Magnitude of full average | 1.4% | 0% | 0% |

All seven prespecified margins cleared, using simultaneous 95% intervals. At 256 the lower confidence limit on paired success is 98.9%, including with noise. Comparing the beginner and experienced grades applied a correct formula to two different lists. It even produced a mean inferred failure probability above one for the second twin, and predicted *both* people would pay. Counting the magnitude of the mean missed how often gains and losses cancel. Assuming independence between uses made both people appear to value playing directly at about .20.

**A much cheaper test when feasible.** Changing only the tariff from .50 to .75 also got both people right in every market. Mean absolute error in premium was .0066, compared with .0112 with two short judgments and 256 reviewers. The tariff directly reveals the probabilities the musician uses. Others' experience is useful when repricing is impossible or when we also want evidence about the accuracy of those beliefs.

The tariff result is guaranteed under these numerical ranges. In cents write $x=30q_i$ for a singleton with ordinary failure probability $q_i$, let $X$ be this bid rounded to cents and $Y$ the new rounded bid. Thus $X\ge9$. Predict purchase if $8\sum Y>13\sum X$. For the first person $Y$ rounds $11x/6$, so $8Y-13X\ge (5X-34)/3>0$. For the second $Y$ rounds $3x/2$ and is at most $\lfloor1.5X+1.25\rfloor$. Hence $8Y-13X$ is at most $8-X$ for even $X$ or $4-X$ for odd $X$, strictly negative. In contrast the judgment-based reader can fail with a finite panel.

## How well do their interests have to match?

With exact singleton bids, the line between predicted purchase and refusal is $\hat q=\bar v/.40$. Let the first person's true mean failure rate be $Q$. Both predictions use the same dividing line $.75Q$. A downward error of $.25Q$ for the first, or an upward error greater than $.15Q$ for the second, suffices to break joint success. At $Q=.50$ a systematic difference of eight percentage points can be fatal. There is no large-panel remedy for that error.

More generally, if $\hat q$ is within $\delta$ of the relevant subjective probability on average over the four uses and $\bar v$ is measured to within $\eta$, take the lowest and highest possible ratios of nonnegative bid to positive probability in those ranges. Subtract them from the cost, reverse endpoints and intersect with the feasible premium interval. For example, provided $\hat q>\delta$, the lower endpoint before intersection is $c-(\bar v+\eta)/(\hat q-\delta)$. An interval spanning the offered price calls for more information. This analysis requires comparable units of impact. If an active use contributes an unknown amount, we have learned a second moment of stakes. A different stake size can masquerade as a change in frequency.

**Review.** [Both reviews](../assessment.md) distinguish a useful way of recovering a shared fact from a claim that motives are shared. Here we learn chances of use from people's trained judgments and interpret designed price controls. Neither learning a varied practice nor acquiring an independent premium is demonstrated by those controls. The observations work because they refer to the same opportunities and because a tie has a special meaning.
