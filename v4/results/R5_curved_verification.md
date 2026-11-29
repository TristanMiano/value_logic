# A verifier can order the expensive test more often as its price rises

Two laboratories accept mutually exclusive orders. In regime A only the first can resolve the case. In regime B only the second can. A successful laboratory reports the fair physical bit perfectly; an unavailable one yields no information, and the office then guesses. The office reserves one slot before learning availability and cannot retry. The second laboratory is free. The first charges $`c`$ if it works and a fraction $`\lambda c`$ if unavailable. The office maximizes guaranteed net accuracy over the two regimes. This example tests whether each affine boundary in a neural value judgment must signal a change in what is worth using.

## How resource exposure changes the value curve

For rows first/second lab and columns regimes A/B the payoff matrix is

```math
\begin{pmatrix}
1-c & 1/2-\lambda c\\
1/2 & 1
\end{pmatrix}.
```

Guessing without using a slot always gives $`1/2`$. On $`0\le c\le .4`$, $`0\le\lambda\le1`$, write $`D=1-(1-\lambda)c`$. Order the first lab with probability $`p=1/(2D)`$. A least favorable mixture gives regime A probability $`y=(1/2+\lambda c)/D`$. Substitution equalizes both column returns for $`p`$ and both row returns for $`y`$, at

```math
V(c)=\tfrac12+\frac{1/2-c}{2D},\qquad
-V'(c)=\frac{1+\lambda}{4D^2}
      =p\,[y+(1-y)\lambda].
```

The strategies are feasible and earn more than guessing on this interval, proving the saddle. If the staffed slot is charged in every regime ($`\lambda=1`$), the office orders each lab half the time and the value is linear. If billing depends on success ($`\lambda<1`$), the first lab must be ordered *more often* at higher prices to preserve the guarantee against regime A. The support of the optimal mixture stays the same throughout. The value is strictly concave on the whole interval. At $`\lambda=0`$ it falls from .75 to $`7/12`$, a loss of $`1/6`$, while the order probability rises from $`1/2`$ to $`5/6`$.

The derivative measures billable work under the **price-specific least favorable mixture**. Under a fixed equal mixture of the two physical regimes, the billed-work area is $`-\log(.6)/4\approx.12771`$ for $`\lambda=0`$. The area of submitted first-lab orders is twice as large. Both differ from the guaranteed value loss .16667. The [reconstruction from paid work](R5_value_from_paid_work.md) assumes that a fixed plan has a gross return and an expected load that remain comparable across prices. A maximin office with state-dependent resource use may instead need the relevant adverse distribution as part of its evaluator.

There are positive general cases. If every fixed randomized plan has a regime-independent load, take its worst gross return and that common load as the two entries in the price theorem. If the *same* prior over regimes is least favorable for every price on an interval, the ordinary expected-payoff price calculation under that prior applies there. With a changing adverse law and a locally differentiable saddle of fixed support, differentiating $`p^\top (R-cN)y`$ leaves $`-p^\top Ny`$: the terms from changes of mixture vanish because the occupied rows and columns tie and probabilities sum to one. The two-laboratory example shows why observing only the decision maker's mixture can lose part of this information. Envelope results for saddle-point problems provide the general backdrop. [Milgrom and Segal](https://web.stanford.edu/~isegal/envelope.pdf)

## Affine cuts can be necessary inside a single regime of judgment

For finite plans and regimes with payoff entries affine in price, the guaranteed value is piecewise rational on a compact price interval. Write the maximizing player’s linear program in its mixing weights and guaranteed payoff. An invertible active basis gives rational functions of the price by Cramer's rule. Feasibility and optimality of each such basis are polynomial sign conditions after fixing denominator signs. A finite number of bases partitions a one-dimensional interval into finitely many subintervals and exceptional endpoints. The value is continuous by the uniform bound on price exposure. This permits curved pieces with unchanged active plans.

For $`\lambda=0`$ the physical target is $`V(c)=1-1/[4(1-c)]`$ with $`|V''|\ge1/2`$. On an affine interval of length $`h`$, the chord-to-midpoint gap of the true value is at least $`h^2/16`$ by the second-derivative bound. A uniform approximation within $`\epsilon`$ can account for at most $`2\epsilon`$ of this gap. Among $`N`$ price pieces one is at least $`.4/N`$ long, so $`\epsilon\ge1/(200N^2)`$. An exact finite ReLU price readout is impossible for this smooth target. A high-accuracy one must introduce internal cuts even though both tests remain in the optimal mixture.

**Constructive counterpart.** A deeper circuit computes the normalized reciprocal $`s=1/[2(1-c)]`$ by iterating $`s\gets1/2+cs`$ from zero. Replace multiplication of $`c,s\in[0,1]`$ by the difference of dyadic square interpolants at $`(c+s)/2`$ and $`|c-s|/2`$. Each interpolant overestimates the square by between zero and $`e=4^{-m}/4`$ with $`m`$ folding levels. Their difference errs by at most $`e`$. The iterates remain in [0,1] for $`c\le.4`$, $`m\ge1`$. By contraction, $`1-s/2`$ errs by at most $`(5/12)(.4)^k+e/(2\cdot.6)`$ after $`k`$ steps. Taking both $`m,k`$ logarithmic in inverse tolerance gives a polylogarithmic-size circuit. At tolerance $`10^{-12}`$ the actual construction uses **3,690 ReLU gates**, while a single hidden layer needs at least **70,710** units. At tolerance .001 its 264 gates are much more than the shallow lower bound of two. Allowing division as a primitive directly evaluates the rational formula with a short calculation. These are resource-class comparisons, and the constructed deep circuit is an existence result. [Yarotsky's square construction](https://arxiv.org/abs/1610.01145) · [Telgarsky on rational functions and networks](https://proceedings.mlr.press/v70/telgarsky17a.html) · [Exact saddle and circuit checker](../notebook/P4-R5-C001/lab_market.py) · [Numerical results](../notebook/P4-R5-C001/lab_market.json)

**Aim-balance self-review.** An affine-region count alone would have made each learned threshold look like a new semantic decision. Conditional charges and randomized robust plans produced a smooth, meaningful valuation with continuously changing use. The exact formula and divisions-allowed comparator identify which depth claim follows from the permitted operations.
