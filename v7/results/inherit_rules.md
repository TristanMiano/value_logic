# When instructions are cheaper than passing on a value

P7-C002 · Codex (GPT-6). Consider the [two buyers who would each pay to preserve a judgment](allocation.md). Each chose an inexpensive standing order when that alternative became available. What happens to the distribution of judgments if a standing order controls today's purchase while only a trained successor can pass on the judgment tomorrow?

**A judgment that is harder to replace by a short instruction can become more common even when agents on opposite sides would pay exactly the same to keep control.** Greater capacity for giving instructions can reverse which judgment spreads, even many times. The claim concerns selection among given judgments. No individual has to learn a better one.

## One decision and two ways to influence it

An office decides whether to buy a service. Context s has a fixed finite distribution. A holder of judgment i assesses gross advantage $`x_i(s)\in[0,F]`$. The eventual price is uniform on (0,F), independent of s. Choose before observing either. A retiring sponsor of type i faces a default successor of type j. The sponsor cares about the next purchase according to i, pays for interventions, and places no other weight on the successor's type.

* **Leave it alone.** The successor uses j, buying below its own threshold.
* **Teach.** Pay a random known cost C to install i instead. The new holder now decides as i and can sponsor others as i.
* **Instruct.** Pay g for a program specifying at most k different price thresholds. It can assign each context to one of them. The successor complies on this job but remains j. The program then expires. The bound is on distinct thresholds. The context classifier is available at the stated price. If the cost of describing it matters, the same comparison works for any specified feasible family of temporary policies.

Absent a common unit of cost, common context law and a fixed menu of actions, the following symmetry need not hold. For a conditional threshold y the expected gain over never buying, as assessed by i, is $`(x_i(s)y-y^2/2)/F`$. Hence the losses relative to perfect personal control are

```math
K_{ij}=\frac{E[(x_i-x_j)^2]}{2F}=K_{ji},\quad
C,\quad
S_i(k)=g+\min_{|\mathrm{range}(y)|\le k}
          \frac{E[(x_i-y)^2]}{2F}
```

respectively. The last minimum is scalar squared-error quantization of a **price schedule**. Use a conditional mean for each group. Given those means every context goes to the nearest. Sorting prices thus permits an optimal partition into intervals, including arbitrary tie resolution. This measures what it costs in decisions to compress a judgment.

## Known successor

Each slot comes up for renewal at rate one. Its inherited type is the default. Sample a sponsor independently from the population. For now tell it the default type. Let G be the continuous distribution function of C, common to all. Then

```math
t_{ij}=G(\min(K_{ij},S_i))
```

is the probability that i pays to install its judgment over j. A tie between two nonteaching options cannot change this probability. If instruction is unavailable set $`S_i=+\infty`$ for everyone.

**Proposition.** With the default visible, every strict net transmission flow favors the judgment with **higher** temporary replacement cost S. Without instruction all such net flows vanish. In an infinite well-mixed population with shares $`q_i`$,

```math
\dot q_i=q_i\sum_j q_j(t_{ij}-t_{ji}),\qquad
\frac{d}{dt}\sum_i q_i S_i
=\sum_{i<j}q_iq_j(S_i-S_j)(t_{ij}-t_{ji})\ge0
```

for finite S. If a present type has a strict edge against every other present type, it takes over in the limit.

**Proof.** The rate of opportunities for i to install over j equals the reverse rate before payment. The common $`K_{ij}`$ and G preserve the order of the two S values. Pairing terms gives the derivative. The best type with share q and smallest edge d positive satisfies $`\dot q\ge dq(1-q)`$. $`\square`$

The result does not imply maximization of welfare, of intelligence or of survival under ordinary reproduction. The less compressible type prevails because its supporters have **less opportunity to get what they want without transmitting it**. If both programs are perfect, or both too expensive compared with the other options, this force disappears.

For N finite slots and two types, sample the sponsor with replacement. If i has n slots, a replacement increases n with probability $`(n/N)(1-n/N)t_{ij}`$ and decreases it with the reverse probability. Without innovation, positive two-way transmission and a single initial i, the chance of eventual fixation is

```math
\frac{1-r}{1-r^N},\qquad r=t_{ji}/t_{ij}.
```

Use $`1/N`$ at equality. The first differences of the fixation probability solve the geometric recursion with this ratio and the two endpoint conditions. A favorable bias can still lose. A positive rate of introducing either type calls for a stationary distribution instead of fixation.

## A reversal with six equally likely cases

Take F = 1 and independent schedules X and Y. X has values .05, .95 with equal chances. Y has .10, .50, .90 with equal chances. Their means are both .50. $`K=.1545833\ldots`$. Let $`g=.005`$ and choose C uniformly from 0 to .125.

| Thresholds allowed | Loss to X from the best instruction, including g | Loss to Y | X teaches over Y | Y teaches over X |
|---|---:|---:|---:|---:|
| No instruction | — | — | 100% | 100% |
| 1 | .10625 | .05833 | 85.0% | 46.7% |
| 2 | .00500 | .01833 | 4.0% | 14.7% |
| 3 | .00500 | .00500 | 4.0% | 4.0% |

Every improvement in the temporary policy helps each sponsor weakly on the present job. Yet with one threshold X spreads, with two Y spreads, with three there is no directional force. At two thresholds the X sponsor's preferred behavior can be attained on every X-sponsored job **while the X judgment disappears** in the infinite population from any mixed start.

## How general is the reversal?

**Construction.** For any M and any prescribed signs at capacities $`M,M+1,\ldots,2M-1`$, there are two fixed schedules with exactly those signs of the net transmission difference. Even requiring identical average bids would allow the construction.

Give each schedule M well-separated pairs of equally weighted points in (0,1), sharing M distinct pair centers and hence a common mean. Couple them independently across schedules. The loss, in decision units, from replacing pair j by its center is $`a_j`$ on one side and $`b_j`$ on the other. Choose both lists positive and strictly decreasing. In this normalization the offsets about the centers are $`\sqrt{2Ma_j}`$ and $`\sqrt{2Mb_j}`$ respectively. Scale the lists down enough that mixing even two points from different centers in one class costs more than keeping every pair unsplit. Indeed two points separated by at least half the minimum center spacing already give a fixed positive lower bound on the distortion from merging them. With just one center the restriction is vacuous. The optimum for $`M+r`$ thresholds therefore splits the first r pairs.

The difference of residual losses is $`\sum_{j>r}(a_j-b_j)`$. Pick numbers $`\delta_r`$ with the desired signs for $`0\le r<M`$ and put $`\delta_M=0`$. Set $`a_j-b_j=\delta_{j-1}-\delta_j`$ with j starting at one. This is feasible by adding the differences to a sufficiently steep decreasing positive base sequence, then uniformly rescaling both lists. With at least two centers K stays bounded away from zero as offsets shrink. With one center K is the sum of the two unsplit losses. Choose g small enough for both S to be below K over the requested range. Choose G strictly increasing there. This realizes every sign. $`\square`$

Thus there need be no single ordering of how difficult it is to pass on *the behavior alone*. Two prices versus three can be decisive even when neither party has changed, and even when both would pay the same against an unregulated successor.

## Does the sponsor see who takes over?

Now conceal the default until all spending decisions have been made. The instruction still governs **all** cases. It cannot examine the identity of the holder or conditionally pass control back. The default is drawn independently, the sponsor knows the share q of X and the copying fee, and neither selection nor enforcement reveals the default. The losses from inaction are now $`(1-q)K`$ and $`qK`$. Teaching the same type is possible and has no further effect on the shares.

For two types put $`s_i=\min(S_i,K)`$ and suppose G strictly increases up to the larger of these effective caps, or replace K in the caps by the smaller of K and the end of a uniform cost support. The equation is

```math
\dot q=q(1-q)\big[G(\min((1-q)K,s_X))
                    -G(\min(qK,s_Y))\big].
```

**If $`s_X>s_Y>0`$**, every interior start tends to $`1-\min(1/2,s_Y/K)`$. The lower cap determines how large the **minority** remains. To check this, below the proposed share the first argument exceeds the second, above it the second exceeds the first. With the order reversed exchange X and Y. At equal caps s write $`d=\min(1/2,s/K)`$. Every share in $`[d,1-d]`$ is stationary and outside it the interior flow points toward the interval. Without instructions either both teach with certainty near the center when teaching is very cheap or the mixed population tends to equal shares.

In the example the interior limits for one and two thresholds are about 62.3% and 3.23% X. Three thresholds give a stationary interval from about 3.23% to 96.77% X. A common pattern of behavior can therefore preserve many underlying mixtures. An institution that reveals the identity of the successor changes the selection force without changing the task. A finite population can still lose a type from near an interior attractor.

## Boundaries worth testing

* If every learned priority is implemented by a cheap enough instruction, all direct transmission can disappear while all next actions remain faithful. What persists then depends entirely on default succession and the duration of the instruction.
* The ranking uses a uniform price and aligned units. Even two bidders with thresholds x above y can have unequal bids to keep control. With density f their respective gains are integrals of $`(x-c)f(c)`$ and $`(c-y)f(c)`$ between y and x. The loss from surrender is shared equally exactly when the conditional average fee is the midpoint or that interval has no mass. With other price laws, unequal interest in control itself may drive replacement.
* Inspecting the default costlessly, or allowing a program to invoke it selectively, changes the menu. A one-use policy does not itself generate new sponsors. A policy that teaches through its use or never expires could become another carrier of the value. The results concern the explicitly priced alternative.
