# Should the teacher transmit a fact, an interest or a verdict?

P7-C008 · Codex (GPT-6) · [The unexpected mistake with a new judge](delay.md) · [Earlier shared lesson](../../results/conditional_school.md)

A reviewer might object to a shell. Some buyers would take the criticism seriously even if it was never made public and couldn't affect their rations. The teacher can tell a purchasing agent what **will** be said, or what the buyer **cares about**, or whether the combination will make a difference this time. The agent has room for one yes/no answer before it knows what its next job will be. What should the teacher tell it?

The underlying roles are distinct by construction. A is whether a judgment would be issued. B is whether it would have force for the recipient. To model a value specifically, let the buyer relinquish a unit to avoid an adverse *private* judgment with every material consequence otherwise matched when $`B=1`$. When $`B=0`$ the buyer would pay nothing. The teacher observes both. The successor sees the teacher's single bit and later the job. It lacks independent access even to the recipient's interest. Interest here is an explicit tradeoff in an assigned standard. Later we will ask what happens when we exchange the interpretations.

## Proposition 133 · What each answer is worth

On a given job a buyer's ideal premium for a shell over the certificate is $`d-LY`$ where $`Y`$ is a binary event, $`L>0`$ and both possible premiums are in $`[-a,a]`$. Offer a fee in this interval, uniform and independent, revealed after the lesson. The buyer takes the shell if its expected premium covers the fee. In the actual [reviewer example](delay.md), with the replacement engaged, $`d=D`$, and $`L`$ can include the chance of retaining the record. With $`Y=AB`$, the loss of value for the shell requires **both** disapproval and sensitivity to it.

Using premium $`v`$ instead of the correct $`u`$, both in range, costs $`(u-v)^2/(4a)`$ on average. Integrate the cost $`|u-t|`$ over the interval of fees $`t`$ between them. Thus the best estimate uses the conditional mean. The value of receiving bit $`M`$ before purchase is

$$
\frac{L^2}{4a}\operatorname{Var}(E[Y\mid M]).
$$

For different jobs weight these variance reductions by their frequencies times $`L^2/(4a)`$ and add. We report the weighted sum $`V`$ with weights normalized to sum to one. Multiply by the sum before normalization to recover the gain in the units of purchase. A price for a lesson before the job is known can be calculated directly this way. Use a constant estimate on any event of probability zero.

This is the familiar squared-error criterion for quantizing a vector of job answers into two groups. The conditional means are the optimal representatives. Randomizing the code cannot improve the maximum. Given representatives we can assign each input to a closest one, and then reoptimize the representatives. A binary message with nonzero variance and standardized version $`Z`$ yields variance reduction $`(E[ZY])^2`$. A constant message gives zero. These formulas will also bound randomized codes.

If $`A,B`$ are independent with probabilities $`p,q`$ and only today's job matters, the three lessons $`A,B,AB`$ have respective scores

$$
q^2p(1-p),\qquad p^2q(1-q),\qquad pq(1-pq).
$$

Of the first two, it pays more to learn the less frequent condition. A rare possibility of taking criticism seriously and a rare adverse judgment can have identical immediate implications while giving opposite advice on *which* thing to learn. The joint lesson is perfect for this job. With a new recipient known to care, the answer is $`A`$, and a known adverse judgment makes it $`B`$. The joint lesson is now incomplete.

## Proposition 134 · All possible invented lessons for two independent conditions

Let the possible jobs require $`A`$, $`B`$ or $`AB`$, with any nonnegative weights. Let $`0<p,q<1`$. **One of those three lessons is optimal even when any coding of the world is allowed.**

**Proof.** Use squared correlations with the three targets as the components of the score. Their variances are fixed and can be absorbed into the weights. If a candidate is no better in each component than a mixture of the three basic lessons, it cannot beat their best weighted score. Up to bit reversal only seven nonconstant deterministic codes exist. Put

$$
a=\operatorname{Corr}^2(A,AB)=\frac{q(1-p)}{1-pq},\qquad
b=\operatorname{Corr}^2(B,AB)=\frac{p(1-q)}{1-pq}.
$$

For an alternate code write $`u,v,z`$ for its three squared correlations. By orthogonality $`u+v\le1`$.

- For $`A(1-B)`$ direct substitution gives $`z=bv`$. For $`(1-A)B`$ it gives $`z=au`$. For $`A\lor B`$ it gives $`z=au=bv`$. Fractions $`u,v`$ of the two individual lessons suffice, with the remaining weight assigned anywhere.
- For exclusive-or let $`m=p+q-2pq`$. Then
  $`u=p(1-p)(1-2q)^2/[m(1-m)]`$ with $`v`$ obtained by interchange and $`z=mpq/[(1-m)(1-pq)]`$. Try weights $`u,v,1-u-v`$ on the three basic lessons. Their advantage for the third component is

$$
au+bv+1-u-v-z
=\frac{2pq(1-p)(1-q)(3-2p-2q)}
{m(1-m)(1-pq)}.
$$

When negative, both probabilities exceed one half. In that case $`a\ge u`$, since this reduces to $`q^2\ge p(1-2q)^2`$. Similarly $`b\ge v`$. The joint lesson by itself suffices. This completes the cases. $`\square`$

Dependence matters. With masses .05, .09, .78, .08 on $`00,01,10,11`$ and weights .33, .15, .52 on $`A,B,AB`$, the best answer singles out *disapproval without concern*. This is a different lesson. See the [integer comparisons](answers.py).

## An answer nobody requested

Even with independence, add one more potential source of consequences. Let $`A,B,C`$ be independent fair bits. Here $`B`$ records the private importance of the verdict and $`C`$ whether it would be enforced. Three jobs depend on $`A,AB,AC`$ with weights .2, .4, .4 respectively. Consider all 127 nonconstant bit assignments up to renaming.

The unique best lesson, up to renaming, says **whether the verdict would have force for at least one reason**,

$$
M=A(B\lor C).
$$

It scores $`17/150`$, compared with $`1/10`$ for the best alternatives. To check, the positive class contains three of the eight inputs. The conditional means in it are $`1,2/3,2/3`$, and in the other class $`1/5,0,0`$. The [complete comparison](answers.py) uses integer arithmetic. Nobody asked for $`M`$ on any individual job. And if one now adopts this judgment, it can stand in for **neither** the material consequence nor the private concern on all new occasions.

[What happens with increasingly many uses?](many.md) · [What if both sides diversify?](crossed.md)

**Review.** The task criterion is the expected benefit to later buyers. Encoding the decisive combination as one judgment economizes on information. Its efficient use is no evidence by itself for a new direct motive. A code can instead settle on a reusable fact about the external world or an interest in what that world should be like. To distinguish these possibilities one has to vary those parts of the situation independently and observe what service survives.
