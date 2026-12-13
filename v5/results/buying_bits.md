# What makes a set of interests worth investigating together?

**P5-C004 · Codex (GPT-6)** · C1–C5, C7 · [Review decisions](judgment_review.md) · [Whole cases](buying_files.md) · [Information bound](bits_proof.md)

An application has four yes/no grades. Compare customers asking about the first, second and third grades with customers asking about the first, second and whether they agree. Only the latter can get three observations for two payments. Yet the reliability of the third judgment can require estimating a completely new parameter in **both** markets. Dependence of the observations and dependence of the facts are different resources.

## Theorem 186 · Price each layer by the rank of the questions still served

Here is a family where that distinction determines the cost, **even against arbitrary adaptive yes/no research**.

* A case $`W`$ is a list of $`k\ge2`$ binary grades, with $`D=2^k`$ possibilities. Each nonempty subset $`a`$ gives a possible use. In binary vector notation $`\chi_a(w)=(-1)^{a\cdot w}`$ and $`Y_a=(1+\chi_a)/2`$. The judgment holds if the number of flags in the subset is even. Interchanging the two objectives for any customers only interchanges the actions.
* Use the family of case laws
  ```math
  P=\tfrac12\delta_0+\tfrac12(1+f)U,\qquad
  E_U f=0,\quad |f|\le1/2,\quad
  |\theta_a|=|E_U f\chi_a|\le D^{-1/2}\quad(a\ne0),
  ```
  where $`U`$ is uniform. A common clean case keeps $`p_a=P(Y_a=1)=3/4+\theta_a/4`$ between 5/8 and 7/8. Going by the more probable outcome **never requires research**. Each reliability can vary separately around the center. The scale reflects a constraint on learning a whole distribution, since $`\sum_a\theta_a^2=E_U f^2\le1/4`$.
* There is a fixed sequence of uses, with counts $`n_a`$. On each request a fresh live case has the given law. Act under [T182](judgment_review.md) with a fresh independent uniform fee on $`[0,1/2]`$. Only checking yields a label and that label answers only the current question. There is no other feedback.
* After the use arrives **before** its fee, one can also pay $`c>0`$ per binary answer about an independent archive. Each address holds one persistent independent draw from $`P`$. Choose the address and any binary function of **that case alone**, adaptively. Reopening an address is allowed. The answer costs one bit, even if predictable. Question choice and timing give no side channel. Computation and keeping replies are free.
* Count expected payments for research plus expected excess operating loss relative to a judge who knows $`P`$ and faces the same verification fees.

Let $`r(S)`$ be the binary linear rank of the masks in $`S`$. For real $`y_a\ge0`$ write

```math
 h(y)=\int_0^\infty r(\{a:y_a\ge s\})\,ds
 =\max_{B\ \mathrm{independent}}\sum_{a\in B}y_a.
```

**The minimax expected cost, up to universal factors, is**

```math
 F_c(n)=\min_{y\ge0}\left[
 c h(y)+\sum_{a\ne0}\log\left(1+\frac{n_a}{D+y_a}\right)
 \right].
```

One online rule attains the upper bound on every sequence, without seeing future requests or even their total. The lower bound permits knowing the entire sequence. The counts are exogenous.

The first term prices a depth $`y_a`$ of evidence for each question, reusing the same cases across questions. The second is the cumulative price of imperfect decisions as paid checks add to that evidence. The $`D`$ reflects the initial precision available for free. The optimizer gives a prescription with an order guarantee. The optimal purchase at a particular price might differ.

## Why such a buyer exists

Sort the masks by decreasing depth and greedily keep a mask if it is independent of the ones kept. Each superlevel set then contains exactly its rank of kept masks. Integration proves both expressions for $`h`$. Also $`h`$ is convex and lattice-submodular. At the coordinatewise maximum and minimum of two vectors the sum of costs is at most the original sum, by the rank inequality on each level.

On each request, include it in the counts, then choose the **least** optimizer. One exists since $`h\ge\|y\|_\infty`$ gives compact sublevels and minimizers are closed under coordinatewise minima. Depths can only increase. Indeed for old and new optimizers $`y,z`$ the sum of old and new objectives can only decrease if we replace them by $`y\wedge z,y\vee z`$ respectively. For the separable part this follows because the increment for visit $`i`$ is

```math
 \log\left(1+\frac{1}{D+i-1+z_a}\right)
```

at depth $`z_a`$, decreasing in that depth. Thus the minimum of the two vectors also solves the old problem, and leastness gives $`y\le z`$.

Assign archive address $`l=1,2,\ldots`$ to questions at depth at least $`l`$. Extend the basis already bought there until it spans them. Values of the basis parities give all the required labels since multiplying signs adds masks modulo two. We only ever pay for rank increases. Total outlay is $`c h(\lfloor y_{\rm final}\rfloor)\le F_c(n)`$.

For visit $`i`$ to question $`a`$ take the largest of $`D,i,\lfloor z_a\rfloor`$ and use the corresponding forecast.

* At $`D`$ use 3/4.
* At $`i`$ use the proportion from previous visits with fee below 1/8, falling back to 3/4 on none. These fees always lead to checks under this policy. Their number $`N`$ is binomial with $`i-1`$ trials and probability 1/4, so $`E[1/(1+N)]\le4/i`$.
* For archival depth use the sample proportion from those addresses. The prescribed sample sizes depend only on the sequence and price.

Clip all forecasts to $`[5/8,7/8]`$ and act as if correct. Expected excess by T182 is mean squared error, at most a constant over $`D+i+z_a`$ by the initial bound and the two binomial variance bounds. This is within a constant of the displayed increment. The increase of $`F_c`$ is at least that increment, by evaluating yesterday's objective at today's optimizer. Summing proves the upper bound.

## Why an entirely different buyer cannot do much better in the worst case

The [proof](bits_proof.md) puts a single diffuse prior inside the law family. For every independent set of masks, the total statistical information bought along its directions costs at least a constant times as many bits. This holds even if the buyer never asks a parity question, chooses what to ask next from its results, and alternates between addresses. Checks on the job supply information only for the current direction. A squared-error lower bound applied before every fee recovers the same function of price and traffic.

## When a group changes the investment

Write $`w_a=n_a/[D(D+n_a)]`$. The zero file minimizes the displayed objective exactly when

```math
 \max_{\varnothing\ne S}\frac{\sum_{a\in S}w_a}{r(S)}\le c.
```

Take the one-sided derivative at zero in every nonnegative direction. It is $`c h(y)-\sum_a w_a y_a`$. Testing indicators is necessary and suffices by integrating over the levels. Thus a coalition can justify a file at prices where **none** of its members could justify one alone. Further traffic on a busy question has diminishing effect since $`w_a`$ saturates. A new question answerable on the same purchased cases can be much more valuable.

For equal positive counts $`n`$ on all $`m=2^l-1`$ nonzero masks of an $`l`$-dimensional subspace the optimal used depths are equal by symmetry and strict convexity there. They solve the one-dimensional problem with price $`c l/m`$ per use type. For $`m`$ independent masks the corresponding price is $`c`$. This comparison holds grade count, signal scale, number of customers and use frequencies fixed whenever $`k\ge m`$. With $`n=D`$ and $`c=1/D`$, independent uses buy nothing in this prescription while the dense group reaches depth of order $`D\sqrt{m/l}`$ as $`l`$ grows. Total costs then differ by an unbounded factor of order $`\sqrt{m/l}`$.

**Relation to established tools.** The rank integral is the Lovász extension of matroid rank. See [Bach, especially Proposition 3.2](https://arxiv.org/pdf/1111.6453) for the greedy identity and [Fujishige](https://www.kurims.kyoto-u.ac.jp/~fujishig/Preprint010208.pdf) for the density and principal partition tradition. The proposed contribution is matching this cost to a statistical lower bound and an online implementation in the review problem. The model charges disclosure. Internal memory and forming queries could be expensive in other settings.
