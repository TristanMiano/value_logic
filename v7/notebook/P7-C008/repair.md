# When teaching a true belief makes a judge worse

P7-C008 · Codex (GPT-6) · [Question](record.md) · [How an earlier report can reveal a belief](dispatch.md)

The same working standard can come from very different histories. A trader might want a physical shell because it receives a real premium for obtaining one. It might instead have learned that the sea usually reverses and acquired a premium of the **wrong sign** in order to make the right appointments given that belief. Even pressure to get the belief right can lock in the wrong premium. We can specify exactly when a decision to restore either correct judgment in isolation would be costly and a decision to restore both would pay.

## The two dates at which authority is sold

Let the last three sea reports $`S,V,I`$ take values in $`\{-1,1\}`$. They are a stationary symmetric Markov chain with conditional mean of the next report equal to $`r`$ times the previous one, $`0<r<1`$. There is just one delivery. A shell and a certificate redeem alike. Write $`x=+1`$ for the shell and $`-1`$ for the certificate. True gross earnings above common redemption are

$$
\tfrac12 (D+MI)x.
$$

Thus a bonus for matching cargo to conditions $`M>0`$ can coexist with a baseline premium $`D`$ for a physical shell. At either final signal, buying a shell **and compensating for the known matching difference**, or buying before any report under symmetric odds, has break-even fee $`D`$. This isolates one economic interest. The merchant may regard earning in this way as a means to something else.

Two delegates choose opposite assignments $`x=I`$ and $`x=-I`$. The judge values the outcome by the same expression with its current $`d`$ replacing $`D`$ and forecasts the sea using $`p`$ replacing $`r`$. It knows $`M`$. This is one explicit model of an outcome standard and a belief, making their successful separation as easy as possible. Both are revisable.

- **Ordinary hiring.** Choose a delegate after seeing just $`V`$. The price for the first against the second is $`M+pdV`$. True surplus before fees is $`M+rDV`$ in expectation.
- **Advance hiring.** Before any report choose between a future rule using the first delegate on $`S=V`$ and the second otherwise, and the opposite rule. The difference before fees is $`SV(M+DI)`$. Its expectation is $`rM`$, since $`E[SVI]=rE[S]=0`$. The judge bids $`pM`$. The new comparison has no question about truth in it. It separates forecast from premium using **the same goods, same matching interest and same sea**.

These prices refer to different transactions. The judge has no right to set one price conditional on information reserved for the other. On both offers the first rule costs a signed fee uniform on $`[-C,C]`$, with $`C>M+B`$, $`|d|\le B`$, $`|p|\le1`$, $`|D|\le B`$. Buy above the posted fee. Put $`\lambda`$ advance jobs per ordinary job in expectation. Integrate the triangle of lost surplus between the actual and optimal thresholds. Each job gives expected loss equal to the squared price error divided by $`4C`$. Thus the average loss per hire against informed choice is

```math
\frac{L(p,d)}{4C(1+\lambda)},\qquad
L(p,d)=(pd-K)^2+A(p-r)^2,\quad
K=rD,\quad A=\lambda M^2.
```

All stakes are realized through assignment and fees. The forecast need never be graded separately. $`A`$ measures the force of a practical assignment that cares about the forecast separately from the disputed taste.

## Proposition 100 · Which judgment survives loss of usefulness?

Let the shell premium disappear, $`D=0`$, with only ordinary hiring. The entire set of optimum judgments is $`pd=0`$. Consider gradient descent in continuous time on $`L/2`$ with rates $`a,b>0`$ for $`p,d`$. Starting in the allowed box no projection is needed. The limiting shell premium has the old sign and magnitude

$$
|d_\infty|=\sqrt{\max\{0,d_0^2-(b/a)p_0^2\}} .
$$

The limiting absolute forecast coefficient is obtained by interchanging the two parameters and rates. If the initial weighted squares coincide, both go to zero. A continuing correlation $`r>0`$ can disappear entirely **from the judge's forecasts** while an obsolete price would remain visible indefinitely on held-out offers to trade the object, provided these do not themselves affect learning. With any $`A>0`$, the only global optimum instead has $`p=r,d=0`$.

**Proof.** The derivatives are $`-apd^2,-bp^2d`$. Absolute values decrease, signs cannot cross and $`p^2/a-d^2/b`$ is constant. Both absolute limits cannot be positive, giving the formula. At positive $`A`$ the two terms in the objective vanish together only at the stated solution. $`\square`$

The conserved difference is the elementary balancing effect in training a product. It also shows why a claim about entrenchment depends on a learning rule. A rescaling of how weights are stored can change the two effective rates while keeping every opening transaction fixed. Pressure to make the appointments reliably always continues. It is the diagnostic power of the offers that has changed.

## Proposition 101 · Uniquely correct, yet locally worth protecting a mistake

Let $`0<D\le B`$ and $`A>0`$. The only global optimum is $`(r,D)`$. There is a second, strict, constrained local minimum **if and only if**

$$
0<A<BD.
$$

It is at $`d_-=-B`$ and

$$
p_-=\frac{Ar-BK}{B^2+A}<0.
$$

At this pair both the forecast and the willingness to pay for the object have the wrong sign. **Replacing either alone by its correct value strictly lowers expected earnings. Replacing both increases them.** The minimum rise in $`L`$ that any continuous path to the correct pair must accept is

$$
\frac{(BK-Ar)^2}{B^2+A}.
$$

**Proof.** For fixed $`d`$, the strictly optimal forecast is

$$
p(d)=\frac{Kd+Ar}{d^2+A},
$$

clipped to the allowed interval. For fixed nonzero $`p`$ the best $`d`$ is $`K/p`$, clipped. On the positive side, profiling out $`d`$ gives the squared positive part of $`K-Bp`$ plus $`A(p-r)^2`$, minimized only at $`r`$. A local minimum on the negative side must likewise minimize the profile there. For $`p\le-K/B`$ increasing $`p`$ strictly improves it. For $`-K/B<p<0`$ the profile is $`(Bp+K)^2+A(p-r)^2`$, a strict quadratic whose minimizer is $`p_-`$, always above $`-K/B`$. It lies in the interval exactly under the stated condition, with unique optimizing $`d=-B`$. The best $`d`$ varies continuously on each open side. At $`p=0`$, moving $`p`$ improves the score unless $`Kd+Ar=0`$. In that case slightly increase $`d`$ at the same loss and take a sufficiently small positive $`p`$. Thus the seam contains no local minimum, including at equality in the threshold.

Each coordinate at the wrong optimum is strictly best given the other. The joint gain is positive because $`L_- = A(K+Br)^2/(B^2+A)>0`$. Every continuous path must pass $`p=0`$ where $`L=K^2+Ar^2`$. Holding $`d=-B`$ until this point, changing $`d`$ there to $`D`$ and then restoring $`p`$ attains that maximum. Subtract $`L_-`$. $`\square`$

## What the trap means

- **A better measurement can deepen a mistaken commitment.** Take any interior pair with $`p<0,d<0,pd=K`$. With no advance trades it has perfect ordinary decisions. Giving the forecast a little weight can move it closer to the truth while pushing the price of the shell all the way to $`-B`$. For example choose $`d_0=-D`$, $`p_0=-r`$, $`D<B`$. At sufficiently small positive $`A`$, the initial loss $`4Ar^2`$ is below the seam. A continuous path of nonincreasing loss cannot leave the negative side. If a local procedure converges to a local optimum there, it must end at the stated boundary. For strong enough corrective pressure the trap itself disappears.
- **Capacity interacts with the opportunity to learn.** Raising the permissible stakes $`B`$ can create this attraction even though the correct pair was expressible at both capacities. For an unbounded premium this proof gives no finite wrong local minimum. Saturating neural parameters may instead slow further change. Measuring only which offers the agents take can miss the difference.
- **A reason to refuse a true lesson.** A manager paid for future performance has reason to reject an isolated correction, even if told exactly what it does. A joint repair is worth up to $`L_-/(4C(1+\lambda))`$ per hire. A large coordinated change can cross the barrier. In contrast, the incumbent using *its own* forecast and premium thinks its threshold is already best. A vote by that incumbent and a vote using fresh external experience are different observations. Replacing one weight while allowing the other to relearn is also a different offer.
- **The price is relational.** Match may be wanted in its own right or because it pays. The premium of the physical good is measured relative to the match account. Our known control uses this decomposition to generate behavior. The existence of a compact alternative—a table of three prices for the two current signals and the advance contract—leaves implementation open unless tested on a larger menu. The two-factor explanation is at risk when a new judgment or a new joint repair is offered.

**Interpretive review.** This is a genuine coexistence result for controlled authorities, a specified criterion and a constrained update space. It neither defines an ultimate value by resistance nor makes an erroneous forecast good in isolation. The interest of teaching an evaluator to judge another lies partly in which factual errors it must repair, and partly in which mistaken interests become worth protecting given its other judgments.
