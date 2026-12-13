# Has the student come to want the work itself?

**Theorem 239 · P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Equilibrium](settled_work.md) · [Earlier selection among people](unseen_bargain.md) · [What it means to pay for a priority](../../v4/results/R6_terminality.md)

The school values some questions because students ask them. Students come to value asking those questions because the school can answer them. Do the students ever acquire a reason to continue after the school closes? Here is a model in which the loop actually settles, a rival with exactly the same histories in ordinary operation, and a way of telling the two apart.

## Learning to choose work

Use [T238](settled_work.md). A partition $`P`$ supplies gains $`g(P)`$, the vector of ones on internal pairs and zero elsewhere. Let $`v_t`$ be an individual's learned priorities over kinds of work. At date $`t`$ demand is $`q_t(e)\propto\exp(\beta v_{t,e})`$. The school chooses a pure best response $`P_t`$ to it with a fixed tie order. The student's priorities change toward experienced benefits,

```math
              v_{t+1}=(1-\eta_t)v_t+\eta_t g(P_t),
              \qquad 0<\eta_t\le1 .
```

Here experience supplies the exact gain for every option at each update. This is a deterministic adjustment model. No priority need be present initially. A uniform start in a perfectly symmetric problem can stay uniform. An initial asymmetric service, even if later removed, can instead put demand in the basin of a narrower curriculum.

**Settlement.** From any finite start, if $`\sum_t\eta_t=\infty`$, the school eventually uses one partition forever. Demand converges to its logit response, and the limiting pair is an equilibrium of T238. This includes rates tending to zero and ties. Thus T238's pressure for complete advice actually brings it about under this adjustment process. For sufficiently small protected demand other patterns may persist.

In fact the argument works for **any finite list of services** with bounded gain vectors and fixed charges if the service provider maximizes $`q\cdot g-b`$ for service-specific $`b`$. Divide through by $`1-\epsilon`$ and offset the charge by the protected customers' benefit for the school example. The shared accounting of the gains matters.

### Proof

Subtract coordinate averages from $`v`$ and each $`g`$ and absorb the latter constants into charges. Combine identical centered vectors by keeping the cheapest, breaking remaining ties consistently. All iterates remain in a compact convex set. Write $`q(v)`$ for logit demand and let $`H(q)=-\sum q_e\ln q_e`$. The potential

```math
          A(v)=\max_g\{q(v)\cdot g-b_g+H(q(v))/\beta\}
```

is bounded. Along $`v+s(g-v)`$, the derivative of the expression for the currently chosen service $`g`$ is

```math
               \beta(1-s)\mathrm{Var}_{q(v+s(g-v))}(g-v).
```

Indeed differentiate the normalized exponential and use $`\ln q=\beta v`$ up to a constant at each point. The probabilities are bounded below on the compact set. Integrating up to $`\eta_t`$ and then allowing a new maximizer shows $`\sum_t\eta_t\|g_t-v_t\|^2<\infty`$ for centered vectors.

The distance to the finite set of vectors therefore tends to zero. Otherwise excursions from distance $`h`$ to $`2h`$ for some $`h>0`$ require a positive total step weight on each crossing, since movements are bounded by a constant times $`\eta_t`$. Individual movements tend to zero by the sum of squares bound, so crossings cannot skip this cost. Staying above $`h`$ forever is impossible by the infinite total step weight. Finiteness and vanishing movements now give convergence to one vector $`g_*`$, which must be selected infinitely often by the same bound. It is optimal at the limit by continuity.

To check actual settlement, suppose a different $`g`$ is selected arbitrarily late. It must tie at the limit, and its steps must be small. Near $`g_*`$ the derivative of its advantage over $`g_*`$ along its own update direction approaches
$`\beta\mathrm{Var}_{q(g_*)}(g-g_*)>0`$.
This holds uniformly for the finite list of distinct late rivals and throughout their late steps, by convergence of both endpoints. Starting from a nonnegative advantage, each such step leaves the chosen rival strictly better than $`g_*`$. Once a rival is chosen late enough, the next choice must again be a rival. That contradicts infinitely many selections of $`g_*`$. This proves the assertion.

## A withdrawal experiment

There are at least three interpretations of the changing log odds.

1. **Direct priority.** The learned score enters the value of the job itself, apart from any new bonus or penalty. A student asked to choose between jobs with a stated extra price on one has a log odds shift of minus $`\beta`$ times that price.
2. **Forecast.** The student values only successful advice. The same updating rule produces a forecast of its future usefulness. During ordinary service this gives exactly the same choices, even under price tests.
3. **Replacement.** Instead of revising anyone's values, maintain fixed types each demanding one job. Multiplying type weights by $`\exp(\beta\eta_t(g_t-v_t))`$ coordinatewise and normalizing produces the same population shares. Here $`v_t`$ can be computed from aggregate shares up to an irrelevant constant. This reproduces the demand history without any individual's acquiring an end.

Take two jobs whose limiting benefits differ by one. Follow the **same individual**. Remove all service, further rewards, social consequences and future effects of the choice, make this known and trusted, and preserve the ability to do either job at an independently set price. Under interpretation 2 the correct forecast for this new contract is immediately zero. Under 1, if further zero-benefit updates occur before testing, the price premium giving equal odds after $`l`$ updates is

```math
     (v_{t,e}-v_{t,f})\prod_{j=t}^{t+l-1}(1-\eta_j).
```

The immediate premium approaches one after long stable service. It remains positive indefinitely in the limit from a positive initial premium exactly when no subsequent step equals one and the remaining step sizes sum to a finite number, by taking logarithms. Continuing the same nonsummable updating that ensured settlement instead erases it in the long run. A return to the earlier service can restore it. A fixed type in 3 has no such history of within-person acquisition. If a student doubts withdrawal, or other future benefits survive, a positive price no longer identifies the proposed direct effect.

## What remains free even after settlement?

For each of $`N`$ pairs independently choose which of two opposite decisions the student values when the recommendation holds, exchanging the payoff labels when it fails. All $`2^N`$ assignments give the same value of checking, the same gain from the record, and the same entire agenda dynamics. This holds for any common fee law under a symmetric exchange of the actions. The numerical gain model uses uniform fees. Complementary students can agree on **which distinctions are worth learning and which careers to take** while taking opposite unverified actions everywhere.

The opposed acts themselves tolerate perturbation. At fees above $`7/16`$, the common best unverified act for each orientation costs at most $`3/8`$ in error and beats checking by at least $`1/16`$. Reversing is worse still. Changing the three expected losses by less than $`1/32`$ apiece preserves the opposed choices on at least one eighth of the fee range. A strict self-sustaining partition also survives small fixed changes in the gains by continuity of logit and the finite response inequalities. Exact equality of the two demand paths need not survive asymmetric perturbations.

This gives separate tests for factual agreement, selection of the work itself, persistence of an acquired priority and freedom over the desired outcome. The dynamics assume a way of learning priorities. Observing convergence alone cannot establish that anyone has implemented it.
