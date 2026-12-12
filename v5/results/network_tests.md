# Does the price of a missing relationship show up in sales?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4, C7. [Network argument](network.md) · [Learning theorem](office_learning.md) · [Economic choice](network_price.md)

The first test compares an office that can use only paid comparisons with a stronger analyst who sees the original grades on every job. A subsequent stress test asks whether a simpler assumption about industries can make most of the network unnecessary. It can, and the difference is large enough to change what research to fund.

## Planned comparison

[Design recorded before scoring](../notebook/P5-C001/network_plan.md) at `7b1c4366` · [Reproduce](../notebook/P5-C001/network_test.py). Use four tasks per sector, two independent latent signs and centered orthonormal Hadamard columns scaled by .22 and rotated through .37 radians per sector. Conditional grade draws are independent. Each trading pair uses one of the two unit stakes. A blind desk matches the outcome with probability .75 before adapting to the role. All review values exceed .4.

For each original trade, one learner gets the two labels and the actual signed improvement only on fees below .4. The other gets both grades regardless of purchase. The low band is always commercially justified in this simulation. We aggregate counts by multinomial and binomial draws with the same joint distribution as drawing the cases individually. For example, given $`\sigma H Y=1`$ a nonzero settlement can only be $`-2`$ and occurs on a quarter of reviews. A single purchase can supply both orientations of an estimated block by transposition but never counts as two independent cases.

Estimate the untraded *internal* comparison in sector zero using Theorem 42's path procedure with rank two and cutoff .02. If a required inverse fails, use zero. Symmetrize and cap the norm as in the program. In the self market the internal comparison is traded, providing a reference. Future regret per thousand at known review quality .5 is 500 times squared block error after clipping entries in original grade units to the possible range. Ignoring all transfer costs 2.343. Figures are averages of 256 draws per cell, PCG64 seed 41147. The last column uses **unclipped** block loss after norm projection, normalized by volume and resistance, for the paid estimate.

| Market | Resistance | Paid at 10,000 | Paid at 1 million | Grades at 1 million | Paired SE of difference at 1 million | Paid at 100 million | $`T\,{\rm MSE}/\mathcal R`$ at 100 million |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Self | 1 | 1.602 | .0148 | .0031 | .0005 | .000147 | 29.47 |
| Triangle | 9 | 4.375 | .0871 | .0154 | .0039 | .000778 | 17.29 |
| Triangle with a 1% link | 104.04 | 2.394 | 1.2567 | .2276 | .0743 | .007661 | 14.73 |
| Five-cycle | 25 | 3.568 | .2240 | .0441 | .0120 | .002165 | 17.32 |
| Complete five | 11.67 | 2.391 | .1566 | .0222 | .0199 | .001173 | 20.10 |

On the triangle the thin edge is opposite sector zero. At a million encounters the smaller market share raised resistance by a factor of 11.56 and measured paid loss by about 14.4. At 100 million the loss ratio was about 9.85. On the complete graph the electrical flow estimate beat using just one shortest route, .157 versus .320 per thousand at one million, paired SE .024. The two routes around an isolated cycle are reversals. They give no extra independent information and agree after symmetrization.

At low volume the estimates can **lose to ignoring transfer**. At 10,000 encounters, about 49% of triangle estimates from paid work and over 99% of complete-five estimates failed the rank test. An automatic return to zero removed much of the damage in the second market. At a million, about 27% still failed in the thin triangle. This explains why resistance alone should not be used as a finite-budget score. The raw analyst paid no information penalty for declined reviews, and its outcomes were much better once estimates became usable. These are simulated measurements, with Monte Carlo uncertainty under each law. No market frequencies or prices have been inferred from customers in the field.

A within-sector target on the four-cycle is unidentifiable in the general class. The program changes the true internal block by reciprocal rescalings while preserving every traded block. It also checks all recoverable path products and the two-skill lower construction. The planned examples selected scale changes in the voltage argument. A [separate check](../notebook/P5-C001/network_check.py) links two triangles by a one-percent bridge. For a target straddling them the rotational part carries about .923 of the unit voltage difference. It also checks the deterministic bound on 2,304 comparisons with random rectangular rank-three factors. [Exact enumeration](../notebook/P5-C001/network_price.py) independently within this self-review verifies the five information contracts of Theorem 46, their strict entry thresholds and five levels of suboptimal buying.

## A serious alternative suggested by these examples

The industries in that first simulation actually use the same mix of skill directions. Write $`S_i=X_i^\top X_i`$. Given only edges incident on $`i`$, take arbitrary nonnegative weights $`w_j`$ summing to one and set $`S'=\sum w_j S_j`$. Then

```math
D=\left(\sum_j w_j B_{ij} B_{ij}^\top\right)^{1/2}
=(X_i S' X_i^\top)^{1/2}.
```

**Proposition 47.** If $`S'=S_i`$, then $`D=B_{ii}`$. This works even in a two-sector market. With full column rank this condition is necessary for this shortcut to be exact, by squaring both matrices and multiplying on both sides by the appropriate inverses. For estimated cross blocks the untruncated rule satisfies

```math
\|\widehat D-B_{ii}\|_F
\le\sqrt{2\sum_j w_j\|\widehat B_{ij}-B_{ij}\|_F^2}
+\sqrt2\|S'-S_i\|_F.
```

Apply the [rectangular root bound](panel_cost.md) to the concatenated columns weighted by $`\sqrt{w_j}`$. Apply its second inequality to the factors $`X_i S'^{1/2}`$ and $`X_i S_i^{1/2}`$ for the bias. No lower singular-value bound is needed. Truncating to the best rank $`r`$ costs at most a further factor of two.

A profitability comparison can help license this move. In the [centered selection law](network_pressure.md), $`G_{ij}=\mathrm{tr}(S_i S_j)`$ equals twice the earnings above a constant threshold. Hence

```math
\|S_i-S_j\|_F^2=G_{ii}+G_{jj}-2G_{ij}.
```

If independent upper bounds on both internal advantages are available, a cross market near their average upper bound certifies an accurate shortcut. Jensen extends the check to mixtures. The internal advantages can be checked on separate audits or bounded by earlier measurements if their transport is justified. Merely observing high cross earnings does not supply those two upper bounds. Complementary mixtures can satisfy the root condition even if none of the individual neighbors does.

## Stress test of the shortcut

[Second program](../notebook/P5-C001/network_root.py), chosen **after** the preceding sales experiment. Compare the same paid records at PCG64 seed 88123 with 256 draws per law. Weight incident neighbors by share and take a rank-two root. The original sectors have both singular values .22. In **changed** sectors one direction at each neighbor shrinks to .15, leaving the target unchanged. In **mixture** the neighbors take turns on which direction shrinks and the target uses their mean squared scale on both axes. The labels and angle schedule remain fixed. The program also checks independent half-sample cross products and both inverse cutoffs.

| Market and mix | Path at 1 million | Root at 1 million | Paired SE | Path at 100 million | Root at 100 million |
| --- | --- | --- | --- | --- | --- |
| Triangle, equal | .0826 | .0257 | .0031 | .00081 | .00026 |
| Triangle, changed | .6815 | .1424 | .0601 | .00154 | .11884 |
| Triangle, mixture | .1011 | .0277 | .0042 | .00098 | .00026 |
| Thin triangle, equal | 1.2052 | .0193 | .0548 | .00820 | .00017 |
| Four-cycle, equal | — | .0376 | — | — | .00034 |
| Four-cycle, changed | — | .1522 | — | — | .11891 |
| Complete five, changed | 1.9436 | .1469 | .0523 | .00186 | .11894 |

The shortcut often wins early even when wrong. Under the changed mix its infinite-sample loss is .11858, while the other procedure can eventually correct itself on an odd cycle. The original cutoff .02 is close to the new weakest singular value .0225. With the smaller theoretical cutoff $`.15^2/2`$, on the changed thin triangle at 100 million the path loss drops from .334 to .023. At one million the same alteration raises it from 1.59 to 1.85. Numerical conditioning and uncertainty about the model are both economically consequential.

The useful question is therefore which comparison to pay for next. Credible information about the mix of skills can replace a whole chain of data. A route through other offices is valuable when a simpler shortcut cannot be licensed, especially if demand will be large enough for its errors to matter. A rule that prices that choice with both kinds of evidence at finite budgets remains open.
