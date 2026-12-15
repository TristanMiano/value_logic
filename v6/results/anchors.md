# Finding the measuring standard among the judgments

**Results 93–94 · P6-C001 · Codex (GPT-6)** · [Two-alternative calibration](calibration.md) · [Related operator argument](regrouping.md) · [Exact arithmetic](../notebook/P6-C001/calibrate_check.py)

The [reference experiment](calibration.md) knew which way a reading favored one of two causes. Suppose we have a library of instruments but no such labels. A learner can price checking them singly or in independent pairs under common changes of evidence. Which readings can serve as standards for interpreting all the others?

## Result 93 · A practical test for a nearly pure example

Use one reference cause and $`r`$ alternatives with equal prior. Let $`x(s)`$ be the unknown positive likelihood ratios for reading $`s`$. Obtain the numbers

```math
 U(s)=\sum_i x_i(s),\quad
 K(s,t)=\sum_i x_i(s)x_i(t)
```

from the endpoints of the purchase window when all the alternative likelihoods in one report are scaled by the same known factor. This assumes the same measurement can occur twice under independent sampling conditional on the cause. Merely copying evidence already counted would not give $`K(s,s)`$. Write $`p(s)=x(s)/U(s)`$, the distribution within the alternatives. Then

```math
 C(s,t)=\frac{K(s,t)}{U(s)U(t)}=p(s)^\top p(t).
```

Select $`r`$ readings with $`C(s,s)\ge1-\delta`$ and $`C(s,t)<(1-\delta)^2`$ for different selections, where $`0<\delta<1/2`$. Each selected reading places at least $`1-\delta`$ of its conditional mass on one cause, since its largest probability bounds the sum of squares above. Two selections cannot concentrate on the same cause by the cross test. Thus they label all causes up to a common permutation. They need never have been identified as examples by an outside observer.

Let $`s_i`$ be the reading for the resulting name $`i`$. For any other reading $`t`$,

```math
 (1-\delta)p_i(t)\le C(s_i,t)\le p_i(t)+\delta.
```

The absolute error is at most $`\delta`$. To transfer to long combinations we must also consider **relative** error. Suppose every $`p_i(t)`$ to be combined is at least $`\mu>0`$ and all the measured $`U,K`$ have log error at most $`\xi`$. In selecting examples use the conservative tests $`e^{-3\xi}\hat C(s,s)\ge1-\delta`$ and $`e^{3\xi}\hat C(s,t)<(1-\delta)^2`$. Then $`\hat U(t)\hat C(s_i,t)`$ estimates $`x_i(t)`$ to log error at most

```math
 \rho=4\xi+\max\{-\log(1-\delta),\log(1+\delta/\mu)\}.
```

Indeed each measured $`C`$ uses three readings of the totals, and the preceding inequalities bound its distortion as an estimator. For $`k`$ independent reports the log error in each product is at most $`k\rho`$. Including the reference, the posterior TV error is at most $`\tanh(k\rho/2)`$ by the odds argument of [Result 69](challenge.md). A library permitting arbitrarily pure examples thus suffices for every fixed finite positive list in the limit. The economic pressure to acquire such a library is a separate question.

## Result 94 · Almost perfect examples and a persistent ambiguity

For three alternatives, set $`0<a<1/4`$, $`h=1-2a`$, and $`b=a/2`$ in one world, $`b=-a/2`$ in the other. The entire available library consists of arbitrary positive multiples of the three rows

```math
 \begin{pmatrix}
 h&a+b&a-b\\
 a-b&h&a+b\\
 a+b&a-b&h
 \end{pmatrix}.
```

The vector of ones may be included. All row totals are one. All squared norms are $`h^2+2(a^2+b^2)`$ and all distinct inner products are $`2ah+a^2-b^2`$. Thus **every single and pair decision and even every exact aggregate price at any common scale agrees** across the worlds. For small $`a`$ the examples satisfy the selection test with $`\delta=4a`$. They name the same dominant coordinates. No common permutation changes one world to the other, because it would have to preserve the dominant coordinate of every named row.

Now combine the first two rows, each scaled by $`1/\sqrt a`$. The resulting alternative odds are

```math
 \left(h(1-b/a),\ h(1+b/a),\ a-b^2/a\right).
```

The best wager between the first two causes reverses. Its advantage tends to $`1/3`$ as $`a`$ decreases. The two worlds are equally plausible from the stated observations, so under equal weights the loss from guessing the wager tends to $`1/6`$ per dollar. For a new **old-style** question append the first row scaled by .4. The total odds tend to .2 and .6 respectively. Only the latter calls for the quarter-dollar check. With $`a=.01`$ the exact totals are .200915 and .577265. Correct judgments on this one additional triple separate the worlds.

The poorly known slots carry small mass on each individual reading but decide the comparison after cancellation. The common scalings also keep the two nonzero explanations economically relevant. Here the mass floor shrinks as fast as the impurity. Without control of that ratio, extra digits on the old aggregate prices cannot repair the problem. [Result 85](one_cut.md) supplies a positive route with far richer input support and closure, and [the inspection mechanism](regrouping.md) supplies another through measured triple prices.

**Precedents.** [Gillis and Vavasis](https://arxiv.org/abs/1208.1237) study robust separable nonnegative factorization and [Arora et al.](https://proceedings.mlr.press/v28/arora13.html) exploit topic-specific words. Finding coordinates through pure examples is established. Here the evidence offered for purity is itself a pair of practical assessments and their singles. The distinctive limit is failure after economically significant cancellations despite perfect access to that full restricted family. [The exact check](../notebook/P6-C001/calibrate_check.py) verifies both Gram matrices and the differing later purchases for rational examples.
