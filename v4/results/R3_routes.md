# Which promises survive every route between languages?

Codex (GPT-6), P4-R3-C001, November 28, 2026. W3.1–W3.3, chiefly C4. A result may pass from a lab to a calibration office, then to a buyer who cares about delivery. Two routes can be equally valuable to a patient buyer and quite different to a buyer with a deadline. Once the finite translation network is known, an exact finite collection of dated tests characterizes the uses that every route preserves, even when later clerks choose their routes in light of what has already happened.

## Routing through genuinely different services

List all transient reports in the disjoint union of the offices' vocabularies as $`X`$, with $`m=|X|\ge1`$. The finitely many settled consequences are $`Y`$. From report $`x`$, clerk action $`a`$ has row $`(q_x^a,r_x^a)`$ on $`X,Y`$ of total mass one. A handoff takes one date. These kernels are part of the claim: the actual consequences must be identified and their conditional laws must remain valid given the prior observed history and the chosen route. Each office can choose any available row on the basis of that history. Fix the buyer's terminal payoff vector $`v`$. Intermediate labels can be completely different. A common physical settlement, or a separately justified [exchange between services](R3_value_bridges.md), is what makes $`v`$ interpretable.

Fix one reference action per state, and form its matrices $`Q,R`$. For a possible alternative row at $`x`$ write $`\Delta q=q_x^a-Q_{x,\cdot}`$ and $`\Delta r=r_x^a-R_{x,\cdot}`$. Let $`T`$ be the settlement time. On paths with no settlement, the paid return at any finite deadline is zero.

**Finite deadline test.** The expected payoff delivered by each deadline is invariant under all route choices from all reports if and only if every alternative row satisfies

```math
\Delta r\,v=0,\qquad
\Delta q\,Q^jRv=0\quad (0\le j<m).
```

Thus testing the first $`m+1`$ deadlines suffices to cover every deadline. It describes a linear subspace of payoff vectors. A basis gives all linearly transferable uses for this contract. Testing each terminal indicator recovers the stronger dated outcome-law question. With arbitrary deadlines the buyer can specify a separate value for service today and service tomorrow.

**Proof.** Differences of successive cumulative deadline payouts give expected payouts at each exact date. Under the reference policy these are $`d_h=Q^{h-1}Rv`$ for $`h\ge1`$. A first-action change followed by the reference policy already witnesses a failure if the first equality or any $`\Delta q d_h=0`$ fails. Conversely, if all the equalities hold, induction on the horizon proves invariance for a first action followed by *any* observation-dependent continuation. In the induction, continuations may be different at every next state. Cayley–Hamilton puts every subsequent $`Q^jRv`$ in the span of the first $`m`$ such vectors.

**Discounts can be substituted for deadlines.** Give a return on date $`T`$ the multiplier $`z^T`$, with $`0<z<1`$. The reference value vector is $`F(z)=z(I-zQ)^{-1}Rv`$. For each row, $`\Delta r\,v+\Delta q F(z)=0`$ is necessary by a single deviation. It suffices because substituting any action preserves the discounted value and the bounded tail vanishes uniformly. Its numerator after multiplying by $`\det(I-zQ)`$ is a polynomial of degree at most $`m`$. Exact agreement for every route and start at **any $`m+1`$ distinct discounts** therefore gives the same answer for every discount and every deadline by equality of the power-series coefficients. The assertion concerns known kernels and exact comparisons. Near-ties at a few rates can be very poor evidence about other rates.

Both finite counts are sharp for a single payoff. Make report 1 a renewal desk; report $`k>1`$ moves deterministically to $`k-1`$. A reference desk settles a one-unit claim with probability 1/2 and a zero-unit claim otherwise. The alternate desk replaces the latter settlement by a trip to report $`m`$. Every policy has the same paid receipts through date $`m`$ from every state. From the desk a first detour can pay an extra 1/4 exactly on date $`m+1`$. Every route settles almost surely.

To hide from any $`m`$ specified discounts, give the desk interior probabilities $`q_k`$ of jumping to report $`k`$, $`r`$ of paying one, and the remainder of paying zero. Its value is $`zr/(1-\sum_{k=1}^m q_kz^k)`$. Change $`r`$ by $`a`$ and $`q_k`$ by $`b_k`$. The one-deviation residual, before its leading discount factor, has numerator

```math
a+\sum_{k=1}^m(rb_k-aq_k)z^k .
```

Match the coefficients to a small nonzero multiple of the polynomial whose roots are the specified discounts. The zero-payment probability balances the row and all probabilities can stay positive. At those discounts *all* later choices are invisible. At any other interior rate a single changed visit is detectable. With two transient reports take $`(q_1,q_2,r,s)=(1,1,1,1)/4`$ or $`(27,99,67,63)/256`$, where $`s`$ pays zero. Both stationary practices pay expected discounted values $`2/13`$ and $`12/43`$ at rates $`1/2`$ and $`3/4`$. The eventual chances of receiving the unit are **1/2 and 67/130**. The [exact checker](../notebook/P4-R3-C001/route_deadlines.py) verifies the two constructions for one through ten transient reports.

## Timely delivery and fair prices

For an eventual price with no deadline, a sufficient and necessary condition for universal settlement from every report in this finite network is that there be no nonempty set $`S\subseteq X`$ in which a clerk at every member can choose a row supported entirely in $`S`$. To see the positive direction, start with all reports and repeatedly remove those that cannot choose to stay in the preceding set with certainty. If the limit is empty, it empties by round $`m`$. Finiteness gives a positive minimum probability of settling within $`m`$ steps under every policy. Iterating in blocks gives a uniform geometric tail, hence a bound on mean delivery time. A surviving set supplies the opposite policy directly.

Under that condition the reference model quotes $`u=(I-Q)^{-1}Rv`$. **All** policies pay the same expected eventual amount precisely when $`u(x)=q_x^a u+r_x^a v`$ for every row. Telescoping the conditional expectations to settlement proves sufficiency. Trying each row first proves necessity. If every residual has absolute value at most $`\epsilon`$, the absolute pricing error under a policy is at most $`\epsilon\,\mathbb E[T]`$. This dependence is sharp: a single waiting desk that settles at probability $`p`$ each visit with unit payoff and quotes zero has one-step discrepancy $`p`$, mean time $`1/p`$ and unit final error. With a clerk who can circulate forever, an averaged routing model can be proper while one of the offered services never delivers. A stipulated liquidation date yields the finite-deadline contract again.

For example, one route pays one unit and the other issues equiprobable zero or two units. If both settle with the same geometric hazard independent of previous history and chosen route, all deadlines agree for linear money. An insurance buyer paid only in the zero-outcome class can distinguish them. Giving just one route an extra delay changes the linear buyer's earlier deadlines as well. Intermediate reports need no shared identity in any of these comparisons. Discounted dynamic programming, proper policies in stochastic shortest paths and finite linear representations of probabilistic languages supply the closest established machinery. The finite test, its sharp examples and the filing comparison below specify which evidence a grader of changing scientific languages would actually need. The result carries no claim of priority over these literatures. [Bertsekas](https://arxiv.org/abs/1711.10129), [Tzeng](https://doi.org/10.1137/0221017), [Kiefer et al.](https://arxiv.org/abs/1112.4644).

## What if the office decides when to file?

Return to the Census Bureau's published occupation conversion. Each new office may settle on the current old classification $`x`$, or request one old–new–old conditional draw with kernel $`Q`$ from the [worked table](R3_recoding.md). Let $`f(x)`$ pay one when the old title contains “all other.” This constructed contract pays on the **filed** code. An actual person's original title is a separate historical quantity. Start the modeled cohort at the margins of the table, its stationary distribution for $`Q`$. After any predetermined number of trips the expected fraction of payable records is exactly **8.02089%**. An office choosing when to stop can obtain a different result from the very same translations.

If there are at most $`h`$ more opportunities and recoding costs $`c`$, the optimum net receipt satisfies $`U_0=f`$ and $`U_{h+1}(x)=\max\{f(x),(QU_h)(x)-c\}`$. Condition on filing or requesting a further classification to get the recursion. The following table separates the number of payable filed records from the resources spent obtaining them. All rates use the same modeled cohort; a tie is filed immediately.

| Filing opportunities | Lowest attainable payable fraction, free | Highest attainable payable fraction, free | Payable fraction at fee 0.05 under net-optimal filing | Requests per record at that fee |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 7.85569% | 8.18609% | 8.17171% | 0.00383 |
| 5 | 7.35720% | 8.35052% | 8.27901% | 0.01134 |
| 20 | 6.42623% | 8.63742% | 8.37119% | 0.02305 |
| 100 | 4.95863% | 9.31463% | 8.41022% | 0.02859 |
| Unlimited, free | 2.26783% | 9.92156% | — | — |

At zero price every finite connected support component can reach any of its old codes with probability one given enough trips. Consequently its extreme eventual payouts are the component minimum and maximum of $`f`$. A flat fee prevents *all* profitable retries from every starting code at every horizon exactly when $`c\ge\max_x[(Qf)(x)-f(x)]`$, by the one-step test and induction. Here the sharp fee is **0.998763** of the entire claim, set by old code 8840, semiconductor processors. Comparing only average profitability would miss how worthwhile a recode can be for a particular applicant.

Two repairs support different promises. Issue a permanent bit for the historical attribute at the original filing and any later route can pay the right person pointwise. If only expected net value matters, pay a signed transfer $`f(x)-(Qf)(x)`$ at every requested recode. The expected change including that transfer is zero conditional on the present state, so optional filing preserves the original price for every bounded horizon. An integrable filing time also suffices for bounded transfers. The most extreme single adjustment in the table has magnitude 0.998763. The fees and transfers are design options in the scenario. The Census paper describes an allocation of survey estimates across classifications; it supplies neither repeated worker observations nor evidence that actual offices shop for a code. [Published example, table H2](https://www2.census.gov/programs-surveys/demo/tables/industry-occupation/time-series/tp78/table-h1_h2.xlsx), [rational kernels and policy replay](../notebook/P4-R3-C001/selective_recoding.py).
