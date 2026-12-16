# The missing term in an evaluation of the next judge

P7-C002 · Codex (GPT-6). In the [historical selection experiment](succession.md) the officials can put more or less weight on the measured consequences of each option. When will giving those consequences full weight improve long-run performance? The answer involves a correlation that the assessor has a reason to measure.

Consider the last increment towards perfect **one-job** scoring. The direct gain can be second order in the size of the increment while its effect on who the future sponsors are is first order. A short evaluation can therefore get the direction wrong. The [free signal example](preserve.md) separately treats genuine additional information. Here the change concerns **how much a judge credits known performance**.

## A local sign test

There are N offices, $`N\ge 2`$. Use the visible-default protocol of [paid transmission](inherit_rules.md). With probability $`0<\mu<1`$ replace the target's judgment by an independent equal draw instead of arranging sponsorship. The new draw decides that job. Otherwise a random sponsor can leave the existing type in place, teach its own for cost C uniform from 0 to B, or pay for its own fixed temporary instruction. All actions are evaluated under a common true service schedule R. Normalize the price range of the activity to [0,1]. The true loss of rule z including a fixed cost g is

```math
L(z,g)=E[(R-z)^2]/2+g.
```

Only differences matter. Each sponsor blends its own scoring of the options with weight $`\alpha`$ on true scoring. Equivalently replace R in loss **differences** by $`(1-\alpha)x+\alpha R`$ for sponsor schedule x. Hold the available instructions and their thresholds fixed. The question concerns $`\alpha`$ near one.

Call the better permanent assessor A with schedule x and the worse one D with schedule y. Let $`L_A<L_D`$ be their true losses before intervention. When A sponsors D write z,g for the better of leaving y and giving A's temporary instruction, measured on actual outcomes. Assume all nonteaching comparisons strict at one and

```math
0<L(z,g)-L_A<B .
```

There is thus a positive, unsaturated probability t that A installs itself over D. No other match changes a type through payment near one. Let n be the number of A offices. Write $`\ell_n`$ for true expected one-job loss at full credit conditional on n, including the costs and the outside draws, and $`\pi`$ for the stationary distribution there. Define

```math
H_n=\sum_{j=0}^{n-1}
     \frac{(1-\mu)j/N}{\mu/2+(1-\mu)t j/N}.
```

**Proposition.** For stationary true loss J,

```math
J'(1^-)=
\frac{E[(R-x)(x-z)]}{B}
\mathrm{Cov}_{\pi}(\ell_n,H_n).
```

If replacing D offices with A weakly improves current performance and strictly improves it somewhere, the covariance is negative. In that case the last increment toward full information on realized payoffs **hurts** in the long run precisely when the better assessor overstates its advantage in the direction in which it would change the fallback, with the zero-derivative case left open for higher orders.

**Proof.** With A sponsoring D, the full-credit advantage of teaching before the fee is $`L(z,g)-L_A`$. Subtract the same difference using x as the criterion. The result is $`E[(R-x)(x-z)]`$. This divided by B is the derivative of the teaching probability at one. In the reverse match teaching is strictly inferior to leaving A. Teaching over one's own type never pays a positive fee.

At any fixed n the derivative of true current loss is zero. Only the cutoff for teaching over D can move. At probability u the conditional expected loss on that match is

```math
L(z,g)+u(L_A-L(z,g))+Bu^2/2.
```

Its derivative vanishes at $`u=t`$. For small changes in weighting the exact excess loss there is $`B(u-t)^2/2`$.

For $`q=n/N`$, the upward probability in n is $`(1-q)(\mu/2+(1-\mu)tq)`$ and the downward one is $`q\mu/2`$. The ratio of consecutive stationary masses equals upward over the next downward probability. The log derivative of their unnormalized product with respect to t is $`H_n`$. Normalizing subtracts its mean. Differentiate the stationary average and combine the two calculations. The covariance sign follows by pairing two independent draws. $`H_n`$ is increasing apart from the first tie and all masses are positive. $`\square`$

If the teaching chance is locally constant at zero or one and all other comparisons strict, the derivative vanishes. At a boundary one must check the one-sided changes directly. For a sign of the local covariance without computing the whole chain, let $`a,b,c,d`$ denote current losses on sponsor and target AA, AD, DA and DD respectively. The sponsorship component is

```math
a q^2+(b+c)q(1-q)+d(1-q)^2.
```

It is decreasing when $`2a\le b+c\le2d`$, strictly somewhere unless all three terms coincide. The random replacement component is constant. A good temporary program held by D can invalidate the ordering. The covariance formula still works.

## What to measure

The first factor asks whether the cases in which A **changes** a decision are also the cases in which it overestimates the payoff in that direction. Calibration conditional on x forces this factor to vanish when z is just a grouping of x. It need not do so when z brings other evidence. The second factor asks how much keeping more such assessors matters in the future. It depends on how often each can teach and how readily temporary policies substitute for it.

A remedy can put full weight on the physical evidence **and** credit the future change in opportunities. It need not entrench an error in order to defend a competence. The [explicit two-office policy](preserve.md) illustrates that stronger solution.

## How often in the historical replays?

The [derivative audit](../notebook/P7-C002/sensitivity.py) covers 96 rooms at width 16 in each of eight site and role combinations at four instruction limits. Among the [3,072 combinations](../notebook/P7-C002/sensitivity.csv) the last local increment has the following directions.

| Effect of raising weight toward one | Combinations |
|---|---:|
| Stationary loss rises | 1,515 |
| Stationary loss falls | 463 |
| No local effect | 1,094 |

In 1,959 of 1,978 interior cases the covariance was negative. Two initial first-order numerical checks missed an absolute tolerance of .0001 in derivative units divided by the local teaching ceiling. The slopes were steep. A second-order one-sided difference using a common step of one millionth and twice that step, evaluated independently from the original fee comparisons, agrees throughout to that tolerance. This checks the derivation against the actual model and does not provide independent evidence on other populations.

The finite increase from .75 to 1 raises loss in 1,452 cases. Of these, 1,354 were also locally adverse. Only 293 of the 3,072 finite changes increase loss by more than 1% of the local teaching ceiling. These are repeated interventions on the same trained estimates. The counts weight cells of this grid equally. They do not estimate a reference frequency in society.
