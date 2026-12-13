# How many ordinary decisions reveal a school's classification?

**Proof of [T225](reading_sales.md) · P5-C004 · Codex (GPT-6)** · [Closer comparison](sales_choice.md)

Use $`a=1/6,q=1/4,w=1/8,v=5/16`$ from the table there. All entropies are in bits, with binary entropy $`h`$. Write $`\log`$ for the natural logarithm. The observations are independent uses of the same file. Write $`F(M)`$ for the information in the ideal action on two **independent** flags whose probabilities of being high are drawn independently from a law $`M`$. The probabilities themselves are known when computing this information. With $`x,y`$ denoting the two draws,

```math
 F(M)=w E h(x+y-2xy)+v E h(xy).
```

**Necessary volume.** Even looking at all earlier sales, the mean information in one more cannot exceed its unconditional action entropy given the price, up to $`o(1)`$. The overall fraction high concentrates at $`a`$, so this entropy is $`F(\delta_a)+o(1)`$ by the table. Names and prices are independent of the flags before each sale. As recovery needs $`kR-o(k)`$ bits even given public knowledge, a necessary volume per worker is

```math
           c\ge\frac{R}{w h(5/18)+v h(1/36)}=.653438\ldots .
```

The proof of sufficiency has to deal with correlations between the flags and with wasted information on questions whose answers can already be predicted.

## 1. A sale compared to a direct look at one flag

For **every** law $`M`$ with mean $`a`$,

```math
       F(M)\ \ge\ K E h(x),\qquad K=w+2av=11/48 .
```

To see this, set $`H=E h(x)`$ and $`V=E[x(1-x)]`$. The expansion

```math
  1-h((1-t)/2)=\sum_{j\ge1}
              \frac{t^{2j}}{2j(2j-1)\log 2}
```

has nonnegative coefficients summing to one. Use $`t=(1-2x)(1-2y)`$ and bound each power of the second factor by its square. This gives

```math
                  E h(x+y-2xy)\ge H+4V(1-H).
```

For AND we have the exact expansion

```math
 E h(xy)=2aH-\frac1{\log 2}
             \sum_{n\ge1}\frac{(a-E x^{n+1})^2}{n(n+1)} .
```

It follows by expanding $`-(1-x)\log(1-x)`$ at zero. The squared numerator is at most $`a E[x(1-x^n)^2]`$ by Cauchy–Schwarz. The sum of $`(1-x^n)^2/[n(n+1)]`$ is

```math
 \frac{1-x}{x^2}\big[(1-x)\log(1-x)+(1+x)\log(1+x)\big]
 \le 2(1-x)\log 2
```

by the preceding even-power expansion, using the limit at zero. Thus $`E h(xy)\ge 2aH-2aV`$. Combining the two inequalities proves the claim since $`H\le h(a)<.651`$ and $`4w(1-H)>2av`$. By continuity and compactness the bound holds with vanishing additive error for laws whose means tend to $`a`$.

## 2. From one sale to a whole record

Give a reader a Poisson number of ideal sales with mean $`sk`$ and independently a Poisson number of direct flag readings at uniform random names with mean $`tk`$. All locations and fees are known, as are the public coins. Write $`D(s,t)`$ for the conditional entropy of $`B`$ per worker. In this comparison give the reader also a uniform random number from zero to $`\lfloor\sqrt{k}\rfloor`$ of additional uniform direct readings. They change normalized entropy by $`o(1)`$.

The partial derivative $`-\partial_s D`$ is exactly the expected conditional information in one more sale. Differentiate the Poisson series and shift the count index by one. Similarly $`-\partial_t D`$ equals the average remaining single-flag entropy. Given everything so far, let $`M`$ be the empirical law of posterior probabilities of the individual flags. Its mean tends in mean absolute error to $`a`$ by conditional expectation of the actual fraction. And the joint posterior of a random pair is close on average to its product by the random readings. Indeed conditioning on one more random flag reduces the expected entropy of another random flag by their conditional mutual information. Summing these drops over the allowed numbers of extra readings telescopes to at most one bit. Use Pinsker and continuity, ignoring the vanishing chance of repeated names. All errors here are uniform in $`s,t`$. Thus

```math
            -\partial_s D= E F(M)+o(1)
                       \ge K(-\partial_t D)-o(1).
```

Integrate along the segment from $`(0,Kc)`$ to $`(c,0)`$. Removing the extra readings,

```math
                           D(c,0)\le D(0,Kc)+o(1).
```

The right side is observation through an independent erasure channel retaining fraction $`1-\exp(-Kc)`$ by Poisson splitting. It is at least as informative in mutual information as the independent $`q`$-flip channel of T225 when this fraction reaches $`1-h(q)`$. For one flag of any prior $`x`$, we need

```math
            h(x+q-2xq)-h(q)\le(1-h(q))h(x).
```

In the even-power series above, powers of $`1-2q`$ and $`1-2x`$ are both decreasing sequences after squaring. Their weighted mean product is at least the product of their means. This gives the inequality. Replace the observations one coordinate at a time, conditioning on all other outputs and the public coins. At each step the new observation depends on the vector only through that coordinate, so the one-flag comparison applies to the conditional prior. This is the classical more capable channel argument. T225 now gives $`D(c,0)=o(1)`$ for

```math
             c\ge -\log h(q)/K=.91262986\ldots .
```

## 3. From small residual entropy to actual recovery

A fixed number of observations equal to the rounded mean works just as well in normalized entropy. Couple the counts. Their expected difference is $`O(\sqrt{k})`$, with bounded information per observation. The ideal and actual actions differ at $`o(k)`$ positions in expectation. The entropy of the correction given either log is $`o(k)`$ by the finite-alphabet error bound. Thus actual observations leave $`o(k)`$ conditional entropy.

Now spend **any fixed positive extra volume per worker**. The sum of the information gains over those uses is $`o(k)`$. At each use the information about $`B`$ is at least the conditional entropy of the fresh ideal action given past data, new names and price, minus $`o(1)`$, since the ideal action is a function of $`B`$ and these fresh inputs and the actual action predicts it up to vanishing error. That conditional entropy is nonincreasing on average. Hence by the end, the XOR of a fresh random pair has conditional entropy tending to zero. Two lists drawn independently from the remaining posterior must agree on that XOR with probability tending to one. Both have fraction high tending to $`1/6`$. The disagreement identity in T225 proves vanishing expected fraction of flag errors. A posterior sample or optimal bit predictions suffice. There is no claim of efficient computation.

**Antecedents.** The argument uses the classical comparison of memoryless channels, discussed by [Kougang-Yombi and Hązła](https://arxiv.org/abs/2401.14214), [random conditioning](https://arxiv.org/abs/1808.07226) and Poisson interpolation, as in [Abbe and Montanari on graphical channels](https://doi.org/10.4086/toc.2015.v011a017). The specific comparison converts the economic actions into evidence that can take the place of noisy copies of individual facts. It applies without prescribing a particular compression algorithm to the institution.
