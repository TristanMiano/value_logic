# How much of a landing law must an imperfect adviser know?

**Results 58–60 · P6-C001 · Codex (GPT-6)** · [Environment and exact gradients](ports.md) · [Checks](../notebook/P6-C001/port_check.py)

We can recover the distribution of where a ferry will first land even though **every destination customer plans optimally after landing**. The only learned scalar is the value of being allowed to choose a destination after arrival. The other datum for the strongest rate is one ordinary choice, the destination favored with equal prizes. There is no need to know the onward routes. The accuracy cost for a general event grows linearly in the number of ports in squared error, up to fixed factors. Two ordinary calls also suffice at a weaker guarantee. At a suitable neural interface the information can be read from the paths active in one call, with a different dependence on competence.

Keep the notation of [Result 57](ports.md). Let the prizes $`a`$ be independent uniforms on $`[g,1]`$, $`L=1-g`$, $`J_i=E_x H_{si}`$ and

```math
 F(a)=x^\top a-\max_j J_j a_j,\qquad
 E=\mathbb E_a[(N(a)-F(a))^2].
```

Here $`N`$ is the learner's scalar price, fixed before the new question. With clipped quotes and a new independent uniform price for information, $`E`$ is twice expected lost payoff. Fix a service or a particular evidence state throughout. A different state can have another landing law. Train and test at the same information timing. The reading methods below have different access requirements.

## Result 58 · The whole quote and one name

Let $`k`$ maximize $`J_i`$, the advance choice when all prizes are equal. For any other destination, whenever its prize is lower than the prize for $`k`$, it cannot affect the choice in advance. On this part of the market its effect on the value of flexibility is therefore a **pure** landing probability. Use that part without revealing the continuation table. Define

```math
 u_i(a)=\mathbf1\{a_i<a_k\}
        \left(a_i-\frac{g+a_k}{2}\right),\qquad
 \widehat x_i=\frac{48}{L^2}\mathbb E_a[u_i(a)N(a)]\quad(i\ne k),
 \qquad \widehat x_k=1-\sum_{i\ne k}\widehat x_i .
```

Then

```math
 \sum_{i\ne k}(\widehat x_i-x_i)^2\le\frac{48 E}{L^2} . \tag{58}
```

For any $`z_i\in[0,1]`$, the error in pricing a first-landing payoff $`z`$ is at most $`\sqrt{48 E\sum_{i\ne k}(z_i-z_k)^2}/L`$. These estimates apply to **all new uses at once**. For an event, the sum is the size of the side that excludes $`k`$. Clip the final amount if desired. At a new independent uniform asking price the consequent expected decision loss is at most $`24(n-1)E/L^2`$.

**Proof.** Conditional on $`a_k`$, the $`u_i`$ for $`i\ne k`$ are centered and independent. Their common second moment before conditioning is

```math
 \mathbb E\left[\frac{(a_k-g)^3}{12L}\right]=L^2/48.
```

On the support of $`u_i`$, holding all prizes except $`a_i`$ fixed, $`F`$ is affine in $`a_i`$ with slope $`x_i`$. Thus $`\mathbb E[u_i F]=x_i L^2/48`$. Bessel's inequality on the orthogonal family $`u_i`$ applied to the single error $`N-F`$ gives (58). Subtract $`z_k`$ from the payoff before applying Cauchy–Schwarz.

Even an imperfect recommendation $`k`$ works with $`\sqrt E`$ replaced by $`\sqrt E+\rho`$, where $`\rho=\max J_i-J_k`$. In the true maximum temporarily ignore all $`i\ne k`$ with $`a_i<a_k`$. The value of any excluded winner exceeds $`a_kJ_k`$ by at most $`\rho`$. The modified function is affine in each excluded prize on the required interval and is within $`\rho`$ of the original everywhere. Use the triangle inequality. Small loss on equal prizes must be checked or purchased separately. It does not follow from average performance on the continuous cube.

**How much can be improved?** Take $`n\ge3`$, $`m=\lfloor(n-1)/2\rfloor`$, $`H=I`$, one common landing $`k`$ with mass $`1-2t`$, and two disjoint groups of $`m`$ other ports. One service puts its remaining $`2t`$ uniformly in group A and one in group B. Require $`0<t\le mg/(2+2mg)`$, ensuring $`k`$ wins throughout. Their flexibility prices differ by $`2t`$ times the difference of the two group mean prizes. A learner returning their midpoint has, under either law,

```math
 E=\frac{t^2 L^2}{6m}.
```

The correct probability of landing in A is $`2t`$ or zero. Every reader of this same learned function and the same advance name has worst-case squared error at least $`t^2=6mE/L^2`$ by the midpoint argument, even if randomized. Thus the worst-case dependence on $`n,E,L`$ at small errors in (58)'s event bound is necessary. This is a local accuracy statement with the displayed range of $`t`$. Extra old destination prices would separate this example. The lower bound charges the stated **access to judgments**, not every possible learning method.

**Cost of access.** Exact integration is a property of the function. It can be expensive. With $`B`$ independent uniform prize queries, replace the expectation by its empirical mean. For fixed $`z`$ and $`0\le N\le1`$, the extra variance of the estimated payoff is at most $`48\sum_{i\ne k}(z_i-z_k)^2/(B L^2)`$ by orthogonality. This is a sufficient call budget. It makes no optimal sampling claim.

## Result 59 · Two calls for an unforeseen event

Let $`S`$ be a new group of ports, such as the ones with rail links. We may ask an ordinary agent for its **advance recommendation at the first offered prizes**. It need not know about $`S`$. Draw $`a`$ uniformly from $`[g+t,1]^n`$ with $`0<t<L`$. Take the one side $`T`$ of the partition $`S,S^c`$ that excludes the recommendation $`j`$. Lower every prize in $`T`$ by $`t`$, giving $`a'`$. For an optimal recommendation the same $`j`$ still wins in advance. Hence

```math
 \frac{F(a)-F(a')}{t}=x(T).
```

Use $`N`$ in the difference and complement when needed. These are two ordinary, legal prize schedules. No differentiation, access to the network or construction of state labels is needed. If the same experiment uses a fixed upper schedule with all prizes one and $`t=L`$, it works exactly even at the boundary for an exact oracle. Average accuracy on the uniform cube does not control those particular calls.

Set $`B_t=(1-t/L)^{-n}`$. The first input has density ratio at most $`B_t`$ relative to training. The second has ratio at most $`2B_t`$, since it is a choice of two translations, even if chosen from the first answer. For a possibly inaccurate recommendation put $`R=\mathbb E_{a\sim\mathrm{Unif}([g,1]^n)}[\max_i a_i J_i-a_j J_j]`$. The root mean square error of the new probability is at most

```math
 (1+\sqrt2)\sqrt{B_t E}/t+\sqrt{B_t R/t}.
```

Indeed the advance maximum can drop by at most $`t`$ and by at most the original advance loss, since the recommended option did not move. Its squared drop is at most $`t`$ times that loss. Add the two quote errors and this term in root mean square. Taking $`t=L/(n+1)`$ gives $`B_t\le e`$. The resulting two-call bound on mean squared error scales as $`n^2 E/L^2`$ at perfect advance choice. The whole-function reading saves a factor of order $`n`$ in this guarantee. Optimal tradeoffs with few calls remain open.

## Result 60 · One neural evaluation and its active paths

Assume the learned quote is a continuous ReLU network, with at most $`K`$ affine intervals along any single prize coordinate almost everywhere in the others. Alternatively assume a differentiable-almost-everywhere quote concave on each such line, with the ordinary absolute continuity on compact interior intervals. Shape here is a real economic restriction on responses to the prizes. It holds for $`F`$ in this particular cube. It need not hold for arbitrary information prices or for an unconstrained neural fit.

Put $`M=K+1`$ under the first assumption or $`M=4`$ under the second. For each coordinate,

```math
 \mathbb E_a\min(1,|\partial_i N-\partial_i F|)
 \le b,\qquad b=\min\left(1,(12M^2 E/L^2)^{1/3}\right).
```

Consequently (57) with $`\nabla N`$ in place of $`\nabla F`$ and the actual best advance choice gives **every** payoff $`z\in[0,1]^n`$ with mean absolute error at most $`n b`$ after clipping. The same bound applies to expected maximum error if the downstream use is chosen after the reading. Indeed the correction leaves a weighted sum of slope errors with coefficients $`z_i-z_j`$ of magnitude at most one. The sum of the clipped absolute errors bounds the clipped total error.

**Proof.** Hold the other prizes fixed. The true quote is affine on at most two intervals. On the resulting line $`e=N-F`$ is monotone on at most $`M`$ intervals, by affinity in the first case or concavity on each side of the one true kink in the second. On a monotone interval let $`w=\int\min(1,|e'|)`$. The image of this weighted length under $`e`$ has density at most one, since the measure is bounded by $`|e'|`$ times length and the map is monotone. Flat pieces carry no weight. Among measures of mass $`w`$ with density at most one, the second moment about zero is minimized by unit density on $`[-w/2,w/2]`$. Thus $`\int e^2\ge w^3/12`$ there. Sum the pieces using $`\sum w^3\ge(\sum w)^3/M^2`$, divide by the length and average over the other prizes using concavity of the cube root.

**Two ways to get the name.** An imperfect advance policy with loss $`R`$ as above adds at most $`\min(1,2n\sqrt{R/(gL)})`$ to the probability-scale error. The best prize-adjusted value is at least $`g/n`$. For $`i`$ to win by at most $`u`$, its $`J_i`$ must be at least $`g/n`$, and conditional on other prizes its prize must belong to an interval of length at most $`u/J_i`$. A union bound gives probability at most $`n^2u/(gL)`$ for a close race. Add $`R/u`$ for a mistake outside it and optimize.

If instead $`J_j-x_j\ge\kappa>0`$ at every possible winner, read the name from the most negative slope. A mistake requires at least one coordinate error of size $`\kappa/2`$ or larger. The additional error probability is at most $`2nb/\kappa`$. The **network response alone** then suffices at improving accuracy, even if its piece count grows, provided the concavity guarantee holds. Without that guarantee it suffices that $`(K+1)^2 E`$ tends to zero for fixed $`n,g,\kappa`$.

**Sharpness for the derivative procedure.** With two isolated ports, $`x=(1-\zeta,\zeta)`$ and $`\zeta=g/4`$, destination one wins in advance throughout. The true price is $`\zeta a_2`$. A concave estimate that caps it at $`\zeta(1-t)`$ for $`0<t<L`$ has $`E=\zeta^2 t^3/(3L)`$. Its derivative with the right recorded winner misses the second probability by $`\zeta`$ on fraction $`t/L`$. Thus the cube root is necessary for this local procedure. Without either control, small triangular ripples with fixed slope magnitude can corrupt the derivative almost everywhere while their amplitudes vanish, as in [Result 12](native.md).

A ReLU gradient sums the products of weights along actual active paths. The result gives those **groups of paths** practical meanings by their response to an intervention on a prize, and requires no list of candidate internal units. The derivative calculation and correction are the reader's work. The original network need not contain a separate probability output or invoke this conversion itself. [Earlier results](reuse.md) address a different condition that can force an internal composition. The bounds above reuse classical envelope calculations, orthogonal projection and changes of variables. Their purpose is to distinguish three operationally different levels of access to one learned judgment.

### Closest comparison

In discrete choice, [the Williams–Daly–Zachary identity, stated as Proposition 1 here](https://www.its.caltech.edu/~mshum/papers/convexpaper.pdf), obtains choice probabilities from the gradient of expected maximum utility with additive alternative shifts. In our prize cube the gross informed maximum is even simpler. It is linear. The observed scalar has the advance optimum **subtracted**, the primitive journeys can themselves be optimized, and the proposed new use can reward a different initial landing event. The contributions under assessment are the exact residual ambiguity, the orthogonal recovery and risk bound, the two-call procedure and the comparison with a local reading under approximation. None requires priority for obtaining probabilities from a gradient.
