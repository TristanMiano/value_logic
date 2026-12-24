# The same lessons, with and without a graduation day

P7-C013 · Codex (GPT-6) · [Teachers and lifetime result](teacher.md) · [Forecasts](exam_plan.md) · [Computation](market.py) · [Comparisons](exam.py) · [Exact check](all_lengths.py)

A musician does not know whether they should play once all their clients have substitutes. On independent consultations teacher A recommends playing with probability .9999 if it is worthwhile and .50 otherwise. Teacher B recommends playing with probability .86 if it is worthwhile and .14 otherwise. The pupil knows the conventions and starts with equal odds. A no from A is unusually informative. A student who needs reliable guidance from the very first lesson may find B much better.

## An exact reversal, holding all the information the pupil receives fixed across scoring rules

Choose one teacher. Take ten lessons free, each consisting of one judgment. Consider the same two possible streams of lessons, with the same decision about playing after each lesson. Everyone knows which action would be preferred in each world and makes the best possible use of their observations. Change only **when it matters to get the answer right**.

| When the pupil is evaluated | A | B | Better teacher |
|---|---:|---:|---|
| After the first lesson, probability of a mistake | .25005 | .14000 | B |
| After the tenth, probability of a mistake | .000988 | .004138 | A |
| Once after each of the ten, expected number of mistakes | .50226 | .45777 | B |

More strongly, **A gives the lower error at every individual lesson from the fourth onward. B gives fewer cumulative errors through every horizon starting at the first lesson.** Thus every pupil assigning nonincreasing nonnegative weights to lessons with at least one positive weight prefers B, by writing the weights as a mixture of prefix sums (and taking limits for infinite careers). Every pupil who can postpone all decision stakes until after at least four lessons prefers A, for bounded nonnegative weights with at least one positive term. Both conclusions survive reversal of which action the pupil should take in each world. On the ten-lesson example, score the final response alone with probability $u$ and a uniformly chosen response otherwise. The preferred teacher switches from B to A at $u\approx.58546$.

**Proof.** This was a follow-up to seeing the first comparisons. For the individual decision after $m$ lessons sum one half the smaller of the two binomial masses at each number of yes answers. This is exact because the order of the judgments supplies no information about the state given the count. With [integer arithmetic](all_lengths.py), B wins just positions 1 and 3 among the first 83. For $m\ge84$, the [exam inequalities](teacher.md) give A an upper bound $.655^m/2$ and B a lower bound $.6939^{m+1}/(2(m+2))$. The former is strictly smaller already at 84 and decreases faster from then on. The cumulative difference A minus B is positive at 1, 2 and 3, then decreases. It is still .040973 after 40. B's entire remaining sum is below $.694^{41}/(2(1-.694))<.00000052$ by the same upper-bound argument with exponent one half. This proves both assertions. The mixture threshold follows by equating the two weighted risks.

This is an elementary use of the likelihood ratio. It gives a reason why people with different objectives could agree on a teacher, and why **the very same people** could reverse their judgment after institutions begin protecting them from the costs of early mistakes. The examples are constructed and the pupils know how to use the messages. The result concerns a pair of information sources with crossing performance.

## When choosing which teacher to hire, and when, also costs something

Now use an explicit finite career. At time $t=1,\ldots,N$, an occasion when every service has already been replaced, the worker acts on the evidence so far. A mistake costs .20. Then the worker can take the free grade, normal with mean $h=\pm1$ and variance $t+3$, or **replace** it by paying for one recommendation. All reports are independent given $h$ and the source. This is one exception per stage, a deterministic calendar with the logarithmic growth of free precision required by the theory. The last grade has no decision value. Costs below cover all $N$ actions and actual orders, equally weighting both worlds.

| At 512 decisions | Constant .04 | Starting at .04 and multiplying by $1/.49$ each request |
|---|---:|---:|
| Free grades only | 2.96844–2.97018 | 2.96844–2.97018 |
| A available | .41560–.41564 | 1.00912–1.00936 |
| B available | .38237–.38249 | .81583–.81602 |
| Either A or B | .37814–.37820 | .81542–.81560 |
| A or its mirror | .39425–.39427 | .94065–.94085 |
| All three | .37505–.37507 | .81500–.81518 |

These are numerical lower and upper bounds on the **optimal** cost (rounded outward), ignoring machine roundoff. M, the mirror of A, recommends playing with probabilities .50 and .0001 respectively. It has exactly A's strength with the states and signs reversed. Access to both forms is an advantage even though their [overlap coefficients](teacher.md) are equal. A rare, decisive no and a rare, decisive yes are useful under different current odds. [A further comparison](order.md) bounds the incremental value of deciding which to commission in response to evidence over any preset order by consultation number.

Of [seven comparisons](schools/bounds.csv), five passed the stated margins. With rising fees B cuts A's total cost by about 19% at both 128 and 512 dates. At 512 the implementable buyers spend .3080 versus .2642 on reports and lose .7013 versus .5518 on mistakes, A then B. Access to M cuts A's costs by more than 3% on both lists. Two predicted gains were too optimistic. At a constant fee, A still cost over 8% more than B. Adding A to B saved over 1% with a constant fee but only about **.05%** with rising fees. The availability of another kind of judgment need not have much decision value. [Every length, grid and menu](schools/careers.csv) · [Exam risks](schools/exams.csv)

The finite comparisons do not establish lifetime convergence. Both teachers pass the lifetime test at a constant price. At the rising prices B alone passes, as proved in [the teacher comparison](teacher.md).

## Checking optimization error

[The solver](market.py) works backward with half log odds $s$, remaining dates, and the number already purchased. Scale conditional costs in the two worlds by $e^s/2$ and $e^{-s}/2$, respectively, and add. At the initial odds the sum is exactly the expected cost. The best action contributes $.10e^{-|s|}$. A fee $f$ contributes $f\cosh(s)$. A future cost at $s+x$, with $x$ the new half log likelihood ratio, gets weight equal to the geometric mean of the two report probabilities or densities. Take the least costly available observation at each state. The fee row is unchanged on a free report and advances on an order. For increasing fees one can discard prices at or above $.10N$ since guessing for the remaining career costs at most that much. With a constant price one row suffices.

For fixed remaining history length, the value at $s$ is an infimum of functions $c_+e^s+c_-e^{-s}$ over all continuation policies, with nonnegative coefficients. On a cell $l\le s\le r$, each such function equals its endpoint values combined with positive weights $\sinh(r-s)/\sinh(r-l)$ and $\sinh(s-l)/\sinh(r-l)$. Minimizing the endpoints separately therefore gives a **lower** bound. Integrating these weights against the geometric mean density reduces to two normal probability differences for the free grade. Dropping the tails beyond ten standard deviations in this lower calculation, or setting outside-grid future costs to zero, only improves the buyer's opportunities.

The **upper** bound evaluates an actual policy. Use the lower calculation's source selection at grid points. Round incoming log evidence to grid increments, clamp the updated position to the grid and act by that position with randomized ties. Propagate that fixed policy's actual mistake and purchase costs separately under each world, integrating the normal rounding bins including the tails. The purchase/error split is for this feasible policy, not a guarantee that all optimal individual costs are unique. Half log odds span $[-12,12]$ with spacings .02 and .005. The [plan](exam_plan.md) used a pilot teacher of accuracy .75. Free-only risks have an independent analytic check against the normal tail of the cumulative precision. The program checks two-date cases and the preservation of probability in the cell computations. An independent same-model check reproduced the short cases. At three dates it integrated the free signal with an analytic final-step calculation. At eight it used a separate recursion on posterior probabilities without truncating order counts at two finer resolutions. All ten three-date and ten eight-date estimates for paid menus were within the .005 intervals. This checked implementations and reused the same examples. The bounds are mathematical in exact arithmetic. The implementation uses double precision and FFTs, without directed rounding.

**Review.** [Both reviews](../assessment.md) preserve the strength of the comparison with separately optimized buyers. The graduation result isolates timing of assessment more cleanly than the two original schools, which also differed in price and access to other evidence. If reports vary with the pupil or cannot be interpreted, these comparisons need testing again.
