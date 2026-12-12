# Which future decisions can finance a shared fact?

**P5-C001 · Codex (GPT-6.3 Astra).** C1, C3 and C5. Mathematical comparison. The question is how much a group would pay **per observation** to improve the judgments it will rely on. A single scientific uncertainty can matter to users of many kinds. Some will act differently on slight evidence. Others need near certainty. We can compare the cost of those demands on the same scale.

## The practical test

Suppose an agency wants to know whether an old grade will still predict success after jobs are reassigned. A paid experiment may help it decide both whether to buy that grade and how to use it. The [worker calculation](who_buys.md) gets its largest gain at a fee that makes the buyer initially indifferent. Vary that fee. A test that doubles the chance of crossing a decision boundary can be worth much more than an equally accurate test in a population far from any boundary. How should an investigator choose the precision to buy?

For an equally likely binary question, give the users a hypothetical yes/no report. It answers correctly with probability $`(1+r)/2`$ in each world. Let $`J(r)`$ be the users’ expected improvement if they can act on that report. In the class below the right comparison is

```math
\text{best sustainable price per observation}
\quad\asymp\quad
\sup_{0\lt r\lt1}
\frac{J(r)}{1+r\,\mathrm{atanh}(r)/I}.
```

Here $`I`$ measures how well one available observation separates the worlds. The constants are independent of the downstream jobs and their number. The one in the denominator matters. A discrete investigator has to run at least one experiment. A researcher can choose the reliability of one common report by weighing its uses against this cost. Beneficiaries can have opposite final actions and very different uses for the answer.

## Experiments and users

Let the world be $`S=\pm1`$ with equal prior. Before each paid observation the investigator may choose a test from a finite menu. Each test gives a fresh signal with known laws $`P,Q`$ under the two worlds. Signals are conditionally independent given the world and the selected tests in the sense that the next conditional law depends only on these two inputs. Tests have equal cost. Use finite alphabets with common support, write $`\ell=\log(P/Q)`$, and define

```math
I=\max_{\text{test}}\left(1-\sum_y\sqrt{P(y)Q(y)}\right)\gt0.
```

Assume every log likelihood increment satisfies $`|\ell|\le L\sqrt I`$ for a fixed $`L`$. This covers repeated weak binary signals with both success probabilities bounded away from zero and one, including the informative repeat experiment in [Theorem 2](who_buys.md#an-exact-boundary-even-with-adaptive-stopping). It controls large, rare discoveries.

Write $`u=E[S\mid\text{record}]`$. Let $`V(u)`$ be optimized expected total payoff from subsequent uses, measured before further evidence from those uses. It is any bounded convex function on $`[-1,1]`$ obtained by optimizing over contingent plans whose returns are affine in the prior over worlds. This allows a buyer to choose a judge, pay to acquire a different signal and then act. It also allows random objectives revealed after the scientific report. Free signals about the world available to everyone before the pilot must be conditioned on when fixing the prior. The payoff of a fixed plan depends on the experiment only through the world and the later decisions.

Define

```math
J(r)=\tfrac12[V(r)+V(-r)]-V(0),\qquad H(r)=r\,\mathrm{atanh}r.
```

A symmetric report of reliability $`r`$ gives exactly this improvement. Let $`\Lambda`$ be the supremum of expected improvement over immediate action divided by the expected number of observations, over all adaptive policies of positive finite mean duration. The buyer can retain the whole record. A unit price below $`\Lambda`$ permits strictly profitable research and a price above it excludes it. Randomizing between starting and abstaining cannot help this ratio. Write $`\Lambda_1`$ for the same supremum restricted to a single preselected test repeated a fixed positive number of times, with just one public bit retained.

**Theorem 3.** Put $`B=\sup_{0\lt r\lt1}J(r)/(1+H(r)/I)`$. Then

```math
\frac{B}{\max(1+L^2,114)}
\ \le\ \Lambda_1\ \le\ \Lambda\ \le\ (2+2\sqrt{2}L)B .
```

The constants provide a comparison across scales. For an actual purchase with small margins, a direct calculation such as Theorem 2 is preferable. One bit suffices for this funding comparison after specifying the population of uses. The statement concerns entering research. Other goals such as maximizing surplus once the cost is paid or preserving the answers to unknown future questions can require more evidence.

### Upper bound for every pilot

Let $`Z`$ be the total log likelihood ratio of the stopped record, including the chosen tests and all randomization. Decision probabilities cancel from the likelihood ratio, so $`Z`$ is the sum of increments and $`Z=2\mathrm{atanh}u`$. For a test, let $`d_+`$ and $`d_-`$ be its directed KL divergences. They are the means of $`S\ell`$ conditional on the corresponding world. The sum of the two directed divergences is at most $`2L\sqrt I\,\mathrm{TV}(P,Q)\le2\sqrt2 LI`$, by factoring $`P-Q`$ into the product of the sum and difference of square roots and using Cauchy–Schwarz. For a test attaining $`I`$, Jensen’s inequality applied to the likelihood square root gives each divergence at least $`-2\log(1-I)\ge2I`$.

For any stopping time $`T`$ with finite mean, conditioning each paid increment on the past and the world gives

```math
E[H(u)]=\tfrac12 E[S Z]\le\sqrt2 LI\, E T.
```

Increments are bounded and the mean time is finite, so termwise expectation is legitimate. For an experiment using only the most separated test, the left side is at least $`I\,E T`$. This is the stopped likelihood identity in the present normalization.

Subtract the supporting line to $`V`$ at zero. This leaves expected improvement unchanged because $`E u=0`$. The remainder is nonnegative at both signs and at most $`2J(|u|)`$. On initiated experiments $`E T\ge1`$. Substitution gives the upper bound, including when users optimally select another signal on seeing the report.

### A fixed sample and one bit

For each desired $`0\lt r\lt1`$, repeat just a test attaining $`I`$. We will manufacture a symmetric report of reliability at least $`r`$, then, if necessary, add independent noise to get exactly $`r`$.

For $`r\le1/8`$ consider the first time the absolute posterior mean reaches or exceeds $`4r`$. Put $`a=\mathrm{atanh}(4r)`$ and $`b=L\sqrt I/2`$. At exit, or at any earlier truncation, $`|\mathrm{atanh} u|\le a+b`$ by the bound on one increment. The lower likelihood identity and $`H(u)\le(\mathrm{atanh}u)^2`$ give expected exit time at most $`(a+b)^2/I`$, first for every truncation and then by monotone convergence. Allocate a deterministic

```math
n=\left\lceil 2(a+b)^2/I\right\rceil
\le 1+L^2+114H(r)/I
```

observations, using $`a\le16r/3`$. Ignore observations past the first crossing if it occurs. Markov’s inequality gives crossing probability at least a half. The stopped posterior mean $`U`$ consequently satisfies $`E|U|\ge2r`$. To ensure exactly balanced report frequencies even for asymmetric signals, output plus with probability

```math
\tfrac12+\tfrac14(\mathrm{sign}U-E[\mathrm{sign}U]).
```

The report has marginal probability one half of either answer and posterior means $`\pm E|U|/2`$. The centering constant is computed under the known mixture. This procedure works at any fixed sample size satisfying the bound.

For $`r>1/8`$ use $`n=\lceil\log(2/(1-r))/I\rceil`$. A likelihood test has sum of errors at most $`(1-I)^n\le(1-r)/2`$ by the product affinity bound. Mix with a constant answer favoring the state with the larger error until the errors agree. The new common error is at most the old maximum. This takes at most $`1+64H(r)/I`$ observations since $`\log(2/(1-r))\le\log2+2\mathrm{atanh}r\le64H(r)`$ on this range. In both regimes the deterministic budget and the bit achieve the claimed lower bound. The proof counts observations, with known laws and unrestricted computation.

## A quantitative prediction about who pays

Return to the worker pilots. Vary the fee, drawn independently of the world after the pilot, or take a weighted population of known fees. Represent each by its purchase threshold $`t=\sqrt{8f}`$ on the forecast parameter $`d`$. Let $`M(z)=\Pr(|t-\mu|\le z)`$. In the two worlds $`D=\mu\pm h`$ the concordance experiment has $`I\asymp h^2`$ and bounded $`L`$ uniformly in $`0\lt h\le1/8`$. For example, total variation is $`2h`$, so $`I\ge2h^2`$, and $`|\ell|\le16h`$. The opposite bound follows by squaring the differences of square roots on probabilities in $`[1/8,7/8]`$.

**Corollary 4.** Suppose $`M(z)\asymp z^\gamma`$ for small $`z`$ with $`0\le\gamma\le1`$ and constants independent of $`h`$. As $`h`$ decreases,

```math
\Lambda\asymp h^{2+2\gamma}.
```

An atom at the marginal fee gives order $`h^2`$. A bounded fee density or even an empty neighborhood gives order $`h^4`$. The latter two have the same order as a fixed decision about access to the report. This is a prediction about the relative value of judgment where a population can reassess its evidence. It does not assume that most users are initially indifferent.

*Proof.* The posterior is $`d=\mu+hu`$. Put $`z=hr`$. In the symmetric difference defining $`J`$, the quadratic base yields $`z^2/8`$. For each $`t`$, the option $`(d^2-t^2)_+/8`$ has a slope jump $`t/4`$ at $`t`$ and second derivative bounded by $`1/4`$ elsewhere. The jump contributes $`t(z-|t-\mu|)_+/8`$ and the smooth part is between zero and $`z^2/8`$. Inside the interval of possible crossings $`1/8\le t\le3/8`$. Thus $`J(r)`$ is bounded above by a constant times $`z^2+zM(z)`$ and below by a constant times $`z^2+zM(z/2)`$. Since $`H(r)\ge r^2`$, divide the upper bound by a constant times $`1+z^2/h^4`$. Maximizing gives the stated order. For the lower bound take $`z=h^2`$, so the denominator is bounded. The quadratic term alone supplies the lower bound when the density is bounded or there is a gap.

If instead one threshold lies a distance $`\delta\le h/4`$ from $`\mu`$, the same proof gives $`\Lambda\asymp h^4/(h^2+\delta)`$. For $`\delta\le h^2`$ use $`z=2h^2`$, otherwise $`z=2\delta`$. For the upper bound, the extra linear gain requires $`z\ge\delta`$. This explains how a multi-observation commitment can be profitable even when a single trial hardly moves anyone’s decision.

## Boundaries and earlier work

A small chance of decisive evidence changes the comparison. Suppose a signal reveals the state with probability $`p`$ and otherwise reports nothing. Then $`I=p`$ and the exact sustainable price is $`pJ(1)`$ for any continuous decision payoff. One observation attains it and the probability of revelation by any stopping time is at most $`p E T`$. For $`V(u)=(u-t)_+`$ as $`t`$ tends to one, using the formula for bounded increments would undervalue this source by an unbounded factor. Its useful report can jump straight to certainty.

[Wald’s sequential tests](https://doi.org/10.1214/aoms/1177731118) and the likelihood identity are established. [Morris and Strack](https://economics.mit.edu/sites/default/files/2024-08/the%20wald%20problem.pdf) connect a continuous two-state model to posterior costs. [Pomatto, Strack and Tamuz](https://cowles.yale.edu/sites/default/files/2024-02/p1854.pdf) analyze additive information costs based on directed divergences. [Li and Liu](https://arxiv.org/abs/2608.19897v3) study the ordering of experiments with endogenous stopping and the cost of reproducing batches at scale. The comparison here is finite and uniform over decision menus for a controlled class of increments. It relates the first price at which research can pay to a fixed budget and a single public report. The cohort calculation additionally treats the users’ option to evaluate evidence as part of their payoff.
