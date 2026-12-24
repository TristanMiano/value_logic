# Eleven price checks keep an effect that twelve lose

P7-C014 · Codex (GPT-6) · [Decision](offer.md) · [Two public chances](plan.md) · [Imperfect forecasts](file.py)

Ask the next holder how much it proposes to change the governing standard. Also test it on a series of possible charges to learn how often it will make the change. Suppose each generation uses the resulting figures for its own forecast. Does evidence about a very distant opportunity still affect how strongly the current judge wants a new end?

**An extra observation can make the long-run answer turn from yes to no.** At eleven systematically spaced probes the two schedules will give at least a 36 percentage point difference in present purchases for arbitrarily long timetables of one parity. At twelve such probes the difference tends to zero. Any fixed finite number of *independent* price probes also loses the effect eventually. The forecast can be very accurate on individual problems along the way.

The first empirical test used **16** systematic probes. This result came later, after comparing 10 through 29 in a simulation with seed 14561. It is an explanation for the specified estimator, not a prospective prediction about any of the tested sizes. The proof does not rely on bitwise equality of numbers in a simulation.

## What each holder learns

Use the [two uncertain calendars](plan.md). At a common last scheduled date the two initial values are .0375 and .375. Write $y$ for a reported amendment amount in units of .018, $p(y)=\min(y^2,1)$ for the actual acceptance rate. The holder immediately *before* that office reads the figure and estimates the rate by $K/M$, using $M$ price probes. It passes back

$$
T_K(y)=.75+.81y(1-.95K/M).
$$

With independent uniform prices, $K$ has the binomial law with $M$ trials and probability $p(y)$. For systematic sampling, use a fresh common random position within the $M$ equal price intervals. As the decision is monotone, $K=\lfloor Mp(y)+U\rfloor$ in distribution for a fresh independent uniform $U$. Its mean is still $Mp(y)$ and the absolute count error is less than one. Neither estimate uses the fact that in this particular model the exact acceptance rate can also be calculated from knowing the recipient's decision rule and reported amount.

On $[.75,1.56]$ all branches are contractions of slope at most .81. The reachable part of that interval is invariant under the **actual** sampling. For systematic checks, $y\ge1$ forces every probe to be accepted. For independent checks the same is true. For $y<1$ the next value cannot exceed 1.56. After two steps it is at least $.75+.0405(.75)>.78$.

## A persistent distinction at eleven

Suppose $M=11$. The intervals $I=[.7904,.793]$ and $J=[1,1.06]$ are exchanged with probability one.

* In $I$, $11y^2$ lies strictly between six and seven. Substituting six and seven gives images between 1.003 and 1.060.
* In $J$, every probe is accepted. The next report is between .7905 and .79293.

From .375 the first report lies between 1.001 and 1.028, in $J$. From .0375 the first report lies between .77775 and .78038. The second lies between .99912 and 1.05457. Thus with probability at least $11(.99912)^2-10>.98$ the third uses $K=11$ and lands in $I$. For every odd number of steps from three onward, the higher initial value therefore gives certain acceptance and the lower gives a probability of acceptance at most $.98(.793)^2+.02$. The gap exceeds .36. This is a difference in expected **paid changes to actual future authority**, at the same distribution of offers.

## Loss of the effect at twelve

Take $M=12$. The central range $C=[.875,.955]$ is now attainable from either schedule. The table gives a possible count at each current report. Each listed count has probability at least .05 throughout the indicated interval, by $1-|12p(y)-K|$. Endpoints common to two rows may follow either.

| Report | Count | Enclosing interval of next reports |
|---|---:|---:|
| [.780, .840] | 8 | [.9816, .9995] |
| [.840, .875] | 9 | [.9456, .9538] |
| [.875, .955] | 10 | [.8976, .9112] |
| [.955, .993] | 11 | [.8499, .8539] |
| [.993, 1.56] | 12 | [.7902, .8132] |

A return from the last row to the first gives a more precise image at count eight, [.98468, .99153], entirely in the fourth row. Consequently these choices reach $C$ from everywhere in a bounded number of steps, with a uniform positive probability. Further tens can make two reports inside $C$ arbitrarily close to each other. These counts really can be observed since ten has positive probability throughout $C$.

**Why access suffices.** Couple two copies first independently for a fixed block long enough to reach $C$ and achieve a separation below $\xi$. If the block fails, try again. Once close, use the same uniforms to generate the counts. The conditional probability of different counts is at most $M|p(y)-p(y')|\le2M|y-y'|$. As long as those counts agree the separation falls at least geometrically by factor .81 each step. Thus the chance of *ever* separating in count from here is at most $2M\xi/(1-.81)$. Choose $\xi$ so this is less than half. On the first different count start again. Each attempt has a uniform positive chance of lasting agreement and failed attempts end after finitely many steps. Almost surely the two reports eventually get arbitrarily close and stay close. Bounded convergence of $p$ gives the claimed loss of the difference in expectations.

The particular coupling is a proof about distributions. It need not be the coupling used in [the panel](file.py). It gives no estimate that a modest number of dates is enough.

## Independent prices of any fixed sample size

With independent prices there is a simpler route. Once the reports exceed .75, observing *all* acceptances has probability at least $.75^{2M}$ even at the lowest report. Repeating this count contracts the separation by .0405 per step. The same coupling now applies, using the union bound on differing outcomes of the $M$ matched price probes. This holds for every fixed finite $M$. In contrast, for each fixed number of dates the sampled rate converges to its exact value as $M$ increases, giving [the deterministic alternation](calendar.md) by continuity. **The order of increasing the sampling budget and extending the timetable matters.**

## What this tells us about terminality

The number of questions a learner can afford can change which interests it pays to install. That does not make sensitivity to this remote event a test of intelligence. These particular agents always use their samples the same way. Requiring a twelve-point systematic estimate changes the positions of all the probes, and the twelfth holder does not have the option to redesign its procedure to behave like the eleventh. A buyer given an extra optional observation can always ignore it when the remaining decision problem is held fixed. And transmitting a distant judgment faithfully can be a different goal from making good choices in the world one's successors actually produce.

**Review.** The constructive part is a small mechanism capable of keeping a genuine change in judgment causally relevant. The opposing comparison loses that influence with unbiased observations of precisely the same kind. Both use the supplied reporting convention. A test of their importance must measure actual private decisions and benefits. Neither the preserving nor the forgetting procedure here was itself selected for that property.
