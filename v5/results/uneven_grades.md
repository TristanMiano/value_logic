# When a bias makes a fact recoverable

**Theorem 219 · P5-C004 · Codex (GPT-6)** · C1–C4, C7 · [General decision theorem](later_markets.md) · [Transfer test](necessary_transfer.md) · [Original balanced result](forced_grades.md)

A customer asks only about a pair of results. In fact, learning either result alone has **exactly zero value** to that customer. Yet a good school can be forced, by those customers alone, to preserve which individual results are positive. It matters whether one grade occurs more often, and whether people know which one.

## One field and one interaction

Use the [large-file model](later_markets.md) with grades zero or one. Take a known frequency $`p=1/4`$ and initially independent grades. The customer's recommendation holds with probability

```math
             g(x,y)=3/4+(x-p)(y-p)/4
```

for two distinct uniformly chosen names. The only economic decision is whether to pay to verify. For every $`x`$, $`E[g(x,Y)]=3/4`$ over the other grade, and likewise in the other direction. The equation does not even make one-grade reporting instrumentally valuable by itself.

Let the file contain $`R=H_2(1/4)-H_2(1/8)\simeq .2677`$ bits per name, where $`H_2`$ denotes binary entropy. Every asymptotically successful school makes available individual **probabilities**, equivalent on random names to the following experiment.

| Predicted probability of a one | Fraction of the names |
|---|---:|
| 1/8 | 5/6 |
| 7/8 | 1/6 |

This saves $`5/64`$ in expected decision cost on a *new* use for which success probability equals the one grade, compared with no file. Indeed the posterior forecast has variance $`5/64`$. The optimal error for guessing that grade is $`1/8`$. On the old pair problem the fraction of the available saving captured is $`(5/12)^2`$. The absolute gain there is small because the case was designed to isolate a pure interaction.

**Why the sign emerges.** Write $`M`$ for a single-grade posterior probability on a random name. In the reduction of T217 the value of the pair prediction is proportional to $`(E(M-p)^2)^2`$. The best single-grade law at this rate is forced to have the two probabilities in the table, as shown below. Now take any paired versions $`M,M'`$ with this same law. Agreement on all old predictions requires

```math
 (M_1-p)(M_2-p)=(M'_1-p)(M'_2-p)
```

for two independent draws of the pair. Equality in Cauchy–Schwarz forces correlation $`+1`$ or $`-1`$ between the centered predictions. The second possibility would reflect the two-point law around $`p`$, which changes it. Thus $`M=M'`$ almost surely. By [T218](necessary_transfer.md) the old judgments determine the individual probabilities. In this example the magnitude of each centered forecast even distinguishes the two grades of confidence.

## The general binary calculation

Take one known population with field frequencies $`p_j`$ strictly between zero and one, under T217's divergence condition. Allow any bounded kinds of judgment as in T218. No special orientation coins are necessary. Expand $`g`$ in the orthonormal products of

```math
             \phi_j(x)=(x-p_j)/\sqrt{p_j(1-p_j)}
```

in the corresponding slots. For each pattern $`a`$ of field counts, let $`w_a`$ be the average sum of squared coefficients of nonconstant products of that pattern. In the equivalent independent posterior experiments, taking conditional expectation replaces $`x`$ by the posterior probability $`M_j`$ in each factor. These variables are still independent across slots and centered after the transformation, so cross terms cancel. This explains why the older orientation assumption of T191 can be dropped.

At rate $`r_j\in[0,H_2(p_j)]`$ put

```math
 e_j=H_2^{-1}(H_2(p_j)-r_j)\in[0,1/2],
 \qquad z_j=1-\frac{e_j(1-e_j)}{p_j(1-p_j)} .
```

Then the limiting gain over no file is the maximum of $`\sum_a w_a\prod_j z_j^{a_j}`$ subject to $`\sum_j\pi_j r_j\le R`$, or after subtracting the linear storage bill. Under the divergence condition the no-file baseline here is for random addresses **known** at decision time. Their joint law approaches the product on average: apply the divergence chain rule to a random partition into disjoint tuples of the required pattern and leave unused entries aside. There are linearly many such tuples and their summed divergences cannot exceed the full divergence. Pinsker gives the assertion.

**The single-grade extremum.** Write $`A(x)=x(1-x)`$. The map $`t\mapsto A(H_2^{-1}(t))`$ is strictly convex on $`[0,1]`$. Indeed $`4A(q)=1-(1-2q)^2`$ and the squared-bias function of the entropy deficit is strictly concave by [T191](future_tests.md). Since $`E H_2(M_j)=H_2(p_j)-r_j`$, we have $`E A(M_j)\ge A(e_j)`$, with equality only on $`\{e_j,1-e_j\}`$. Such a law exists with the prescribed mean, since $`e_j\le\min(p_j,1-p_j)`$. Thus the maximum standardized variance is exactly $`z_j`$. With zero rate the law is constant. All expressions arise under the original distribution of uses, rather than by granting each field its own exclusive customers.

### Which new questions are served by every good file?

Suppose the maximizing rates are unique. Call a field active if its rate is positive. Each active field must occur in a positive-weight product involving only active fields, since otherwise its rate could be removed without loss. Thus every maximizing posterior experiment attains the single-grade extremum on every active field. Let $`A`$ denote the set of these product patterns. Give each active field a potential sign $`\sigma_j\in\{-1,1\}`$.

* Every **biased** active field must have $`\sigma_j=1`$.
* On the remaining active fields allow just the sign changes satisfying $`\prod_j \sigma_j^{a_j}=1`$ for all $`a\in A`$.

For a new kind of judgment, expand its probability function in the same basis. Its prediction passes T218 **exactly if** every nonconstant product with nonzero coefficient using only active fields is invariant under all these changes. Terms using inactive fields have zero centered posterior prediction.

To prove necessity and sufficiency, pair any two optimal experiments. Let $`\ell_j`$ be the correlation of their forecasts in an active field. The average squared difference of old conditional probabilities is

```math
 2\sum_{a\in A} w_a\left(\prod_j z_j^{a_j}\right)
                 \left(1-\prod_j\ell_j^{a_j}\right).
```

This follows by the same independent-slot expansion, now taking the cross product of the two predictions. Vanishing requires every active correlation to be a sign, satisfying the stated equations. Reflection about the mean preserves a nondegenerate two-point law with support $`\{e_j,1-e_j\}`$ only at $`p_j=1/2`$. Conversely every allowed sign vector gives such a coupling by reflecting the corresponding fields. Apply the displayed formula to the new judgment and then T218. For arbitrary single-grade predictions that pass, their posterior distributions and their limiting accuracies follow from the unique empirical law of T217 and the mean square guarantee in T218.

## A change of population can reopen exactly the missing question

Allow two equally likely populations with $`p=1/4`$ and $`3/4`$. Keep the same rate as in the example but let the paid question concern agreement, say $`g(x,y)=1/2+1_{\{x=y\}}/4`$. Each population alone has the unique optimum above, with the posterior probabilities reflected in the second. In each population the pair question now also has nonzero first-order terms. Nevertheless, **complementing both grades** preserves agreement. Couple the two posterior laws by $`M'=1-M`$. Every old probability agrees. For the new single-grade test the two predictions differ in absolute value by $`3/4`$ on every name.

Consequently there is an asymptotically optimal institution whose file, used on this new test, is worth **nothing** over the prior. Its indistinguishable populations give average prediction $`1/2`$ everywhere in the limit. One bit specifying which population supplied the grades restores $`(3/4)^2/4=9/64`$ per new use. In this instance the pressure to learn a factual orientation depends on a fact about the population. The right to change the question makes that distinction valuable.

The single-grade entropy curve uses ordinary binary compression mathematics. The claims about forced interpretation concern **all** optimal files in a market for compound practical questions, with no original incentive to describe grades and no independent reversals imposed on those questions.
