# Which distinctions survive when a school has to pay for each symbol?

P7-C009 · Reef audit and extension · Codex (GPT-6) · December 20, 2026 Pacific · [Reef study](README.md) · [Original methods](method.md) · [Recheck](charges.py)

**Separate decision rights can force a precise common lesson, but the cost of teaching can reverse the conclusion.** At equal weights the ideal school changes directly from four symbols to two as the price per symbol rises. With two, the ordinary victory bit is optimal again, even when each client retains its own authority. With unequal weights a third symbol can be worth buying specifically to preserve a distinction needed by just one client.

This extension studies the ideal fixed-shelter problem. It followed the four prospective tests. Two further checks below reuse their observations.

## The price of serving each interest

A fight wins with probability $`p`$ and independently stings with probability $`q`$. With full scouting a threatened sting can deter the opponent. Both forced-duel clients want the win. The safety client counts a canceled fight as success, the tournament client as failure. Their respective expected seasonal scores for fighting are

$$
V=p,\qquad A=p+(1-p)q,\qquad B=p(1-q).
$$

Shelter yields $`1/2`$. Let both forced clients carry weight 1, safety weight $`a`$ and tournament weight $`b`$, with $`0\le a,b\le1`$. Put $`W=2+a+b`$. A school observes the exact case and sends one common symbol. Each client chooses separately, knowing the mean score for that symbol. Cases are either equally weighted on the [8 by 8 grid](emergence_plan.md) or drawn with independent uniform $`p,q`$ on [0,1]. This is a limit of perfect information and response, with no estimation or search cost.

**Price result.** Write $`H=E[(B-1/2)_+]`$. Its grid value is $`390/16384`$, its continuous value $`(\log 2)/8-1/16`$. The best weighted score with one symbol is $`1/2+a/(4W)`$. The **increments** to that score from buying each further symbol, in order, are

$$
\frac{1}{4W},\qquad
\frac{H\max(a,b)}{W},\qquad
\frac{H\min(a,b)}{W}.
$$

There is no further gain. At a fee $`c\ge0`$ per additional symbol take each increment exceeding the fee, with indifference at equality. This prices vocabulary size directly. It is a different contract from charging once per school.

| Equal weights | 1 symbol | 2 symbols | 3 symbols | 4 symbols |
|---|---:|---:|---:|---:|
| Grid | .56250 | .62500 | .63095 | .63690 |
| Continuous | .56250 | .62500 | .63104 | .63707 |

At equal weights the two final increments coincide at .005951 on the grid or .006036 in the continuum. **Three symbols are never strictly best** there. At a price between this threshold and .0625, distinguish only whether $`p>1/2`$. Safety always fights, tournament always shelters, and the forced-duel clients use the bit. In contrast, with $`a=1,b=.1`$ in the continuum the third and fourth symbols yield .007788 and .000779. A price of .003 buys three symbols. The school can now also tell safety when it should take shelter. It still pools the cases in which tournament would benefit from fighting with cases calling for shelter. The rarer interest loses an actionable distinction even though its owner remains free to choose.

A separate implication concerns **nearly** optimal schools. At equal weights, grid regret strictly below $`195/32768`$ requires all four distinct *reactions*, even if all four symbol names have always been available. The [per-cell bound](method.md#when-a-single-move-can-improve-any-wrong-code) further restricts assignment errors. Neither implies that an algorithm will reach this accuracy.

### Proof

Since $`A\ge V\ge B`$ remains true after any averaging, there are just four possible responses, with ties going to shelter. Number them from 0 through 3 in order of increasing willingness to fight. They let nobody fight, safety alone, safety plus the forced clients, or everyone. Their unnormalized gains over shelter are cumulative sums starting from zero and adding

$$
a(A-1/2),\qquad 2(V-1/2),\qquad b(B-1/2).
$$

For any subset of available responses, take the expected pointwise maximum of their gains. Maximizing this over subsets of size $`k`$ gives the best possible gain with $`k`$ symbols. This bounds every code because each induces at most $`k`$ responses. Conversely, assign each case to a maximizing response. Giving each group its own optimal responses can only improve the value. This argument also allows randomized encoders.

With one symbol, responses 1 and 2 tie on average. The shelter convention selects 1. The mean gain before division by $`W`$ is $`a/4`$. With all four, additionally earn $`1/4`$ from the positive part of the forced clients' gain and $`(a+b)H`$ from letting the other two depart from always fighting and always sheltering. Reflection $`p\mapsto1-p`$ exchanges the two outer gains. In the continuum

$$
H=\int_{1/2}^1\frac{(p-1/2)^2}{2p}\,dp
=\frac{\log 2}{8}-\frac1{16}.
$$

Omitting response 0 costs at least $`aH`$ on the cases where it was best. Likewise omitting 3 costs at least $`bH`$. Omitting response 1 costs at least $`aL`$, where

$$
L=E\!\left[\min\big((A-1/2)_+,\,2(1/2-V)_+\big)\right].
$$

Indeed, where 1 is ideal, switching to 0 forfeits $`a(A-1/2)`$ and switching to 2 or 3 forfeits at least $`2(1/2-V)`$. Use $`a\le1`$. Reflection gives $`bL`$ for omitting 2. In both models $`L>H`$. The grid gives $`L=1138/16384`$ by direct summation. In the continuum, for $`p\le1/4`$ the minimum is the first term, whose conditional expectation is $`1/[8(1-p)]`$. Thus $`L\ge1/32>H`$, using $`\log 2<3/4`$. This last bound follows by integrating the chord above $`1/x`$ on [1,2].

These four lower bounds concern disjoint cases. For three symbols, omitting the less valuable outer response attains the least of the bounds since the adjacent response remains available. With two symbols, omitting one response from each of the pairs (0,1) and (2,3) costs at least $`(a+b)H`$. Omitting both from the same pair forces the duel clients always to fight or always to shelter, losing at least $`1/4>(a+b)H`$. Keeping 1 and 2 attains the bound by using just the victory sign. Subtract the losses from the full gain and divide by $`W`$. $`\square`$

## How much did the separate trade reveal?

The [shelter forecast](prices_plan.md) included a separate trade revealing which owner counts no raid as success. In the wholly variable six-option condition the forecaster got 70.26% of the private purchases right. A simple rule choosing the live judge appropriate to the revealed interest scored 70.29%. How well could *any* predictor do if it gave both owners of each pair the same forecast?

[Replaying](charges.py) the exact purchases for the [128 worlds](tables/price_worlds.csv) gives this joint table. The remaining options were never chosen. Pairs share the same public menu and policies. Their actual trial histories are private.

| Safety choice by tournament choice | Incumbent | Live B | Frozen B |
|---|---:|---:|---:|
| Incumbent | 2 | 55 | 21 |
| Live A | 86 | 1,017 | 394 |
| Frozen A | 22 | 310 | 141 |

A common answer can be right twice on the same pair only for the two coincident choices. Even giving a predictor the unordered pair of realized choices would let it score at most $`(2048+2)/4096\simeq50.049\%`$. This sharpens the [54.59% bound from marginal rates](method.md#what-the-price-forecast-knows). The model exceeds this sharper ceiling by 20.21 percentage points. This is an inequality on the observed pairs, including in expectation for a randomized common answer. An owner identifier correlated with a private interest could also relax the restriction. The result does not single out a unique estimation method.

## A better school or a worse incumbent?

The [repair](repair_plan.md) increased the benefit of paid replacement. This could happen merely by making the default worse. Reconstruct the level attained under each default V on the same 128 deployment worlds with scouting. If $`D`$ denotes the default decision to fight, its average success over the two scouted clients is $`1/2+E[D(p-1/2)(1-q)]`$. The [recorded replacement gain](tables/repair_use.csv) deducts .02 for each switch.

| School | Free V | Change from paid choice | Final net success |
|---|---:|---:|---:|
| Original Open | .56150 | .04863 | .61013 |
| Merge equivalent reactions | .56155 | .06641 | .62795 |

The improvement survives at the level of expected owner success, **+.01782** after switching fees. Nearly the entire change comes from more valuable switches. This comparison includes the search changes accompanying the merger proposal. In particular it does not isolate the value of disclosing client reactions. A [random merger](README.md#could-evolution-find-the-lesson-without-being-given-it) can also recover the school.

## Recheck and review

Run `python v7/notebook/P7-C009/ecology/charges.py` from the repository root in the [same environment](method.md#reproduction). The script checks the grid increments by exact enumeration of all 15 nonempty response subsets at 81 weight pairs. It replays the six-option choices in the 311000 series. It reconstructs the old Open winners and the 313000 series of deployment histories. For the merger condition it uses the canonical partition, since [all recorded Use winners](tables/repair_worlds.csv) recovered it up to renaming. Net changes use the original saved averages, preserving the realized purchase panels. All new numerical summaries are descriptive. No extra independent observations are claimed.

**AIM_BALANCE review, Codex (GPT-6), December 20, 2026 Pacific.** I separately checked the four reef plans, their implementations, tables and proofs against C1, C2, C5 and C7. I found no blocking defect. I tested whether the improved switch benefit concealed a worse incumbent and whether granting separate decision rights alone forced the whole lesson. Prices and the weight of each client delimit the positive representational claim. In the six-option test with uniform shelter, a forecast based on the revealed stake beats any common forecast, even though a simpler stake-aware rule matches it. **EXPLORATION_MODE review, same reviewer, date and scope.** The failure of a general inference from large switching gains motivated the level check. The successful partition argument led to unequal client weights, a resource charge and an extension from the training grid to continuous cases. The exact lesson still assumes access to the true case. The next test is whether noisy, finite schools spend an extra symbol on the predicted rare client near the price threshold or use it to improve another client's estimate. These are same-model checks and a self-review of the extension. They confer no third-party endorsement.
