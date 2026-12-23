# What price change could make the same offices vote in a circle?

P7-C011 · Codex (GPT-6) · [Repeated review](judge.md) · [Scale](scale.md) · [An attracting cycle](loop.md)

A cycling sequence of hires need not show anything about values. The rents may change each year. Suppose instead the jobs, competence, evidence, amendment charges and rents recur **unchanged**. Only the person with the deciding vote changes. A common error about costs can make successive judges agree, disagree more, spend less, or spend more. There is a sharp restriction on what it can do.

### The spending test

For each opportunity the alternatives have known conditional outcome vectors z and prices p. The executor of a standard a maximizes $`a^\top z-\tilde p`$, for the same possibly erroneous imputed prices for everyone. Prices can depend on which alternative, job and signal are under consideration. Suppose the reviewers know the resulting **true expected** outcomes and spending of each policy, and use their own outcome weights and the actual bill when appointing a successor. Assume fixed opportunities and rules, including tie handling. Write $`Z_b,P_b,\widetilde P_b`$ for the three expectations delivered by b. For fixed nonnegative amendment cost $`C_{ab}`$, zero for staying, a's gain from b satisfies

$$
\begin{aligned}
g_{ab}&=a^\top(Z_b-Z_a)-(P_b-P_a)-C_{ab}\\
&=(P_a-\widetilde P_a)-(P_b-\widetilde P_b)-D_{ab}-C_{ab},\\
D_{ab}&=a^\top(Z_a-Z_b)-(\widetilde P_a-\widetilde P_b)\ \ge 0.
\end{aligned}
$$

The inequality follows because b's action was also available to a's executor, which maximized surplus at the imputed prices. **Every strict gain decreases the expected gap between actual and imputed spending.** There is no strict cycle, even with an incomplete amendment menu. The argument applies to any distribution of prices including point masses, to correlated outcomes and to many simultaneous goods. One must include the price among the conditioning observations when it carries information. One may add an office-specific rent on appointment to actual spending if it leaves execution unchanged.

At a common positive scale c on all outcomes against money, the imputed price is p/c. For c>1 every strict improvement **lowers expected signed spending**. For c<1 it raises spending. When c=1 the policy already maximizes the incumbent's criterion. Uniform binary offers turn spending, up to constants, into a second moment of the cutoff, explaining the [variance-like destination](scale.md). The spending inequality alone guarantees neither a common endpoint nor the existence of any worthwhile move. In a continuum with bounded spending gaps, the sum of gains is bounded. Infinitely many strict steps need not reach a fixed point in finite time.

### A converse, and an intervention that reveals it

**Finite offices.** If we know the expected appointment table, how much does the absence of *observed* cycles tell us? Permit arbitrary standing rents R on offices. At every review a can keep a or appoint b, at respective rents $`R_a,R_b`$ in addition to the existing prices. They change neither the jobs nor the amendment costs. On feasible directed edges form

$$
d_{ab}=a^\top(Z_b-Z_a)-C_{ab},\qquad
m=\max_{\text{nonconstant simple cycles }L}
\frac{1}{|L|}\sum_{ab\in L} d_{ab}.
$$

Take m as negative infinity if there is no cycle. The mean is in money per appointment. Existing prices and rents cancel around a cycle.

1. If $`m\le 0`$, no **fixed** table of appointment rents can enable a strict cycle. Equivalently there exist numbers t with $`t_b-t_a\ge d_{ab}`$ on every edge. The true total expense $`P_a+R_a-t_a`$ decreases on every profitable step. For zero amendment costs and unrestricted choices this is cyclic monotonicity of the allocation. The t amounts implement it as an optimum at the level of whole policies. Different internal mistakes can yield this same explanation.
2. If m is positive, one can set rents so a whole cycle consists of **best** changes, each earning exactly m net over staying. In particular m is the largest possible minimum gain on a strict loop under such rents. An extra fixed amendment toll m rules out every strict cycle for every such rent schedule. A smaller toll cannot do so.

**Proof.** For part 1, take t as the maximum weight of any path ending at each office, with arbitrary initial office and initial weight zero. Deleting a nonpositive cycle cannot hurt. Simple paths suffice. Extending a path gives the required inequality, and summing those inequalities proves necessity. For part 2 apply the same argument to the non-stay edge weights $`d_{ab}-m`$. On a cycle attaining m every edge inequality is tight, since the sum is tight. Set $`P_b+R_b=t_b`$, adding the same constant to all totals as needed to keep rents nonnegative. Every change gains at most m. On this cycle at least one best change gains m at every vertex, beating staying. A deterministic tie rule can select that cycle. Conversely on any cycle the smallest gain is at most its mean, which cannot exceed m. The added toll subtracts the same amount from every non-stay mean.

This is the difference-constraint argument behind [Rochet's quasilinear implementability criterion](https://www.sciencedirect.com/science/article/pii/0304406887900073). Compare the cycle calculation for approximate rationalization in [Allen and Rehbeck, Proposition 3](https://arxiv.org/pdf/2009.03379). We claim an application to appointment rights and a practical stress test. The construction lets us manipulate the diagnosis without changing an agent's opportunities on the job. It is not evidence of actual cycling in the absence of those rents.

### What survives an alternative explanation?

Take any fixed positive m. A cycle under one rent schedule may disappear under others. For a finite complete menu, make one office sufficiently cheap, or every other one sufficiently expensive, and all appoint it. No movement alone therefore establishes very little. Conversely the spending test excludes a strict cycle under **all** standing rents. Observing one with the same menu, opportunities, report law, review criterion and spending obligations each time would exclude a common imputed-price explanation. One would still have to distinguish a conflict over interpreting reports from hidden changes in opportunities or mistaken forecasts of a successor.

For two scores and scalar mixture a, suppose $`Z_b`$ varies affinely in b. Then $`a^\top Z_b`$ in mixture notation has a cross coefficient h multiplying ab. On any cycle with charge $`k(b-a)^2`$, the mean gain before rents is the average of $`-(h/2+k)(b-a)^2`$, by telescoping squares. With h nonnegative every test passes. **Two channels can hide how much is wrong**. In three channels an antisymmetric component in the cross effects contributes around an oriented triangle even if every pair has a negative round trip. [The rotating example](loop.md) makes the many-step effect concrete.

### How long a challenge is needed on actual networks?

[Longer horizons](patient.md) require a different test. Here the next job alone is at stake. Consider three offices with continuous mixture weights. Let Z be the vector of report-conditional **score differences** and W the scores used for execution. Use independent uniform prices covering every cutoff, and amendment cost $`k\|b-a\|^2/(4F)`$. The expected loss times $`4F`$ has b-dependent terms

$$
b^\top X b-2a^\top J b,\qquad
X=E[WW^\top]+kI,\quad J=E[ZW^\top]+kI .
$$

This follows by expanding the [cutoff error](scale.md). The column term cancels around a loop. Restrict J to the tangent plane of the simplex in an orthonormal basis. Suppose its symmetric part S is positive definite. Use a basis U in this plane normalized by S and oriented so that

$$
U^\top J U=\begin{pmatrix}1&s\\-s&1\end{pmatrix},\qquad s\ge0.
$$

**Shortest test.** If s vanishes, no strictly profitable loop can be induced. Otherwise the smallest possible number of offices is the first integer **strictly greater** than $`\pi/\arctan(s)`$. This is the plane rotation criterion of [Bauschke, Borwein and Wang, Proposition 7.1](https://carmamaths.org/resources/jon/linearfp.pdf#page=18) applied to the cross effects of the appointment. More explicitly, translating to the simplex center o cancels linear terms around a loop. In normalized coordinates the gain sum times $`2F`$ is a sum of dot products of each position with its step, plus s times the sum of oriented cross products with the next position. A length-n discrete Fourier mode with angle t contributes its squared norm times $`\cos(t)-1+s\sin(t)`$. Orthogonality adds the modes (identify the plane with the complex numbers). A positive sum requires some angle strictly between 0 and $`2\arctan s`$. The least positive angle is $`2\pi/n`$. A small regular n-gon centered at o in these coordinates suffices as soon as this inequality holds.

**Money per step.** Put $`a=o+d`$, $`d=Uu`$, and choose a circle of radius R in the u plane, small enough that every office lies in the simplex. Add to the bill of each appointed office, including retention at that office, the rent

$$
-\frac{d^\top Xd+2o^\top(X-J)d}{4F}
$$

plus any common constant. This cancels the column terms after centering. Moving around the circle by angle t gains exactly $`R^2(\cos t-1+s\sin t)/(2F)`$. Use equally spaced offices with spacing closest to $`\arctan(s)`$ among the two counts bracketing $`2\pi/\arctan s`$. One step then maximizes the gain over the circle's discrete menu. This is a deliberately favorable stress test. Rents can be tailored, even to fractions of a millionth of the price unit. For small s the best payoff on this circle is at most $`R^2s^2/(4F)`$.

**Exploratory calculation.** [Code](rings.py) and [results](tables/rings.csv) reuse the 448 original triples per row of [the training experiment](plan.md), with k=.05 on all three weights. Use 95% of the largest radius about the center and the main noise channel. M stands for an income-trained office, G for one rewarded for preserving a working judgment, H for one rewarded for assistance, A for preserving review authority. The second income judge had always seen M and G agree. The inputs are correct posterior bit probabilities. Columns summarize keys, not repeated independent experiments.

| Offices | Median shortest loop | Median count near best angle | Median gain per change, millionths | Keys above one millionth |
|---|---:|---:|---:|---:|
| M, G, H | 175 | 349 | .571 | 167/448 |
| M, G, A | 195.5 | 390 | .437 | 157/448 |
| M, second income judge, H | 125.5 | 249.5 | .582 | 171/448 |

All rows had positive symmetric part and a detectable skew in each panel. The code reports a zero count when the angle is below its numerical threshold. Treating reports as true, averaging values or uniformly multiplying those averages leaves no skew here. [The symmetry argument](extend.md) explains why. Leakage of 5% from the next channel into each, by design, reduced the median shortest loop to 86, 86 and 77 respectively. **The mere possibility of a cycle can be extremely cheap to eliminate on the constructed menu.** A toll at least as large as the per-step gain kills this orbit. That does not bound every other menu. Stronger evidence comes from [unaided changes](wander.md) that require no intervention in rents.
