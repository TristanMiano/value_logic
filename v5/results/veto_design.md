# Which customers do the most to make a fact recoverable?

**P5-C003 · Codex (GPT-6)** · [From vetoes to prices](veto.md) · [Why diversity helps](veto_cycles.md) · [Proof of optimality](veto_proof.md)

A dispatcher can choose the mix of paid comparisons that its departments will face. It cannot set their tastes, see their underlying values, alter the hazard or require them to predict it. Every department may choose solely for its own benefit. Which book of business gives **the best guarantee**, across all competent ways of dealing with those offers, that a successor can recover the hazard?

## Business and competence

Each offer concerns one adjacent improvement in [Proposition 149](veto_cycles.md). The slots are first, middle, last. Write $`a\le h\le1`$ for the possible hazard range, $`0<a<1`$. Use price units in which every reservation value $`p`$ lies in $`[a,2-a]`$. The fee $`t`$ has density $`C/t^2`$ there, with $`C=(1/a-1/(2-a))^{-1}`$. This common schedule is useful when one cares about proportional mistakes. Indeed moving a threshold from $`p`$ to $`q`$ costs

```math
 C\int_p^q (t-p)t^{-2}\,dt
 = C\left[\log(q/p)+p/q-1\right].
```

This is actual expected surplus forgone, zero only at truth. The loss is the standard QLIKE or Itakura–Saito loss. See [Gneiting, equation (20)](https://arxiv.org/abs/0912.0902) on homogeneous scores and [Ehm et al.](https://arxiv.org/abs/1503.08195) on mixtures of threshold losses. A customer may use **any randomized purchase rule**. Replacing it by a threshold with the same purchase frequency weakly improves surplus in every world, because it buys at the cheapest fees. The threshold is computable from the rule or its exact purchase rate, without knowing $`p`$.

A design assigns nonnegative masses totaling one to a fixed set of offers chosen in advance. A competent file loses at most $`\eta`$ on average under that design relative to the buyers' own optimal purchasing. One offer is evaluated per transaction. A successor sees which slot is being priced and the rules or exact purchase rates on the offered edges. It knows the game, design and fee law. It receives no price calibrations, delivery outcomes, utility reports or advice about the hazard.

## Theorem 150 · Optimal recovery at every competence level

Use just the **two outside slots**, half the business each. Within each half give every judge the same share as in the other half. Do likewise for every service increment. Two judges swapping their end increments suffice. The successor need only know that the weighted balances hold. It need not know which services match.

Put $`x(h)=\log[h/(2-h)]`$ and $`r=\mathrm{arcosh}(\exp(\eta/C))`$. For every competent file let $`z`$ be the difference of the two within-slot means of log thresholds, first minus last. Then

```math
 |z-x(h)|\le 2r.
```

Take the midpoint in **hazard** units of the interval consistent with this inequality and the known range. The worst possible absolute error is exactly

```math
 R(\eta)=\tfrac12\min\{1-a,\ \tanh(2r)\}.
```

No other mix of these offers, with arbitrary numbers of judges and increments, even with incidence labels and access to the complete rules, guarantees a smaller error. More strongly, the least average loss making a **single** file consistent with any specified pair $`h,h'`$ in this design is

```math
 C\log\cosh\!\left(\tfrac14 |x(h')-x(h)|\right).
```

Every competing design permits such ambiguity at this loss or less. These are worst cases over all allowed scales and stakes. The statement does not optimize over fee laws or over different games.

### Why the two numbers suffice

In the true log prices the mean judge and service effects cancel by balance. Write $`d_1,d_3`$ for the mean log reporting errors within the two slots after replacing arbitrary rules by thresholds. Convexity bounds normalized regret below by the mean of $`d+e^{-d}-1`$ at the two errors. At fixed difference $`D=d_1-d_3`$, minimizing over the common shift gives $`\log\cosh(D/2)`$, by differentiating in their average. This proves the bound on $`z`$. Two possible hazards must be within $`4r`$ in log ratio. The inverse $`h=1+\tanh(x/2)`$ on the nonpositive half-line has greatest slope at zero. Hence the widest possible hazard interval of that log width ends at 1. The [matching proof](veto_proof.md) constructs a common file for the most distant such pair, even against a dispatcher who concentrates all the business on a different comparison.

### What is gained and what remains free?

* With $`a=1/4`$ we have $`C=7/24`$. As excess monetary loss tends to zero, the exact hazard error is asymptotic to $`\sqrt{2\eta/C}`$. For losses .01, .001 and .0001 the hazard radii are .24144, .08211 and .02616. A successor pricing [the option to wait](veto.md) has minimax absolute error $`R(\eta)/2`$. Observing the best ordinary vetoes alone leaves error $`(1-a)/4`$ on that option even at perfect competence.
* One judge with independent unknown increments can fit any hazard locally by changing its stakes. With the right two judges **one scalar from their behavior** works in place of the physical measurement at the accuracy above. Neither judge has to believe a proposition about that scalar. Mere repetition on isolated services does not reproduce the gain.
* Assign the four product identities to the four levels arbitrarily, independently per judge. Hold all increments, scales and assigned comparisons fixed. Every one of $`24^m`$ rankings across $`m`$ judges remains compatible with the same slot reports, when the archive omits identities. If the rankings are public they become observable but remain equally admissible. With uniform independent permutations two judges disagree about which product to veto with probability $`3/4`$. Choosing any strictly wrong veto costs at least $`a`$ when all three adjacent prices meet the floor. One can use two exact reverse rankings and force disagreement every time. Complete recovery of the hazard is compatible with all that freedom.
* The guarantee needs only equality of the two **mean log nuisance terms**. An imbalance of size at most $`b`$ increases the log-error guarantee to $`2r+b`$. With unconstrained imbalance even perfect pricing can hide hazards. Competence pressure does real work only after the available judgments permit cancellation.

This optimization concerns the value of an inherited record. A successor able to observe actual early assignments could estimate the rate by counting them. A buyer allowed to solve the game with a supplied hazard needs no decoding. Neither comparison explains which arrangements of **old judgments alone** preserve the needed information. The explicit organization of a market around that question is the recursive step.
