# A market can use up the disagreement that made it informative

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C7. [The market](task_market.md) · [What the surviving population remembers](role_memory.md) · [Realized shocks under a different selection law](shared_shocks.md)

When two users inherit the same plan, their opposed interests can make the price of a review informative. Why would such comparisons continue to occur? If one user does better by retaining the old plan, that very advantage may make its competitor rare. If both are free to change it, both may ask the reviewer the same question.

Under selection for the expected returns of **competent** users, the number of revealing comparisons per unit of public sampling has a finite lifetime budget in a closed population. There are two ways out. Continuing entry and continuing use of inherited plans can renew the comparisons. Alternatively a period of competition followed by freedom to choose can preserve evidence in **which objectives remain common**.

## A family of conflicts

Start with a repeated pair of jobs from [Theorem 27](task_market.md) with transfer score $`k=E[HY]\in(0,1/4]`$ and review quality $`q=E[DY]\in[1/4,3/4]`$. The positive role profits when its decision agrees with the new performance. The negative role profits from the opposite action. The case of negative transfer interchanges their roles. We use a known positive sign here, so the task is to infer its strength. The economic returns are measured in common units and determine expansion rates. Whether such earnings govern replication is a separate assumption about the environment.

At time $`t`$ a fraction $`r(t)\in[0,1]`$ of jobs have a binding plan $`H`$, overridable only by the review. In the others the customer may choose between $`H`$ and $`-H`$ without review. Assign this right independently of role and case. A free customer uses $`\sigma H`$ when unaided. A customer who buys adopts $`\sigma D`$. Thus

- the positive role and both free roles value review at $`a=q-k`$,
- the negative role facing a binding plan values it at $`c=q+k`$.

The two thresholds recover $`k=(c-a)/2`$ wherever both occur. Fees are uniform on $`[0,1]`$. The expected optimized net payoff with the favorable default is $`k+a^2/2`$. With the unfavorable default it is $`-k+c^2/2`$. The gap on a binding assignment is

```math
\Delta=2k(1-q)>0 .
```

The role with more to gain from review still earns less. A better review narrows the gap. With freedom both earn the first payoff and choose opposite actions on the same evidence. Forcing either customer to take the other's final action under freedom, at the same purchases, costs $`2[(1-a)k+a q]`$ on average. Agreement on what a judgment is worth is compatible with large differences in what the customers want to do.

## What competence requires now

Write $`p(t)`$ for the negative role's population fraction and $`x(t)=r(t)p(t)`$ for the fraction of opportunities at the high price. An office that can identify the role and rights earns an extra

```math
J(t)=2k^2 x(t)(1-x(t))
```

over the best buyer required to use one threshold for everyone. Indeed the latter buys at the weighted average of the prices, and regret is half the price variance. This is the gross value of a *classification of the users*, before charging for recognizing their differences.

There is also an accuracy interpretation. Read average purchase probabilities over fees in the two classes and take half the difference as the transfer estimate. The [cheapest-fees inequality](task_market.md) and weighted least squares give

```math
\epsilon(t)\ge 2x(t)(1-x(t))E[(\widehat k-k)^2].
```

Use the actual distribution within each class for these averages. If only the plus role can be used to get the low price without knowing the population mix, retain that class alone and the high one. The coefficient becomes $`2x(1-p)/(x+1-p)`$, of comparable order for $`p\le1/2`$. Among ordinary two-price estimates the first coefficient is attained locally at interior parameters when the fitted review quality may change as well. Minimize the weighted squared errors for a fixed change in $`k`$ by preserving the weighted average price.

Thus increasing competence makes transfer recoverable when $`\epsilon(t)/[x(t)(1-x(t))]`$ goes to zero. An office can approach perfect average performance while making a fixed error on the scarce high-price job if $`x`$ vanishes. This concerns what the current buyer has to retain. A successor with a historical archive has a different resource.

## The supply of comparisons

Let $`\lambda>0`$ measure selection strength. Types expand at rates proportional to their expected earnings relative to the population mean. At rate $`u(t)\ge0`$ entrants with equally likely roles replace a random fraction of the population. Start equally divided. Write $`\gamma=\lambda\Delta`$. The resulting deterministic equation is

```math
\dot p=-\gamma r p(1-p)+u(1/2-p).
```

Allow locally integrable entry and measurable assignment schedules. The interval $`0\le p\le1/2`$ is invariant. This is the standard replicator law with inflow. It describes changes in the composition of a large population. No individual's objective changes in this experiment.

**Theorem 31.** The cumulative exposure $`X(T)=\int_0^T x(t)\,dt`$ satisfies

```math
\gamma X(T)=
\log(2(1-p(T)))+
\int_0^T u(t)\frac{1/2-p(t)}{1-p(t)}\,dt .
```

Consequently

1. Without entry, $`X(\infty)\le(\log 2)/\gamma`$ for **every assignment schedule**. The cumulative mean earnings forgone relative to a free choice of default are $`\Delta X(T)\le(\log 2)/\lambda`$. The total additional payoff for keeping the two pricing rules separate is at most $`2k^2 (\log 2)/\gamma`$.
2. With entry, infinitely many high-price opportunities in total intensity occur **if and only if** both $`\int_0^\infty r(t)\,dt`$ and $`\int_0^\infty u(t)\,dt`$ diverge. The two processes may operate at completely different times. A positive average share of high-price offers requires a positive long-run rate of replenishment, since the integrand after $`u`$ is at most one half.

*Proof.* Differentiate $`\log(1-p)`$ and integrate. Necessity follows from this identity and $`x\le r`$. For sufficiency suppose both integrals diverge but $`X`$ is finite. The total downward motion from selection is finite, since its rate is at most $`\gamma x`$. Boundedness of $`p`$ then forces finite total upward motion from entry. Hence $`p`$ has a limit. A positive limit contradicts finite $`X`$ because assignments continue. A zero limit makes the entry term eventually at least $`u/4`$, another contradiction.

With constant positive rates put $`v=u/(\gamma r)`$. The limiting minority share is $`(1+v-\sqrt{1+v^2})/2`$, the stable root in the allowed interval. Entry as strong as the selective pressure gives $`p=.2929`$, so two independently drawn customers disagree in their goal with probability .4142. If the public observes an independent unit-rate stream of offers, both price classes are sampled infinitely often under the theorem's second condition. For exact competent buyers, independent uniform fees and recorded purchases then recover both thresholds consistently, without knowledge of the selection strength.

## The strongest current incentive can require intermediate pressure

In a closed population with constant $`r`$,

```math
p(T)=\frac{1}{1+\exp(\gamma rT)} .
```

As $`x\le1/2`$, maximizing the current incentive $`J(T)`$ is equivalent to maximizing $`r/(1+\exp(\gamma rT))`$. The optimum over **constant** assignments is

```math
r_*=\min(1,z_*/(\gamma T)),\qquad
(z_*-1)e^{z_*}=1,\quad z_*=1.27846\ldots
```

by differentiation. When $`\gamma T=10`$, always binding gives $`x=.0000454`$. A binding share about .128 gives $`x=.02785`$, over 600 times as much exposure. Complete freedom has the opposite problem. It preserves both roles, but asks only for the low price. A scheduler able to change $`r`$ just before assessment can save all the comparisons for the end. The lifetime bound still applies.

## Freedom across several consequential objectives

Let there be $`m`$ job families with frequencies $`w_j`$ summing to one. An objective is a vector of $`m`$ orientations, one per family. Start uniformly over the $`2^m`$ possible objectives. Assume a closed population selected on the sum of the frequency-weighted expected earnings described above. The joint shares remain a product. Exponential growth before normalization separates over the coordinates, so

```math
p_j(T)=\left[1+\exp\left(\lambda w_j\Delta_j
                     \int_0^T r_j(t)\,dt\right)\right]^{-1}.
```

The population entropy in bits is $`\sum_j h_2(p_j)`$, with $`h_2`$ binary entropy. On the next freely chosen job two random customers disagree in their preferred action with probability $`\sum_j 2 w_j p_j(1-p_j)`$. Multiplying each term by $`2[(1-a_j)k_j+a_j q_j]`$ gives the expected cost of imposing the other customer's free action. On withdrawing all binding assignments, these shares freeze exactly. Individual freedom of action is restored immediately, whereas lost diversity of purposes stays lost in this selection model. With continuing neutral entry the shares instead return toward one half. The counts describe this reference class and its specified pressures, with no extrapolation to all possible ends.

[Replicator dynamics](https://doi.org/10.3934/jdg.2020028) and [exponential reinforcement](https://arxiv.org/abs/1407.6267) supply the established mechanism. The connection here ties its log-share accounting to the amount of *specific evidence* needed to distinguish the quality of a review from that of the old plan. Crucially, population frequencies themselves can carry evidence. The [next analysis](role_memory.md) tests when that rescues factual inference, and how to distinguish this model from an external subsidy or an unknown response to earnings.
