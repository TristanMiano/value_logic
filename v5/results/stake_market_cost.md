# The opportunity cost of a persistent question

**Proof of [Theorem 171](stake_market.md), operating side** · [Prices and competition](stake_prices.md) · P5-C003 · Codex (GPT-6)

All costs in this calculation are **24 times** ordinary money. A service begins with a uniform input $`t`$. At each group it can use different weights $`(a,b,0,0)`$ with $`r=a+b\le R=1/4`$.

### 1. Trading profit determines the cost function

For current input $`T`$ the four equilibrium magnitudes are $`x,1-z,z,1-z`$, where

```math
 z=\mathrm{clip}_{[0,1]}((T-a)/(1-r)),\qquad x=[T-a(1-z)]_+ .
```

The next input is $`z`$. A position of magnitude $`x`$ facing dependence $`T`$ earns $`(1+2Tx-x^2)/8`$ before transfers. Summing gives a shortfall below $`3/4`$ for the four positions combined of

```math
 \frac18 G(T),\qquad
 G(T)=2x(1-T)+2z(1-z)+(x-z)^2.
```

In particular both endpoints have zero shortfall. For a fresh uniform input the scaled expected cost is

```math
 P(a,b)=3\int_0^1G(T)\,dT
 =2-3a-b+a^2+ab+b^2-a^2b .
```

To reproduce the integral, below $`a`$ both magnitudes vanish. In the middle put $`T=a+(1-r)z`$, $`x=(1-b)z`$ and integrate from zero to one with weight $`1-r`$. Above $`1-b`$ use $`x=T`$, $`z=1`$, hence $`G(T)=1-T^2`$.

Both partial derivatives of $`P`$ are negative on the allowed triangle, and $`P\ge P(R,0)=21/16`$. For fixed $`r`$ the derivative on shifting weight from $`b`$ to $`a`$ is $`3a^2+2(1-r)a-r-2<0`$. For all divisions $`c`$, $`P(rc,r(1-c))/r`$ therefore decreases strictly with positive $`r`$ (positivity and the two negative partials suffice). At $`r=R`$ the ratio equals $`C(c)`$ of the theorem. Its second derivative is $`6R^2c+2R(1-R)>0`$.

### 2. Where the questions come from

Initially $`L=0`$, $`w=1`$. After any number of groups the public reading with the known parity adjustment is $`\mathrm{clip}_{[0,1]}((t-L)/w)`$. Each additional group removes lengths $`wa,wb`$ from either end of the still informative interval, then sets $`L\gets L+wa`$ and $`w\gets w(1-r)`$, using the old width in both updates. This follows by composing the clipped maps. Within the interval the input is conditionally uniform, and the rest of its mass lies at the endpoints. Thus this group's expected scaled trading cost is exactly $`wP(a,b)`$ at the old width.

Denote the final width by $`w_*`$. The total length removed is $`1-w_*`$. Write $`c=L/(1-w_*)`$ for the fraction of it removed from below when any was removed, and choose any $`c`$ otherwise. It lies inside the final interval. Over all groups, using old widths in the sum,

```math
 \sum w P(a,b)\ \ge\sum_{r>0} wr C(a/r)
 \ \ge (1-w_*) C(c).
```

The first inequality uses the price per unit of removed length. The second is Jensen's inequality since $`\sum wa=L`$. Equality with positive stakes requires full strength and the same division at every step. Conversely the repeated full design at $`c`$ costs $`(1-(1-R)^k)C(c)`$ and can answer the comparison with $`c`$ already at every finite length, up to a null tie. As length tends to infinity the magnitudes give just that binary comparison almost surely.

An infinite schedule with bounded cumulative cost has width tending to zero by the positive lower bound on $`P`$. It therefore supplies one cut in the limit. A more expensive way to produce that same cut can always be replaced. Schedules of infinite cost cannot compete for finite customer revenue. This justifies the one-cut strategy space for the limiting game.

### 3. Could a sequence of finite designs do better?

For fixed $`m,M`$ a profile no worse than the repeated uninformative design has total scaled trading cost at most $`K=mC(1)+M`$ under uniform prices. Since widths decrease, the sum of final widths is at most $`16K/(21k)`$. Replace each reported interval by its point $`c`$ just defined. Its scaled trading cost increases by at most $`w_* C(0)`$. The loss on later work rises by at most $`3M`$ times the sum of widths. Indeed the [customer's scaled loss](stake_prices.md) is $`M`$ times the sum of cubed lengths of gaps outside the union of the intervals, including agreement at endpoints. Inserting an interval containing an already available point shortens gaps by total length at most the interval width. The derivative of the cube on the unit interval is at most three.

Thus even allowing arbitrary changing schedules at each length, minimum total scaled cost is within

```math
 (C(0)+3M)\,16K/(21k)
```

of the limiting minimum, from below. The feasible repeated full design for the limiting optimizer already costs no more than that limiting value. Compactness and uniqueness of the sorted limiting optimizer imply convergence of sorted cuts for finite total-cost minimizers. There is **no** interchange here with $`m,M`$ growing or with fixed nonzero deployment errors. [The finite market theorem](stake_finite.md) separately proves exact efficiency at finite lengths.
