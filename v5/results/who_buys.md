# How many future customers will pay to check a judgment?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C5. Mathematical model with an exact break-even calculation. [Observational twins](one_assignment.md) · [Numerical reproduction](../notebook/P5-C001/purchases.py)

A worker succeeds at one job. Will that success transfer? A customer may buy a report saying whether the next task calls for the same skill. The institution has a decision of its own. Should it commission a comparison to find out how useful that report will be? In one pair of possible populations **28 future uses justify the experiment and 27 cannot**, even with adaptive stopping. Customers who are obliged to take the report or to do without it can still learn how to act on the worker’s performance. In this example even 28 such users together have too little reason to fund the experiment. The difference is the right to judge the report before buying it.

## A controlled comparison inside the same job

Use the two populations attaining the maximum width H and L from [Theorem 1](one_assignment.md#exact-resolution) for two jobs and one optional assignment, with equal prior odds **over the population shared by all workers**. In each population the worker’s two response means are conditionally independent given the construction node and centered at a half. The mean squared specialization is

```math
D=\mu\pm h,\qquad \mu=1/4,\qquad h=W_2/2,\qquad 0\lt h\lt1/8.
```

Both populations have $`Ea=Eb=1/2`$, $`E[ab]=1/4`$ and $`E[a^2]=E[b^2]=1/4+D/2`$. Each worker is new. Old records from any number of workers with at most one assignment apiece have exactly the same law. For this calculation the two candidate models are known. An arbitrary old data set alone need not suggest them.

A pilot can now assign both jobs on one worker. **Spend the two assignments together and repeat the task.** The first outcome is fair, and the indicator that the outcomes agree is Bernoulli with probability $`1/2+D`$. This is independent of the first outcome conditional on the population. Switching yields two independent fair responses. The equivalence extends to choosing the second assignment after seeing the first. If the first task was natural, every permitted continuation is uninformative. If it was assigned, only the decision to repeat can give evidence, and the initial task and result supply independent randomization. Thus every informative two-job policy can be simulated using this one binary signal each time a double assignment reaches a repeat. Choosing an identical number of overrides on distinct workers gives no evidence.

Assume a cohort of $`N`$ risk-neutral customers. Each later job is the repeat/switch service of Theorem 1 on a fresh worker. Each customer decides whether to pay $`f`$ for the true repeat bit before seeing that worker’s first outcome, then exercises a unit ticket at a uniform price after the evidence arrives. The bit fee is a real cost from the cohort’s perspective. All decisions precede feedback from the cohort. The pilot costs $`c`$ per worker, including the cost of altering ordinary work. We price the paired trial together. Noninformative work is available at zero cost, making the comparison favorable to alternatives. A fraction $`\alpha`$ of the expected improvement per use is contractible by the discoverer before disclosure. Full pooling has $`\alpha=1`$. This is a financing assumption, distinct from an equilibrium claim about voluntary contributions.

Let $`d`$ denote the current posterior mean of $`D`$. With the bit, success on the repeat task has forecast $`1/2\pm d`$ depending on the first outcome, and on a switch has forecast $`1/2`$. Without the bit the forecasts are $`1/2\pm d/2`$. Integrating the ticket yields the optimized per-customer return

```math
V_f(d)=\tfrac18+\frac{d^2}{8}+\left(\frac{d^2}{8}-f\right)_+ .
```

The last term is precisely the option to judge and buy the extra evidence. At unresolved odds the buy rule uses the **square of the posterior mean**. Averaging the two populations’ informed willingness to pay would overprice access by $`\mathrm{Var}(D\mid\text{evidence})/8`$. Buying the opposite ticket at complementary prices gives the same expected value and makes exactly the opposite exercise decision almost surely. This holds for every mixture of the two orientations.

## An exact boundary even with adaptive stopping

**Theorem 2.** For the marginal fee $`f=\mu^2/8=1/128`$, a pilot with positive expected net return exists exactly when

```math
N\alpha A_0\gt c,\qquad A_0=\frac{h^2}{16}+\frac{5h^4}{6}.
```

One repeat suffices on the profitable side. On the other side no policy using any number of independent pilot workers with finite expected total cost can do better than abstaining. This is an entry threshold. With cheap tests the best policy after entry can use many.

*Proof.* Write $`x=d-\mu`$, $`s=1/2+d`$ and $`v=h^2-x^2`$. After agreement or disagreement the posterior mean becomes $`u=d+v/s`$ or $`l=d-v/(1-s)`$, respectively. This follows by weighting each possible $`D`$ by its probability of the observation. The conditional variance of the posterior step is $`B=v^2/[s(1-s)]`$. Let $`A(d)`$ be the expected increase in $`V_f`$ from one step. Direct substitution yields

```math
8A(d)=
\begin{cases}
B+s(u^2-\mu^2)_+,& d\le\mu,\\
2B+(1-s)(\mu^2-l^2)_+,& d\ge\mu .
\end{cases}
```

At $`d=\mu`$ this gives $`A_0`$. For $`d\le\mu`$ both terms increase toward the center. Indeed $`s\ge5/8`$, $`v`$ increases, and $`u`$ increases by posterior monotonicity or differentiation. On the right, whenever $`l\ge\mu`$, $`A(d)=B/4\le16h^4/7\lt A_0`$. For the remaining right-hand interval, $`3/4\le s\le7/8`$, $`l\ge\mu-4h^2\ge3/16`$ and

```math
\frac{dl}{dd}=\frac{1/16-h^2}{(1-s)^2}\ge3/4 .
```

There the derivative of $`(1-s)(\mu^2-l^2)`$ is at most $`-2(1/8)(3/16)(3/4)=-9/256`$. The derivative of $`2B`$ is at most $`2h^4(2s-1)/(s^2(1-s)^2)\le3/98\lt9/256`$, using $`v'\le0`$. This proves the global bound on the one-step gain. Sum conditional gains up to a truncated stopping time and pass to the limit using bounded returns and finite expected cost. The expected improvement is at most $`A_0`$ times the expected number of informative trials. One trial at the prior attains the bound. Direct Bayesian prediction with the same rights and prices attains exactly these returns. The change in the economics comes from what can be chosen and learned.

**Numerical instance.** At $`\eta=.10`$, $`h=2/27`$. H and L warrant purchases at gross prices 0.0131280 and 0.0038687, respectively, against $`f=0.0078125`$. One paired trial is worth $`2347/6377292`$, about 0.0003680 per customer. At cost 0.01, the smallest profitable cohort has 28 uses with full pooling and 109 with a quarter share. The 28-user gain after cost is 0.000305. These units are fractions of the ticket prize. Perfect population information would be worth $`h/32+3h^2/16`$, about 0.003344 per use. The first pilot captures only about eleven percent of that amount.

**Where the second judgment enters.** If the bit decision must be made before any pilot but ticket choices can use its findings, the two possible value curves lose the kink. One step is worth $`B/8`$ with no report and $`B/4`$ with automatic purchase. Even the latter is bounded by $`16h^4/7`$ at every posterior. At the same 28 uses and cost 0.01 no sequential policy can fund itself. The flexibility to act on the pilot’s verdict about the report changes the learnable evidence at a given budget. Both customers could implement that flexibility with a direct contingent plan.

## A project that a one-trial budget would turn down

Keep the identical worlds, but set $`f=.26^2/8`$ and $`\eta=.10`$. On the first success of the agreement test, $`d`$ rises only to .257316. Neither observation triggers purchase. One trial is worth .00002007 per user. After two agreements $`d=.264491`$ and the customer buys. A plan to run the second trial only after a first agreement earns .00011563 per user **per expected trial**. The corresponding fixed two-trial plan earns .00010315. A cost of .00011 per user per trial makes the contingent plan worthwhile and defeats both fixed plans of length one and two. Longer fixed plans require their own comparison.

The fee at which a customer is marginal deserves scrutiny. If users’ fees are spread smoothly, a far smaller share changes its mind on the basis of the pilot. The [general information-cost comparison](pilot_cost.md) derives how concentration near indifference changes willingness to investigate. The current calculation assumes a fixed response law under assignment, credible delivery, ex ante financing and settlement after the cohort’s choices. Visible early outcomes, an audit that changes effort, or a seller who sets a price after seeing the pilot change the experiment.

**Relation to earlier work.** [R8’s licensing example](../../v4/results/R8_buying_a_judges_license.md) prices information under one assignment rule. [Its subscription analysis](../../v4/results/R8_who_pays_for_public_evidence.md) distinguishes collective value from ability to collect it. Here a self-chosen work record can be arbitrarily large, and the discoverer must acquire a particular change of evidence to settle the value of another signal. The sequential proof uses the standard conditional value of information. The special feature is the maximum at the initial prior and the explicit comparison with committing to report use.
