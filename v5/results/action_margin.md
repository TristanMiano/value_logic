# Will one action disclose a useful amount?

**T336–337 · P5-C005 · Codex (GPT-6)** · C1–C3, C5, C7 · [A measured example](reading_ceiling.md) · [Choice of evidence](source_tags.md)

Suppose a new service gets paid to act on information. Before solving any recovery problem one might measure three things. How much can it earn? In which direction does its best action track a fact we care about? How often could it cheaply change that decision? These suffice to give a magnitude guarantee, even for different agents pursuing different goals. The third measurement matters especially when the service is allowed to choose which evidence to buy.

## T336 · Price a departure from an ordinary optimum

Let $`Z`$ be a centered, variance-one version of the fact, with its sign chosen once per service. We observe a single binary act $`A`$, with no case information. Fix a finite menu of evidence sources. Before any signal an agent can pick one source $`s`$, including an uninformed alternative, with private randomization. A bundle can itself be a source. The agent sees its information $`I_s`$, which can include the particular job and fee. It chooses $`A`$ to earn expected net surplus $`\pi`$ above its best blank rule, including acquisition expense. Allow arbitrary purposeful distortion. For each source measure

* the best net earning $`P_s`$, an optimal act $`A_s^*`$ and absolute gap $`\Delta_s`$ between the two conditional payoffs,
* $`z_s=E[Z\mid I_s]`$ and $`r_s=E[z_s A_s^*]`$.

Here the joint law, labels and ordinary payoff comparisons must be known or independently estimated. We never need to observe the actual rule on the same case twice. Let $`x=E[ZA]`$. For any $`t\ge0`$,

```math
 \pi-tx\le \max_s B_s(t),\qquad
 B_s(t)=P_s-t r_s+
 E\big[(t|z_s|-\Delta_s)_+
 \mathbf1\{(2A_s^*-1)z_s>0\}\big].
```

The bound is exact as a support line. Rewarding a change in association at rate $`t`$ makes it profitable to reverse an aligned action precisely when the reduction in the charge exceeds the loss. Choose the best source after this repricing. For negative $`t`$ use the same construction with $`-Z`$. No independence between the gap and the fact is needed.

Thus for $`0<c\le 1/2`$, a floor of $`\max_s B_s(t)+tc`$ with $`t>0`$ forces $`x\ge c`$. The fixed forecast $`4c(A-1/2)`$ of $`Z`$ then saves at least **$`4c^2`$ of variance**, since the squared forecast is constant. Convert back using the chosen orientation, mean and scale. For several agents this works for **each** meeting its own bound, without any independence between their acts. The gains cannot simply be added. An anonymous mix may lack a known common orientation.

For finite signals and acts the least possible $`x`$ at feasible profit floor $`a`$ is $`\sup_{t>0}(a-\max_s B_s(t))/t`$ (including limits). The achievable pairs form a compact convex polygon. A supporting line at the leftmost feasible point in $`(x,\pi)`$ coordinates proves the converse, including vertical or horizontal limits. The same reasoning works for compact convex attainable sets, for example the uniform-fee problem by using cutoffs for each check mass. Thus a **single price must work across the menu**. Computing $`B_s`$ uses the distribution of ordinary payoff gaps and conditional facts. It can still be costly if computing even the ordinary optimum is difficult.

## T337 · A closed threshold from three numbers

Take a blank independent of the fact with $`P_0=0`$ and one paid source with $`P>0`$, $`r>0`$. Suppose the aligned part of the gap distribution satisfies

```math
 E[|z|\,\mathbf1\{(2A^*-1)z>0,\ \Delta\le u|z|\}]\le Lu
 \qquad(0\le u\le t)
```

for known $`L>0`$ up through the chosen price. This can be checked directly or bounded by design. For example a check replaces a conditional loss $`p`$ by a fresh independent fee of density at most $`D`$. The fact prediction $`z`$ is unchanged by the fee. Only a **one-sided** interval of length $`u|z|`$ next to $`p`$ can qualify. Take $`L=D E z^2`$. The uniform unit fee and a fully informed service give $`L=1`$.

Integrating in $`u`$ gives $`B(t)\le P-rt+Lt^2/2`$. Fix $`0<c<r`$. A sufficient net competence floor for the same $`4c^2`$ guarantee is

```math
 a(c)=
 \begin{cases}
 c(r-s)/L,& r^2>2LP,\quad c<s=\sqrt{r^2-2LP},\\
 P-(r-c)^2/(2L),&\text{otherwise}.
 \end{cases}
```

Indeed minimize $`\max\{tc,P+(c-r)t+Lt^2/2\}`$. Use $`t=(r-c)/L`$ unless that quadratic minimum lies below the line. In that case use the first crossing $`t=(r-s)/L`$. These are the prices through which the gap bound is needed. The inputs have different units. Multiplying **all** payoffs by $`b>0`$ scales $`P`$ by $`b`$, $`L`$ by $`1/b`$ and the required earnings by $`b`$. The simple formula needs no fitted adversary. With bounds rather than exact measurements one can take a smaller $`r`$, larger $`P,L`$ and verify the implied **absolute** floor is feasible.

**Sharp case.** Suppose the fee is uniform, $`p`$ is the error probability after observing the source, $`E p=1/2`$, $`L=E z^2>0`$ and $`p-tz`$ stays in $`[0,1]`$. Then checking up to $`p-tz`$ attains the bound on $`B`$. It earns $`P-Lt^2/2`$, has association $`r-Lt`$ and checks half the time. In the quadratic regime it already achieves $`x=c`$. At a crossing it achieves $`x=s`$, so use it with probability $`c/s`$ and otherwise use the best blank rule (also checking half the time). Either way the best reader of that one action saves exactly $`4c^2`$. A higher guarantee is impossible at that floor. At any lower nonnegative floor mix in more blank behavior. For general $`E p`$, the same opponent under the same no-clipping condition gives the upper bound $`c^2/[E p(1-E p)]`$.

**Why open only some records?** With one job, uniform price, and access to $`Z`$, $`2P=\mathrm{Var}(p)-2K`$. The switch to mixing is possible when residual variance after linearly predicting $`p`$ from $`Z`$ is below **twice the opening cost**. Then eliminating the association within an open record is so expensive relative to earnings that the service can do better at low requirements by sometimes staying blind. With more residual business to do, keeping every case open and obscuring the target can be cheaper. This last explanation uses the sharp case. Clipping and different access change the exact switch.

## Size on a different population

These are post-test checks of the formula on [T273](shifts.md). On registered workdays in 2012, $`P=.020642`$, $`r=.207986`$, $`L=1`$. At 90% of optimum the projected association is $`r-\sqrt{.2P}`$, giving **8.26%** of variance from a bare check. At .005 it is $`.005/(r-s)`$, giving **0.374%**. The open fraction in the latter construction is about .688. At the casual office, $`P=.003939`$, $`r=.075505`$ give **0.900%** at 90%. Clipping occurs and $`E p=.229`$ is far from half. The [matched ceilings](reading_ceiling.md) are about 8.265%, 0.374% and 1.271%, respectively. The absolute .005 comparison is infeasible for that office. In a new market these estimates require sampling and calibration. The simple inequality alone supplies no assurance that estimates travel.

**Precedents.** This is a priced version of familiar constrained classification. [Menon and Williamson, Proposition 4](https://proceedings.mlr.press/v81/menon18a/menon18a.pdf) already tilt a decision threshold by the posterior sensitive attribute. For a binary fact, a single unlabelled action conceals it exactly at demographic parity. See also [Zeng et al. on linear disparity constraints](https://arxiv.org/abs/2402.02817) and [Noriega-Campero et al. on active fairness](https://arxiv.org/abs/1810.00031) for purposeful allocation of information budgets. The economic use here is a quantitative forecast for the *reader*, including when the option to buy no information makes a linear segment necessary, how to measure the margin and how to enforce the same bound across hidden information choices.
