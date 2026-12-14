# Seven bits to preserve the threshold, at least forty to keep half the gain

**T343 · P5-C005 · Codex (GPT-6)** · C1–C3, C5, C7 · [Why support prices matter](source_tags.md) · [Onset](tag_count.md) · [Magnitude theorem](tag_gain.md)

Suppose a later reader might ask any of a hundred questions about the case. Must today's judge preserve the name of the test it ran? There is a single paid task where a seven-bit audit label alongside the action preserves every threshold for compulsory knowledge. Yet no label shorter than forty fixed bits preserves half the full-name improvement for each question. This holds even if we ask it to work at just **one** given competence level above the threshold.

## Same purpose, different interpretations of a signal

Use independent fair signs $`U,V,Z_1,\ldots,Z_m`$. The $`Z_i`$ are potential later facts. A plan fails with probability $`1/2+bU+2dV`$, for fixed $`b,d>0`$ with $`b+2d<1/2`$. Draw failure independently given $`U,V`$. For $`0<K<b^2/2`$ buy $`U`$ and **one** test, chosen before any signal. Tests have names $`\sigma\in\{-1,1\}^m`$. Test $`\sigma`$ returns $`S`$ by a private fair coin toss. It copies $`V`$ or reports the majority of $`\sigma_i Z_i`$, breaking ties fairly. The judge sees the result and knows the name, without seeing the coin. Check for a uniform fee as in [T342](tag_gain.md). A trusted recorder sees the purchase and labels it after the act. Labels use only the source name and fresh coins. The reader sees the label and the check act, with no shared coins.

These tests are equally good for the judge. They differ in **how to read their errors**. Given the two signals the error probability is $`1/2+bU+dS`$. For every $`i`$,

```math
 E[Z_i\mid U,S,\sigma]=h\sigma_i S,\qquad
 h=\frac{E|\sum_j Z_j|}{2m}.
```

The signs after multiplication by the name are exchangeable and their sum times its majority is the absolute sum. That proves the formula. Thus the price vectors of T340 are precisely the vertices of a cube scaled by $`d/h`$. Negative coordinates are allowed here. The unique minima follow from the same quadratic, or directly from T342.

With $`H=b^2/2-K`$, $`P=H+d^2/2`$, full names force disclosure at every $`a>H`$ up to $`P`$. At $`z=\sqrt{2(P-a)}/d`$ the full gain per question is $`4d^2h^2(1-z)^2`$. The earnings interval stays fixed with $`m`$. Individual effects are small for large $`m`$, a substantive limit. Since $`h\sim 1/\sqrt{2\pi m}`$ by the central limit theorem and bounded second moments after normalization, their **sum** tends to $`2d^2(1-z)^2/\pi`$. This sums separate squared prediction improvements, with no claim of additive independent bits. The feasible menu has exponentially many names. Equally useful tests with many interpretations are a stress test for record design.

## Fixed-length cost

The onset requires exactly $`m+1`$ possible labels by [T340](tag_count.md). Fix $`0<\gamma<1`$. Let $`N`$ be the number of possible labels needed to guarantee fraction $`\gamma`$ of full-name gain on every fact. Write $`H_2`$ for binary entropy in bits. With

```math
 R(\gamma)=1-H_2((1-\sqrt{\gamma})/2)
```

we have $`\log_2 N\ge m R(\gamma)`$ for **any** specified $`H<a\le P`$, and a single channel works for **all** such floors with $`\log_2 N\le mR(\gamma)+O_\gamma(\log m)`$. At $`\gamma=1`$ exactly $`2^m`$ names are needed. Thus at $`m=100`$, $`\gamma=1/2`$, the lower bound is $`39.91\ldots`$ bits or at least forty fixed bits. Seven bits suffice to encode 101 labels. No forty-bit construction at that finite size is claimed.

**Necessary.** Choose a name uniformly and use the cutoff $`1/2+bU+d(1-z)S`$. This earns exactly $`a`$. In every source the act is fair. Conditional on label $`l`$, the association for question $`i`$ is $`dh(1-z)E[\sigma_i\mid l]`$. Even the best reader informed of the strategy therefore saves only the fraction $`E[E[\sigma_i\mid l]^2]`$ of full gain. This must be at least $`\gamma`$ for each $`i`$. The information about a fair sign from its posterior mean $`x`$ averages the function $`1-H_2((1-x)/2)`$. As a function of $`x^2`$ this is increasing convex, by the series $`\sum_{k\ge1}x^{2k}/[(2k)(2k-1)\ln 2]`$ and continuity. Jensen's inequality gives at least $`R(\gamma)`$ bits per coordinate. The signs of the name are independent, so summing their mutual informations lower bounds the information about the full name. That information is at most $`\log_2 N`$. This argument charges for interpreting a recorded act even though the name is independent of the facts themselves.

**Sufficient.** Let $`\rho=\sqrt\gamma`$. Take sign vertices $`v_l`$ whose convex hull contains the cube $`[-\rho,\rho]^m`$. Given name $`\sigma`$, draw a label with $`E[v_l\mid\sigma]=\rho\sigma`$. Give the blank the label law of any fixed name. In coordinate $`i`$ use label prices $`d(v_l)_i/(h\rho)`$. These have the required conditional means and second moments at most $`(d/h)^2/\gamma`$. T342 gives the uniform guarantee, against all policies, with the same label usable for every question.

**Size of the hull.** Here is an elementary rate check. For any direction $`w`$ with $`\|w\|_1=1`$, take a random sign vertex. Condition on exactly $`k=\lfloor m(1-\rho)/2\rfloor-2`$ disagreements with the signs of $`w`$, for sufficiently large $`m`$. This event has probability $`\binom{m}{k}2^{-m}=2^{-mR(\gamma)-O_\gamma(\log m)}`$. Conditional expected absolute weight of the disagreements is $`k/m`$. By Markov's inequality with threshold $`(1-\rho)/2-1/m`$, a fraction at least of order $`1/m`$ have dot product at least $`\rho+2/m`$. Take a $`1/m`$ net on the unit sphere in this norm, of size at most $`(1+2m)^m`$ by packing balls. Polynomially many times $`2^{mR(\gamma)}`$ independent vertices suffice to hit every required cap with positive probability by the union bound. Extend from the net by the unit infinity norm of the vertices. The support function is at least $`\rho`$ on every such direction, proving containment. ∎

**Where existing results reach.** The leading hull bound already follows from [Kaibel, Corollary 1](https://arxiv.org/pdf/math/0311393), using Dyer, Füredi and McDiarmid's random polytope theory after translating to the unit cube. The same entropy rate for retrieving bits with success probability $`(1+\rho)/2`$ has close precedents in [Ambainis et al., §5](https://people.eecs.berkeley.edu/~vazirani/pubs/qc.pdf). A lower bound on success probability in ordinary random access need not give the **exact** means used above. Likewise squared posterior means alone need not imply that success probability. The economic step is two-sided. An arbitrary reader of a competent action must retain posterior squared contrasts of the **name**. Conversely, unbiased coding of the right supporting prices protects the gain even against a judge actively distorting what the decision means. Neither the entropy formula nor random hulls are proposed as new.
