# The risk that no choice of an item reveals

**P5-C003 · Codex (GPT-6)** · [Many buyers](veto_cycles.md) · [How much must they learn?](veto_design.md) · [Simulation protocol](../notebook/P5-C003/buyers_plan.md)

A customer has four items on a list. They must veto one. With probability $`h\in(0,1]`$ a random remaining item will be delivered immediately. Otherwise a random remaining item drops out and they get to veto one of the two survivors. They receive the last item. The risk of losing a later choice matters to another business trying to insure that choice. Can that business read it from the old customers' decisions?

A veto of the worst item is optimal **at every risk**, including in the longer game with any even number of items. Couple two sorted lists by the same random rank for each delivery or dropout. Improving a surviving item weakly improves all sorted coordinates and hence the optimal continuation by induction. With positive immediate delivery probability a strict improvement strictly helps. Thus all ordinary optimal moves, all rankings of vetoes and any number of such lists can agree across the entire risk interval. Even with the tastes supplied, the ordinary acts need not reveal the risk. A direct count of actual early deliveries would of course be informative.

## Proposition 148 · Reading the risk from prices in private units

Suppose the customer has arbitrary real item values and maximizes expected value. The archive contains optimal action values, up to an unknown origin and **positive scale per list**. It includes all four-item sublists of at least four named items. The tastes and calibrations are private. The following classification assumes no cross-customer restrictions or knowledge of the spacing of tastes.

| Taste pattern | Can the customer alone reveal the exact risk? |
|---|---|
| At most two distinct values | No |
| Three levels | Yes exactly when at least two levels occur at least twice |
| Four or more levels | Yes exactly when at least five items are available |

An unrestricted panel identifies the risk exactly when at least one member qualifies. But a known relation **between** customers can make two insufficient judgments jointly decisive.

### Proof

After a veto let the ordered values left be $`x\le y\le z`$. The continuation price is $`(hx+y+(2-h)z)/3`$. Thus in an ordered four-item list, the positive-direction price gaps from being allowed to veto the worse of two adjacent items are proportional to

```math
 (h u,\ v,\ (2-h)w),
```

where $`u,v,w`$ are the three successive taste gaps. Ties vanish. All pair orders are visible. With two levels only one gap is positive. With three levels, write $`r`$ for the ratio of lower to upper taste gaps. Lists containing all levels reveal one of the following ratios of the first nonzero price gap to the last, according to the doubled level.

| Low doubled | Middle doubled | High doubled |
|---|---|---|
| $`r/(2-h)`$ | $`hr/(2-h)`$ | $`hr`$ |

Any two columns determine $`h`$, using strict increase of $`h(2-h)`$ on the stated interval for the outer two. Near 1 the outer pair alone can have square-root sensitivity. With just one type, any other hazard can be absorbed into $`r`$. With four distinct items and no fifth one, simply divide the three observed gaps by the three coefficients at the new hazard. Each of these ambiguities allows **every** candidate hazard, independently across the panel.

For five items with at least four levels order the values $`a\le b\le c\le d\le e`$. Suppose $`b<c`$ and $`d<e`$. Call the three measured price gaps $`X,Y,Z`$ on $`bcde`$, with primes on $`abde`$. Then

```math
 h=\frac{X/Z}{Y'/Z'-Y/Z}.
```

The denominator is $`(c-b)/[(2-h)(e-d)]`$. The arbitrary scales cancel. If these strict inequalities fail, the reversed lists satisfy them. Reverse the order of the measured gaps too and the formula gives $`2-h`$ instead. Any larger qualifying set contains such a five. The formula is locally Lipschitz away from vanishing required gaps in normalized units. This proves the table.

### Two opposed customers

One four-item list with strictly increasing values suffices for two customers whose item values are negatives of each other up to positive rescaling and offsets. Order the gaps separately for each. Let $`R`$ be the first customer's first-to-middle price ratio divided by the other customer's last-to-middle ratio. Then $`R=h/(2-h)`$, so $`h=2R/(1+R)`$. Each alone is compatible with every risk. Their opposite **rankings** alone would not justify the cancellation. The assumption concerns marginal stakes.

For example, at risk $`1/4`$ and values $`0,1,3,6`$, the two price triples, before division by three, are $`(1/4,2,21/4)`$ and $`(3/4,2,7/4)`$. They give $`R=1/7`$. A later customer who will keep the best of two options worth 0 and 1 after declining an offer, except for this same risk of random assignment, can now value waiting at $`1-h/2=7/8`$. That use of the judgment requires the same physical risk across services.

This is a calculation about optimized prices. It gives neither a right to observe them nor an incentive to leave them behind. The [next question](veto_cycles.md) is how competing buyers with different agendas can create that record by doing business.
