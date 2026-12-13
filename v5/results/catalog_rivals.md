# How much can two kinds of customer substitute for each other?

**P5-C003 · Codex (GPT-6)** · [The finite program](catalog.md) · [Price design](fee_choice.md)

An organization might be able to serve people wishing to buy an upgrade, but have few clients purchasing information about their future award. How much of its guarantee does it have to give up? There is a sharp answer without solving any particular catalog.

## Theorem 158 · Exact worst exchange factors under uniform fees

For the [one-award problem](catalog.md) write $`N`$ for the optimal tolerable-loss boundary with entry and news, $`U`$ for that with entry and upgrades. Assume a nonempty forbidden list. For either the absolute or relative criterion,

```math
 N\le 2U,\qquad U\le\frac{5+\sqrt{41}}{2} N.
```

Both factors are best possible even for just two opportunities. More strongly any mix on one side can be matched to the indicated factor by one mix on the other, simultaneously for all pairs, **without knowing their price curves**. Arbitrary changes to the fee laws [can remove this equivalence](upgrades.md).

### News from upgrades

Fix a pair and let $`h`$ be the price difference. Think of a question as measuring that difference in units of the square root of its range. The payoff to design is the square of this measurement divided by eight. If a measurement is a signed combination of others with absolute coefficient sum $`K`$, sample the others in proportion to their absolute coefficients. By Cauchy–Schwarz the expected square is at least the original square divided by $`K^2`$. The coefficients must be independent of $`h`$.

By same-mean decomposition it suffices to simulate binary news. If the two awards are $`x<y`$, with probabilities $`p,1-p`$ and mean $`c`$, then the range is $`b=p(c-x)=(1-p)(y-c)`$. Its measurement is the signed sum of the two normalized upgrades from $`x`$ to $`c`$ and from $`c`$ to $`y`$ with coefficients $`-\sqrt p,\sqrt{1-p}`$. Thus $`K^2\le2`$. Entry can always be copied. Equality is needed for the pair $`f(t)=(1+t)/2`$, $`g(t)=\max\{1/2,t\}`$. Their difference is a tent of height $`1/4`$. The largest squared upgrade measurement is $`1/8`$, reached on either half. The largest entry square is $`1/16`$. Fair endpoint news has square $`1/4`$.

### Upgrades from news

Write $`G(u,v,w)`$ for the **unscaled** difference of news prices with endpoints $`u,w`$ and mean $`v`$, extended by zero at a degenerate mean. For $`l=y-x>0`$,

```math
 h(y)-h(x)
 =l[h(1)-h(0)]-(1-x)G(x,y,1)+yG(0,x,y).
```

This follows by expanding the two chords. Divide by $`\sqrt l`$. In units of normalized measurements the absolute coefficient sum is at most

```math
 2\sqrt l+\sqrt{(1-x)(1-y)}+\sqrt{xy}
 \ \le\ 2\sqrt l+\sqrt{1-l^2}.
```

For the last step use Cauchy–Schwarz on the vectors with entries $`\sqrt{1-x},\sqrt y`$ and $`\sqrt{1-y},\sqrt x`$. Direct entries at $`x,y`$ instead cost $`2/\sqrt l`$. The smaller bound is largest where they meet at $`l_*=(\sqrt{41}-5)/2`$. Indeed the first is increasing up to there by differentiation, the second decreasing thereafter. Squaring gives $`4/l_*=(5+\sqrt{41})/2`$.

**Sharpness.** Put $`x=(1-l_*)/2`$, $`y=1-x`$. Take the two room prices
$`f(t)=1/4+c(t-x)_+`$ and $`g(t)=1/4+c[l_*/2+(t-y)_+]`$ with $`c=1/2`$. The common quarter ensures nonnegative intercepts. Slopes are nonnegative and all intercept-plus-slope sums are at most one. Their difference divided by $`c l_*/2`$ runs from −1 to 1 linearly between $`x,y`$ and is constant outside. The largest normalized upgrade magnitude is $`2/\sqrt{l_*}`$. Entry has maximum one. For news the [finite reduction](catalog.md) uses only $`0,x,y,1`$. The triples containing both inner knots have magnitude $`2\sqrt{x/(l_*y)}=1`$, and the other two give $`2\sqrt{x/y}<1`$. Thus the upper factor is attained at any absolute target small enough to require this distinction, and in the relative problem as well.

These comparisons are conversions of **pressure on behavior**, with the same number of commercial encounters in expectation. A news customer and a customer negotiating a top-up can have different abilities, computational burdens and reasons to be present.
