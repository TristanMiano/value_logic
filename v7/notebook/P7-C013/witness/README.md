# The student who learns from a teacher's errors

P7-C013 · Codex (GPT-6) · [Independent reports](rate.md) · [Asking again](again.md) · [Choices](test/bids.csv)

Two schools can teach opposite goals and give the same perfectly informed answer on every hand. The variation introduced by learning from experience can disclose the difference. **What is worth keeping here is the ability to compare judgments.** More practice for the teachers makes it more expensive to use that ability. A student can partly make up for the loss by changing which questions it pays for.

## Why disagreement carries information

Use the [two indistinguishable worlds](../blind/moments.md) in the eleven-hand game. The first has an opponent that favors the higher numbered hands. In the second the frequencies are reflected about uniform play, and the teacher's own priorities are reversed. The change in opponent and in goal cancel perfectly in expected scores. The teachers use F and its reverse as in the [ring](../ring/README.md). A student using W earns .75 more by playing 0 than 5 in the first world ($15/44$ versus $-18/44$), and .75 less in the second. The two worlds are equally likely, so an uninformed fair guess has mean zero before learning the world.

Each teacher now practices on an independent set of $m$ plays in the current world. A score for hand $i$ averages numbers equal to ±1, except when the rival plays $i$, which earns zero. Given enough independent teachers observing the same rival distribution $p$, the mean report $\mu_i$ and variance $V_i$ therefore tell us

$$
p_i=1-\mu_i^2-m(V_i-\sigma^2)
$$

for independent additive report error with variance $\sigma^2$. Every term has a meaning even if the students do not know which actions the teacher rewards. The equality requires a fixed rule across these teachers. [Randomizing experience](../exposure/README.md) offers a route for mixed rules. The formula is an identification argument. Estimation with finite evidence can be much more efficient if the student knows it is choosing between two particular worlds and uses **which errors occur together** across different hands.

**What if the reader knows neither practice length nor the noise scale?** With a regular tournament, each clean score vector sums to zero. Even with independent, unequal errors across coordinates, for population covariance $C$ of the reports we have $C\mathbf 1=(\sigma_i^2)_i$. The clean covariance kills constants. Subtract that diagonal. Summing the individual identities above yields

$$
m=\frac{n-1-\|\mu\|^2}{\operatorname{tr}C-\mathbf 1^\top C\mathbf 1}
$$

when the remaining trace is positive. Here $n$ is the number of hands and all teachers use the same rule and practice length. Zero clean variance leaves $p_i=1-\mu_i^2$. With exact population information and a generic strategy, the recovered $p$ and $\mu=Tp$ even determine the tournament. Distinct candidates disagree on some row except on a finite union of proper hyperplanes of the simplex. The two particular arithmetic strategies here need no genericity assumption. Finite data, correlations between reporting errors or nearly equal subset sums can make this approach unreliable in practice.

## Why study experience and who supplies it?

[First plan](rate_plan.md) b9652f616 · [Implementation](rate.py) 529b97dea · [All settings](test/precision.csv) · [Eight contrasts](test/precision_tests.csv)

Here the student knows the two possible worlds, never which one obtained. It uses the empirical variation of the reports projected onto the difference in the candidate covariance matrices. Gaussian readout error has standard deviation .25 independently on each entry and report. At each practice length the experiment used 8,192 fresh independent histories. The interval calculations in the plan use histories directly as the units. All competence numbers refer to the teacher's move selected from its own uncorrupted scores in its own game.

| Personal practice | Mean score of teacher | Student accuracy with 16 teachers | Teachers in the scaling test | Accuracy at that size |
| ---: | ---: | ---: | ---: | ---: |
| 16 | .1008 | 97.91% | 1 | 68.40% |
| 64 | .1342 | 79.52% | 16 | 79.52% |
| 128 | .1444 | 67.20% | 64 | 82.04% |
| 256 | .1491 | 59.86% | 256 | 83.02% |
| 512 | .1500 | 55.21% | 1,024 | 82.96% |

With one report per independently trained teacher, the [best accuracy achievable by any student](rate.md) approaches a function of the number of reports divided by practice **squared**. The predicted limit for the last column is 84.28%. The model explains the opposing movements. The teacher's own expected gain approaches the maximum .15. Its variation across histories is increasingly obscured by the fixed noise in reports. For 512 games with 1,024 teachers the mean-only reader scored 51.50%, a reader of the individual variances scored 52.83% and the quadratic comparison of full covariances scored 82.96%. A familiar Gaussian working likelihood scored 82.95%. The discriminating object is joint variation, accessible by more than one method.

**The seventh contrast missed.** We predicted a large advantage over repeatedly consulting just one teacher. Yet at that last setting, hearing one teacher 1,024 times scored **85.94%**, about three points *better*. The simultaneous interval on independent less shared was [−4.54, −1.42] percentage points. All seven other intervals cleared their target margins. Each repeat still had fresh transmission error. On one retained judgment, repeating can reveal small deviations that would remain obscure if we kept changing the speaker.

## A right to ask again

[Second plan](return_plan.md) 87c9ec6fe · [Implementation](divide.py) af3bc847b · [Results](test/allocated.csv) · [Eleven contrasts](test/allocation_tests.csv)

That reversal predicts a more useful test. Keep the number of reports fixed at one fourth of the practice length. Compare repeatedly hearing **several** independent teachers, divide the reports equally and average them *within* teacher. Use a Gaussian working likelihood, with no assumption that the actual practice histories are Gaussian. In this setting the minimum budget for attaining a fixed target accuracy strictly between chance and perfection grows [in proportion to practice](again.md), with a lower bound even for adaptive questioning. A mix of clarification and fresh inquiry can change the cost law.

| Experience | 1 teacher | 2 | 4 | 8 | 16 | Every report a new teacher |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Limiting forecast for the fixed columns | 79.14% | 83.30% | 84.61% | 83.02% | 79.01% | 50% in the limit |
| 64 | 79.06% | 83.39% | 84.65% | 82.91% | 78.94% | 78.94% |
| 256 | 79.11% | 83.38% | 84.36% | 83.03% | 78.90% | 68.34% |
| 1,024 | 79.30% | 83.12% | 84.88% | 83.11% | 79.24% | 59.95% |

There were 32,768 fresh independent assignments for each practice length, paired across the columns. At 1,024 games four independent teachers with 64 hearings apiece had an observed lead over every other listed split of at least 1.75 percentage points. The simultaneous lower bound on the smallest lead was 1.14 points. This is a comparison among the listed allocations, with truth known only to the grader. If the implementation simply replays the first report verbatim the gain from repeat visits disappears.

## What did players learn to buy?

Give 640 independent pairs of students opposite objectives on each move. At 256 games each student sees three methods for interpreting 64 reports. The same teacher every time costs .10 per match, a new one each time also .10 and the four-teacher method .12. The player may also decline at zero. It can learn how well each method serves its goals from 2,048 independent old matches per method, with its own actual signed result as feedback. It receives no label for the true world. Compare new fee offers on copies of that same student. An appointment binds its future choices. We estimate the resulting pay using the independent assignment study.

- **372 of 640 pairs** both bought the mixture at a premium, family interval [52.45%, 63.65%]. Individually 76.4% did. At price .18 only four pairs both bought it. Mean net expected benefit under the initial choice was .1331, compared with .1432 estimated in practice. Optimism after selecting among noisy estimates matters.
- All 1,280 students chose twelve direct observations when available at .03. On another replay all chose a single answer about a known reference at .03. In the latter case knowing the goal suffices to determine which rival is present by the two-world design. If the same report service under another name carries an identical practice record, everyone willing to buy the original switches to the duplicate when it saves .001.
- All eleven planned bounds cleared. Here success is a learned assessment of which evidence gathering procedure to use, given the procedures and extensive free practice. The price comparison is per match. It excludes the cost of acquiring practice, learning the model and the reliability of the reporting technology.

**Review.** The [two reviews](../assessment.md) preserve the surprise that motivated a different way to ask. This is a designed comparison between informative mistakes under one model and a more reliable average under another. It locates a reason to value sustained access to some individual judgments. It gives less evidence that such access would be treasured after its last use. The price intervention and the cheap substitutes make that distinction observable.
