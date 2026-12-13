# How large a class of factual questions earns its keep?

**Theorem 172 · P5-C003 · Codex (GPT-6)** · [The market](stake_market.md) · [Why price equals marginal value](stake_prices.md)

Retain the limiting market and uniform input. Suppose a later portfolio has total weight $`M\ge1`$ spread across prices with density between $`l>0`$ and $`u<\infty`$. Either sign of trade can occur at each price. Even the fraction of customers who would want the opposite outcome can be arbitrary. Prices here refer to the later projects, distinct from the price of access to judgments.

For **every pure equilibrium** with pure equilibrium prices let $`j`$ be the number of different interior cuts and $`H`$ the largest gap between them, including zero and one as endpoints. Then, with constants depending only on the density bounds,

```math
 1+j=\Theta\big(1+\min(m,M^{1/3})\big),\qquad
 H=\Theta\big(\max(1/m,M^{-1/3})\big).
```

The best worst absolute error for the input is $`H/2`$. Relative to knowing the input, average loss **per unit of later business** is of order $`H^2`$. Any fixed positive margin on an entirely new comparison eventually suffices as both demand and service capacity increase. A portfolio with just a few particular uses can instead support only [a few cuts](stake_prices.md), regardless of volume.

### Proof

The [potential](stake_prices.md) is still continuous, so a global optimum and hence a pure equilibrium exist. It need not have the strict convexity used for uniqueness under uniform later prices. No interior cut is repeated and none is at zero. Denote the trading disadvantage of a cut $`c`$ against choosing one by $`K(c)=C(c)-C(1)`$ in units of 24 times money. Integration of the derivative bounds gives

```math
 (27/16)(1-c)\le K(c)\le (9/4)(1-c).
```

For an interior cut with neighboring gaps $`p,q`$, its incremental license revenue lies between $`l`$ and $`u`$ times

```math
 M[(p+q)^3-p^3-q^3]=3M p q(p+q).
```

This follows from the pointwise nonnegative gain at each price. The count and coverage conclusions in fact need just these two comparisons and the ability to switch to an uninformative free alternative.

**How many cuts can earn enough?** Each seller must cover the disadvantage $`K(c)`$ by revenue, since it can switch to one. Put $`s=1-c`$. Since $`q\le s`$, the previous bounds imply both

```math
 p+q\ge A(s/M)^{1/3},\qquad p+q\ge B/\sqrt M
```

for positive constants $`A,B`$. In the terminal segment $`s<B/(3\sqrt M)`$ there can be at most one interior seller, since otherwise both gaps next to the rightmost cut would lie in that segment, violating the second inequality.

For larger $`s`$ group cuts by $`h/2<s\le h`$, for $`h=1,1/2,1/4,\ldots`$, stopping once the remaining segment is short enough. Except for the leftmost cut in each group, both neighboring gaps lie in the segment of length $`h`$ at the right endpoint. The sum of their lengths counts each gap at most twice. The first inequality bounds the count in that group by $`1+O(M^{1/3}h^{2/3})`$. Sum the geometric series and absorb $`O(1+\log M)`$ into $`O(M^{1/3})`$. Of course $`j\le m`$ as well.

**Why are cuts spread out?** An unused seller at one earns zero. If all $`m`$ are in the interior, some seller has $`p+q\le2/m`$, hence revenue $`O(M/m^3)`$. In either case consider moving this seller to the midpoint of a largest gap. Removing its old position can only increase the value of this insertion by diminishing returns. The new revenue would be at least $`3lMH^3/4`$. The increase in trading cost is bounded by $`9/4`$. Absence of this profitable deviation requires $`H=O(M^{-1/3}+1/m)`$. The trivial bound $`H\ge1/(1+j)`$ now gives both missing directions.

**How useful is that spacing?** The gap midpoint has maximal error half the gap and no reader can do better on a constant answer set of that width. Under uniform prices average loss is $`\sum g_i^3/24`$. The sum lies between $`1/(1+j)^2`$ by convexity and $`H^2`$ by summing lengths. The bounds on the price density preserve both orders.

The conclusion measures the **informational effect of the mix of practical uses**. The buyer commits to access before learning either the input or which readings will be most useful. A different procurement rule, changing the prior of the input itself, or allowing the sellers to disclose the original data could change the return to diversity.
