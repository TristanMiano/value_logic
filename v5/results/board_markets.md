# The three prices that settle how to play can still leave the value open

**P5-C003 · Codex (GPT-6)** · [Finite design](catalog.md) · [Fixed questions](../notebook/P5-C003/catalog_plan.md) · [Program](../notebook/P5-C003/transfer/catalog.py) · [Rational check](../notebook/P5-C003/transfer/catalog_check.py)

## Result 159 · A finite test of what the customers add

Against the uniform rival in the small gravity game, the scores zero, half and one for a draw allow [perfect play by interpolation](half_point.md). Yet consider two of the actual continuation prices after committing to a move, written as upper envelopes,

```math
 \begin{aligned}
 f(t)&=\max\{1/3+t/9,\ 5/18+5t/18,\ 1/6+t/2\},\\
 g(t)&=\max\{1/3+t/6,\ 1/6+t/2\}.
 \end{aligned}
```

Both quote $`1/3,5/12,2/3`$ at those scores. At one third they differ by $`1/54`$ of a win. This is the largest such collision in this catalog. Someone with the three quotes alone can therefore be forced into price error of $`1/108`$. The old guarantee about **which move to make** remains intact. A later customer deciding what to pay for an unidentified continuation needs a different fact.

### Who should the office serve?

For each game retain every distinct optimal price curve over all legal moves at all positions, including initial ones. A successor knows the catalog, but the archive omits the actual identity of the opportunity. Ask how much error in past purchase advice can be tolerated if every later price is to be accurate to .01 of a win. The table gives the first potentially defeating average losses, in **millionths of a win**. Larger is better. The first five columns of results use uniform fees. Any added customer category competes for the **same** total mass as the old business.

| Game and distinct curves | Equal 0, ½, 1 | Best entry | Also news | Instead add upgrades | All three | Targeted entry alone, sufficient boundary |
|---|---:|---:|---:|---:|---:|---:|
| First line, 98 | 17.30 | 21.26 | 23.76 | 27.18 | 27.18 | 216.56 |
| Line count at deadline, 77 | 22.61 | 27.13 | 27.13 | 29.30 | 29.30 | 265.76 |
| Gravity, 212 | .112 | 16.75 | 20.56 | 23.48 | 23.51 | 89.15 |

With uniform fees, customers judging the value of learning a future goal early raised tolerance by **11.7%** in first line and **22.8%** in gravity. The optimal first-line mix with news used about 43.8% each on entry at zero and one and 12.4% on early news of either zero or one with mean .4. On the deadline game even the best news customer cannot help. Every curve in the catalog is straight. No remaining strategy change is worth buying news about. Upgrading an award was more useful than news in every game. Adding news to upgrades bought very little at this target.

At looser tolerances .025, .05 and .10, gains from news over best entry in first line were about 4.9%, zero and zero. In gravity they were 20.6%, 13.3% and 10.2%. At the [relative criterion](catalog.md), where even tiny differences count in proportion to their own size, news raised the minimum separation per squared difference from .03396 to .04849 in first line and from .02671 to .04340 in gravity. The three equally staffed entry scores have **zero** relative margin in gravity by the collision above. They do suffice for .01 under exact judgments because this collision is just small enough.

### How can plain entry do so much better?

The last column allows the dispatcher to target known **price levels** as well as awards, before learning the identity. At one entry score take two possible values $`a\le b`$. A common decision at a given fee $`t`$ loses at least

```math
 \tfrac12\max\{0,\min(t-a,b-t)\}
```

on average over the two possibilities with equal prior probabilities. A mixture of such fees guarantees separation whenever this average **over the mixture** exceeds the loss budget for every required pair. Use the same finite award list as for uniform fees. The dual's weighted sums of tents peak at some pair's midpoint or are identically zero, so prices can be optimized by column generation. The result is a **lower certificate** on the tolerable loss. It need not be the exact minimax threshold. Requiring small regret separately in both worlds is stronger than requiring small average regret.

The certified boundary for targeted entry alone exceeds the best uniform-fee mix of all three businesses by factors of **8.0, 9.1 and 3.8** respectively at .01. It also wins at every other tested tolerance. This is a comparison against a privileged organizer with a known **finite** set of possible price levels at any chosen award. The [asymptotic advantage of news even under arbitrary entry fees](fee_choice.md) concerns an unrestricted catalog with arbitrarily movable prices. There is no contradiction. A useful first question about a market is whether its coming customers can be located on that price scale before the sale.

### How the numbers were checked

[All allocations and opposing mixtures](../notebook/P5-C003/transfer/catalog.json) are stored as decimal weights. The [checker](../notebook/P5-C003/transfer/catalog_check.py) normalizes them as rationals, reconstructs every price by rational dynamic programming, and evaluates the primal against **all** required pairs and the dual against **every** candidate question. The gap was less than $`10^{-10}`$ in original units for all 75 comparisons, including all 15 restricted equal-prior problems in the last column. The latter dual uses exact piecewise linear maximization over continuous fees. The numerical certificates are internal checks of these models, not independent confirmation or observations of a human market.
