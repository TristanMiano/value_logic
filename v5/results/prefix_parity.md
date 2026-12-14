# When hiding a relation gets cheaper than dropping one question

**Results 261–262 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [Reviewer's two signs](outside_examples.md) · [Free and paid comparisons](paid_links.md) · [Checks](../notebook/P5-C005/chain.py)

A firm must file a description of one world before learning which of many customers will call. A customer's judgment depends on one of $`d`$ independent fair signs. Does a good file reveal the product of all the signs? For example these could be the successive links on a path and the unasked fact the transfer between its endpoints.

Dropping one sign makes the product completely inaccessible. Is this the cheapest escape? **At sufficiently high prices, even while the unique optimal information policy still files everything, the cheapest escape is to give almost perfectly accurate advice on *all* the jobs.** The seller deliberately alternates between exact filing and a shorter code. Most uses of the shorter code have one error at an unknown position. That one error reverses the product. The two methods can be made behaviorally indistinguishable.

## T261 · When complete filing is worth it

Use the [outside reviewer's prefix model](outside_examples.md) in dimension $`d`$ with **one unit per sign** of potential saving, so the total is $`d`$. Divide both profits and charges by $`d`$ to keep total stakes at one. Each seller sees the world $`X`$, makes a binary prefix file on that single world, pays $`c`$ per bit and loses all other access. Independent coins are free, including common coins between writer and reader. No pooling across worlds. The observer sees the full normalized ready responses $`h`$ for this file, with unknown method, no file length and no further signals. Let $`Y=\prod_i X_i`$. Gross loss against full information is at least $`E\|X-h\|^2`$ by [T182](judgment_review.md), with equality at the corresponding thresholds.

**The two-sign length bound breaks.** Use a perfect binary Hamming code of length $`n=2^r-1`$. Label coordinate positions by the nonzero $`r`$-bit vectors. Take the exclusive-or of the labels of the negative coordinates of the input. If this syndrome is nonzero, flip the indicated coordinate. The result has syndrome zero. Such centers number $`2^{n-r}`$ by rank, each with precisely $`n+1`$ equiprobable inputs. Save the center in $`n-r`$ bits. Each sign has posterior mean equal to its center sign times $`(n-1)/(n+1)`$. At $`n=15`$ the sum of explained sign variances is $`735/64>11`$, the file length. Even at **one unit per bit** this file earns positive net gain. Any file made of independent exact linear answers with that cost earns at most zero by the rank bound in [T252](paid_links.md). The code is classical. What matters here is its effect on *compulsory* recovery.

Let $`c_d`$ be the supremum of prices at which full filing is optimal. Then

```math
 c_d\sim\frac{4}{\log_2 d}.
```

**Proof.** Use $`r=\lfloor\log_2(d+1)\rfloor`$, the Hamming file on $`n=2^r-1`$ signs and full records on all others. It saves $`r`$ bits and incurs distortion $`4n^2/(n+1)^2`$. This gives the upper bound.

Conversely fix independent seeds including those of the encoder. In each nonempty cell let $`p_i`$ be the smaller of the two sign probabilities, $`V_i=4p_i(1-p_i)`$ and $`V=\sum V_i`$. The optimal distortion on the cell is $`V`$. A cell of $`M\ge2`$ equally likely inputs has $`V\ge2(1-1/M)\ge1`$, by taking two independent draws and counting their Hamming distance. Let $`H_2`$ be binary entropy in bits. Choose $`\epsilon=1/\log_2 d`$ for sufficiently large $`d`$. For the small coordinates $`p_i<\epsilon`$, put $`s=\sum_{\rm small} p_i`$. Then

```math
 \begin{aligned}
 \log_2 M&\le\sum_i H_2(p_i),\\
 \sum_{\rm small} H_2(p_i)
 &\le s\log_2(ed/s)
 \le \frac{V}{4(1-\epsilon)}\log_2(4ed),\\
 \sum_{\rm large} H_2(p_i)
 &\le \tfrac12\log_2(e/\epsilon)\,V .
 \end{aligned} \tag{11}
```

Use $`H_2(p)\le p\log_2(e/p)`$, Jensen, $`s\le V/[4(1-\epsilon)]`$ and monotonicity of $`s\log_2(ed/s)`$ on $`[0,d]`$. Singleton cells contribute zero. Average (11). Expected bits saved over $`d`$ are at most $`E\log_2 M`$ by the prefix entropy bound, even with independent seeds. Thus at any fixed $`c=4\theta/\log_2 d`$, $`0\le\theta<1`$, for all sufficiently large $`d`$ any positive expected distortion costs more than the bits it can save. Full filing is optimal, with every optimal file determining all signs (zero price allows redundancy). ∎

## T262 · Sharp concealment law below that price

Keep that scaling and write $`a=1-\theta>0`$. Define

```math
 L(b)=\min\{1-b,\ 2a(1-\sqrt b)\},\qquad 0\le b\le1 .
```

Let $`C`$ be its lower convex envelope. If $`a\le1/2`$, it is simply $`2a(1-\sqrt b)`$. Otherwise put $`z_0=2-1/a`$. Follow the line from $`(0,1)`$ tangent to $`2a(1-\sqrt b)`$ at $`b=z_0^2`$, then the curve to $`(1,0)`$. This includes the line $`1-b`$ at zero charge.

For net shortfall at most $`\delta`$ from $`d(1-c)`$, the best gain on $`Y`$ that **one** predictor of the ready responses can guarantee tends to the least $`b`$ with $`C(b)\le\delta`$. In particular the minimum shortfall that permits **exact** complete concealment tends to

```math
 \min\{1,\,2(1-\theta)\}.
```

A price three quarters of the asymptotic full-filing threshold halves the cost of complete hiding. At that price and a shortfall of $`1/4`$ the limiting guaranteed gain is $`1/4`$. Omitting a random fraction of one question would predict $`3/4`$. The seller still faces demand for every sign. This is a limit on the scale of a single job's value, a fraction $`1/d`$ of the total. At fixed total stakes the raw charge and shortfall have to be converted as above.

### Converse for all hidden methods

Let $`q`$ be the posterior of the entire world given $`h`$, $`u=E_qY`$ and $`r=(1-|u|)/2`$. The expected file length is at least $`I(X;h)`$ in bits by conditioning on the independent seeds and data processing. Thus shortfall is at least the expectation of

```math
 G(h,q)=E_q\|X-h\|^2-c H(q).
```

Here $`H`$ uses bits and $`q`$ need not be uniform on a cell. We claim uniformly in $`h,q`$ that $`G(h,q)\ge L(u^2)-o(1)`$.

Use the same small and large split as before, with $`p_i`$ now computed under $`q`$. The product of the marginal majority signs gives one guess for $`Y`$, so $`r\le\sum p_i`$ by the union bound. Put $`t=\sum_{\rm large}p_i`$. From the first entropy estimates of (11), using $`s\log_2(e/s)\le1/\log 2`$ even for $`s>1`$, we get

```math
 G\ge 4(a-\epsilon)s+
 (1-\tfrac c2\log_2(e/\epsilon))\sum_{\rm large}4p_i(1-p_i)
 -c/\log 2 .
```

In expressions without a base, $`\log`$ means the natural logarithm. Both coefficients are positive for large $`d`$. Reduce the small and large masses until they total $`r\le1/2`$ (keep their original labels for this inequality). This can only reduce the right side. At fixed remaining large mass $`t'\in[0,r]`$ their sum of variances is at least $`4t'(1-t')`$ by concentration on one coordinate. The resulting bound is concave in $`t'`$, so use the lesser endpoint. The two costs are $`4r(1-r)=1-u^2`$ and $`4a r=2a(1-|u|)`$ up to a uniform vanishing error. This proves the claim.

**A common reader, without estimating $`q`$.** For a supporting slope $`-\lambda<0`$ of $`C`$, minimize $`G(h,q)+\lambda(E_qY)^2`$ over all posteriors for this reported $`h`$. Take $`D(h)`$ to be the target mean of a minimizer. It is unique as a mean by strict convexity of the square, and continuous by compactness. For every other $`q`$,

```math
 G(h,q)+\lambda(2uD-D^2)
 \ge\min_{q'}\{G(h,q')+\lambda(E_{q'}Y)^2\}
 \ge\min_b\{C(b)+\lambda b\}-o(1).
```

The first step follows by testing the line segment from a minimizer toward $`q`$, using convexity of $`G`$ and differentiating the scalar square. Averaging gives the asserted lower bound on the guaranteed gain by the supporting line through the desired point. At zero requested gain use zero. For an exactly concealing method $`u=0`$ almost surely, so the posterior bound directly gives shortfall at least $`C(0)-o(1)`$.

### Real files attaining both branches

Mix full filing and omitting one sign with omission probability $`1-b`$. This has gain at most $`b`$ even when the method is revealed, and shortfall $`(1-c)(1-b)`$.

For the other branch put $`z=\sqrt b`$. On the $`n`$-sign block choose the Hamming file with probability

```math
 t=(1-z)(n+1)/(2n)
```

and otherwise file all signs. Use a uniform independent translation of the code (flip a uniform mask before coding, undo it on the decoded center). This is important. It makes the decoded center uniform on the **whole cube** under either method. The seller knows which file system to use by free independent coins. Report the posterior means given just this common center. On its first $`n`$ coordinates these are the center signs times $`1-(1-z)/n`$. On the remaining coordinates report the exact signs. The target mean given the center is its product times $`z`$, since exactly one sign is wrong with probability $`tn/(n+1)`$. Thus even seeing the center allows gain only $`b`$. The actual shortfall is

```math
 2(1-z)-(1-z)^2/n-ctr\ \longrightarrow\ 2(1-\theta)(1-z).
```

Here $`ctr`$ denotes the product of the price, lottery probability and $`r=\lfloor\log_2(d+1)\rfloor`$ saved bits. Independent mixtures attain the lower convex envelope. If needed mix with a vanishing extra fraction of full records to respect an exact positive shortfall ceiling. At zero shortfall use full filing. At $`b=0`$ both constructions hide the fact exactly, proving the separate threshold assertion. ∎

**Boundary.** The entropy bound alone prices an ideal channel. Here a single-case binary prefix code actually attains the limiting relation. The result requires hidden file choices and free independent coins. Billing disclosures, codes jointly covering many worlds, a fixed hard bit limit and prices in the narrow transition window around $`\theta=1`$ call for separate analysis. The outside reviewer supplied the two-sign theorem and the free higher-dimensional product, not this extension.
