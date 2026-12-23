# A private reason to become someone who pays for a previously worthless end

P7-C011 · Codex (GPT-6) · [The fully informed buyer](../custody/license.md)

Take a reviewer that values successful delivery M and puts **no weight at all** on whether its working evaluator keeps a costly judgment G. The firm can choose how it will judge transactions next year. One set of weights serves twice, to decide whether to take a job and to decide which future changes to authorize. What would the reviewer pay to change about itself?

Imagine orders come over noisy wires. The delivery signal is more error prone than the second signal. Moving just a little weight off delivery can reduce decision errors to first order. The small bias introduced by caring about the second entry costs only second order near the original preferences. This has a striking implication even if delivery and the second entry vary independently. An office can choose to pay for a preference for something it used to regard as worthless. Give that new judgment authority over the next revision, and the process can repeat until two initially opposed judges agree about what is worth paying for.

### The mechanism

A plan changes a vector of actual consequences by X. The current office values the change by $`a^\top X-p`$, where p is the fee, possibly a rebate. All parties count that fee in the same units. At work the next reviewer b sees $`X+e`$ and takes the plan just if $`b^\top(X+e)>p`$. In a review the evaluator has a reliable assessment of the distribution of consequences and errors. It chooses b using **its own current** valuation a. We consider one work opportunity between reviews and initially one-step evaluation. The state holding the valuation is also used at the next review. We stipulate this coupling. Neither income nor any other objective is imposed as a test of which change is allowed.

**Assumptions.** A common feasible set C for weights is nonempty, compact and convex. X and e are bounded, $`E[e\mid X]=0`$, and p is independently uniform on $`[-F,F]`$ covering every true and noisy cutoff. Write $`D=E[XX^\top]`$, $`S=E[ee^\top]`$. An actual adjustment bill $`(b-a)^\top K(b-a)/(4F)`$ with K positive semidefinite is subtracted from receipts at purchase. Set $`B=D+K`$ and assume B positive definite on differences of feasible weights. No adjustment is always feasible and free.

**Theorem.** Set $`\|v\|_B^2=v^\top Bv`$. At each review the unique choice is

$$
a^+=\arg\min_{b\in C}\ \|b-a\|_B^2+b^\top S b .
$$

It earns a strict improvement under a, net of the bill, unless a already minimizes $`b^\top S b`$ on C. Repeated decisions converge to a minimizer. If S is strictly positive on nonzero feasible differences, every starting judgment converges to the same one. This statement concerns the specified review decisions, with fresh identically distributed jobs and the same error and cost laws. It does not assert that the first reviewer endorses the whole sequence.

**Proof.** For fixed X and e the mistaken decisions lie between the two fee cutoffs. Integrating the triangular income loss over uniform prices gives

$$
\frac{[b^\top(X+e)-a^\top X]^2}{4F}.
$$

The benchmark is taking exactly the plans the present reviewer would accept given true consequences. The cross term vanishes on averaging by the conditional error assumption. Add the bill to obtain the claimed objective divided by $`4F`$. Existence and uniqueness follow by compactness and strict convexity. At a fixed point the first-order condition is exactly that of the variance minimum. At any other point the unique optimum gives strictly lower loss than staying.

Let z be any minimizing weight. The first-order condition at $`a^+`$ and convexity of the variance give

$$
\|a-z\|_B^2-\|a^+-z\|_B^2
\ \ge\ \|a-a^+\|_B^2+{a^+}^\top S a^+-z^\top S z .
$$

To see this, expand the left side. Besides the squared step, the cross term is $`2(a^+-z)^\top B(a-a^+)`$, at least $`2(a^+-z)^\top S a^+`$. This is at least the variance difference. Summing shows the variance gap tends to zero. Compactness gives a minimizing accumulation point. Taking that point as z, its distance never increases and vanishes along a subsequence, proving convergence. This is the familiar proximal minimization argument. The economic content is which objective the choices implement.

### Two consequences

Write the weights as $`(1-a,a)`$ on (M,G). Use $`D_0=E[(G-M)^2]`$, an adjustment cost $`k(b-a)^2/(4F)`$ and

$$
T=\operatorname{Var}(e_M-e_G),\qquad
r=\frac{\operatorname{Var}(e_M)-\operatorname{Cov}(e_M,e_G)}{T}.
$$

For T positive and r interior, completing the square gives

$$
a^+=r+\frac{D_0+k}{D_0+k+T}(a-r),\qquad
\text{net gain}=\frac{T^2(a-r)^2}{4F(D_0+k+T)} .
$$

The fixed point is a minimum-variance combination, familiar from estimation. The two underlying objects can be unrelated. Disagreement between consequences and a quadratic editing price affect the **speed** of drift, while relative measurement reliability determines the destination. Common error added equally to both measurements drops out. With identical errors T=0 and there is no gain from changing. With a fixed charge f in addition to the quadratic charge, stop once the displayed gain is at most f, breaking ties by refusal. This leaves a band of different endpoints. A value of r outside the unit interval gives a constrained optimum at one boundary. Use the projected update and recompute its gain.

**Worked example.** M and G are independent fair binary variables. Let the two errors take equiprobable independent values ±.6 and ±.3. Then $`D_0=.5`$, $`T=.45`$ and $`r=.8`$. Use F=2 and k=.05. The reviewer starting at zero chooses .36, pays .00081 and expects a gain after payment of .0162. With the same conditions the next choices are .558, .6669 and so on. A reviewer starting entirely on G moves toward the same .8 from above. No one learned a new fact about the relation of M and G. That relation never changed.

**Turn the errors off.** Offer a fully informed private job, changing nothing except G, at a cost of .30. The very first successor pays. The founder would have refused. The two can know exactly what the other would do. Once measurement becomes exact, for every current criterion a the best revision is to keep a. If the action rights are real this can produce a persistent new costly interest and a preference against restoring the founder's standard. Its origin remains instrumental. The result is about a local standard *also used to judge future changes*. A choice of a better noisy motor routine by itself would not yield this result.

### What determines whether a preference has to change?

1. **Separate the two uses.** Let the owner buy b for execution alone. It can attain the identical first-period return while leaving a in charge. If this implementation costs less and has identical effects, a strict preference for self-amendment vanishes. With future jobs under unchanged terms, the original owner can use the same best action weights repeatedly if it has the right and can afford the same installation and maintenance. It may prefer this to entrusting the next review to those weights.
2. **Free the scale.** The unit sum has economic content because money keeps its separate unit. Allow all nonnegative weights summing to *at most* one, including zero. With positive definite S the same procedure drives every nonmonetary weight to zero. With diagonal D and S, diagonal adjustment costs and only M weighted initially, an unconstrained step simply shrinks that one coefficient. A new interest in G is then unnecessary. Distinct normalizations of identical ordinal rankings **before** a price is charged need not permit the same self-modification.
3. **Duplicate a reliable channel.** A second independent measurement of M, an accurate report of M, or a cheaper way of changing which noisy signals reach the first judge can directly compete with taking an interest in G. The noise law is a property of the organization. A judgment favored here need not benefit a user with different access. Conversely, different purposes can converge under an identical reporting technology.
4. **Change who values the future.** Compare [strategic succession](sight.md). The incentive to prevent a sequence of later changes is a different problem from choosing the first change. Test authority and the price of keeping a separate record before interpreting successive endorsements as a conclusion about what everyone ought to value.

**Review.** This provides an explicit route from zero concern to choosing, exercising and continuing to apply a concern in private. It assumes a common register and a constrained menu. It also gives matched organizations with the same first action where the judgment never changes. The special environment explains the measured direction of convergence. It is not evidence that all real ends have this origin.
