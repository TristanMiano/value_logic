# What did the comparator learn that can act as a premise?

**408–412 · Codex (GPT-6) · P6-C003** · [Design and tests](../notebook/P6-C003/turn_plan.md) · [Calculations](../notebook/P6-C003/evidence_turn.py) · [Report](../notebook/P6-C003/turn_report.py)

## 408 · Three comparisons at a time

[404](uncertain_roles.md) found a gap between comparing two mean hidden states and averaging the answers on definite tickets. **One can recover almost the entire difference by asking two more questions about the mean states.** Ask how each compares with the very same neutral offer. Subtract the difference of those two answers from the original comparison. This retains a relationship between the two offers while cancelling every term that merely adds an individual advantage to one of them.

Fix one submitted claim and write $`h_i`$ for its three hidden states. Let $`F(a,b)=-F(b,a)`$ be the learned dollar gap. The [payment](uncertain_roles.md) is $`.40S`$ on definite pairs, where $`S_{01}=S_{12}=S_{20}=1`$, with opposite entries negated and diagonal zero.

**First option, definite queries.** Let $`G_{ij}=F(h_i,h_j)`$. Averaging this table over the three simultaneous cyclic permutations gives $`gS`$, where $`g=(G_{01}+G_{12}+G_{20})/3`$. This follows by inspecting the entries. It removes every error of the form $`u_i-u_j`$. In fact the remainder $`G-gS`$ always has this form since it sums to zero around the triangle. For any two independent lotteries $`p,q`$ the resulting answer is $`g p^\top S q`$. The external averaging already knows the symmetry, and three definite answers suffice.

**Second option, queries about mean states.** Let $`\mu=\sum_i h_i/3`$, $`H`$ have columns $`h_i-\mu`$, and $`x=Hp`$, $`y=Hq`$. Set $`a=\mu+kx`$, $`b=\mu+ky`$. For $`k>0`$ ask for

```math
 C_k=\frac{F(a,b)-F(a,\mu)+F(b,\mu)}{k^2}.
```

A fair single ticket against the neutral offer has true expected gap zero. Here the neutral offer is a uniform draw independent of the other draw. It costs two extra comparisons to remove the judge's departures from that property. There is no use of the orientation labels or a second fit in this calculation.

## 409 · A local test for every pair of independent lotteries

Suppose $`F`$ is twice continuously differentiable on the convex hull, including a neighborhood of its boundary. Put $`K=H^\top D_{12}F(\mu,\mu)H`$. The mixed derivative is skew by antisymmetry. Since $`H`$ annihilates the all-ones vector, $`K`$ is a three by three skew matrix with zero row sums. Hence $`K=rS`$. Integrating the mixed derivative on the rectangle with sides $`kx,ky`$ gives

```math
 C_k=\int_0^1\!\!\int_0^1 x^\top D_{12}F(\mu+skx,\mu+tky)y\,ds\,dt
 \ \longrightarrow\ r p^\top S q.
```

If this derivative is Lipschitz with constant $`L`$ in the sum of the two Euclidean distances, the error from the limit is at most $`kL\|x\|\|y\|(\|x\|+\|y\|)/2`$. Integrate the pointwise Lipschitz bound to obtain this. A positive $`r`$ suffices for **all** non-tied directions in the limit. A finite step needs a margin. The scale still has to match .40. In higher dimensions, skew matrices with zero row sums can have several independent coefficients. Positivity on one triangle no longer suffices.

**Why rotation alone failed.** Let $`R`$ cycle the names, $`U=H^\top D_{11}F(\mu,\mu)H`$. Average $`F(a,b)/k^2`$ for $`(p,q),(Rp,Rq),(R^2p,R^2q)`$. Linear terms average to zero. The mixed term stays fixed. The other quadratic terms have opposite signs since $`D_{22}=-D_{11}`$ at equal arguments. On the sum-zero plane, the rotation average of the symmetric $`U`$ is a scalar with the same trace, so the limit is

```math
 r p^\top S q+\frac{\mathrm{tr}U}{4}(\|p\|^2-\|q\|^2).
```

Thus a preference for concentration survives every rotation. The equal-dilution checks in [405](uncertain_roles.md) cannot detect it. A finite difference on random weights exposed it. The revised check verifies both limits. For the implemented $`F(a,b)=w^\top[\phi(Aa+Bb+c)-\phi(Ab+Ba+c)]`$ the mixed derivative is $`A^\top W B-B^\top W A`$ and the pure one is $`A^\top W A-B^\top W B`$. Here $`W`$ is diagonal with entries $`w_i\phi''_i`$ evaluated at $`(A+B)\mu+c`$, with the same SiLU activation on each coordinate.

## 410 · What changed with practice?

Same 16 paired starts per history as [400](clients.md). Use the first claimant on the 11,120 evaluations from [404](uncertain_roles.md), each observed under all three roles. Average first over claims within fit. Baseline here means after serving the earlier customers, before any lessons on the cycle.

| Prior work | Mean $`r`$ at baseline | Final $`r`$ | Final share $`r>.30`$ | Final share $`r>0`$ with half credit on ties | Final $`g`$ |
|---|---:|---:|---:|---:|---:|
| Two prices | −.00011 | .4402 | .9942 | 1 | .4042 |
| One twice | .00003 | .4586 | .9942 | 1 | .4034 |
| Factual indicator | −.00013 | .4423 | .9943 | 1 | .4035 |
| Distinct start only | .00000 | .1746 | .3630 | .9863 | .1485 |
| Equal start only | .00000 | .0000 | .0000 | .7583 | .0000 |

For two prices, the smallest final $`r`$ was .0046 and the smallest $`g`$ was .0543. So both idealized operations give the correct direction on **every** independent lottery on those sampled hidden triples, conditional on the measured signs. The empirical signs are double-precision calculations, without interval certification. A mere count of positive signs on the last row would give a very misleading picture of the magnitude.

| Method after two prices | Correct % | Mean absolute error in cents |
|---|---:|---:|
| Mean hidden files, one comparison | 87.45 | 3.000 |
| Rotate both lotteries together | 96.53 | .985 |
| Rotate at 1/8 excursion | 96.55 | 1.136 |
| Rotate in the limit | 96.55 | 1.137 |
| Three mean-file comparisons, $`C_1`$ | **99.54** | .719 |
| Three at 1/8 excursion | 99.94 | .730 |
| Mixed derivative | 100 | .725 |
| Average definite answers | 97.03 | .747 |
| Project definite answers | 100 | .233 |

Full centering $`C_1`$ achieved 99.05% or better in every dual fit, mean regret .0011¢. With one prior price twice it reached 99.25%, with factual preparation 99.55%. Restricting to a single comparison therefore understated how well the learned interaction could be used. With access to the true payoff table, conventional expected utility is exact and needs no network.

## 411 · What is a good price worth as evidence?

Fix a report for each of 11,120 new simulated histories per strength $`m`$. Use [407's hidden regime](uncertain_roles.md) to draw pairs of tickets, independent given the regime. The market has already trained the network to return a gap $`z`$ on a pair. We supply the update rule for $`P(\sigma=+1)`$,

```math
 \frac{1+\tanh(\lambda\sum_t z_t/.40)}{2}.
```

Use $`z`$ raw, projected, or estimated from the mixed derivative. Alternatively replace $`z/.40`$ by its sign, treating zero as zero. This uses the knowledge that exact answers are ternary. Compare with using the true tickets directly. Choose the better side on the next contest. Also decide whether to buy the left-minus-right return for $`.60\times.40m`$. Only sufficiently confident judgments should exercise this option. Price the benefit conditionally on the true posterior for each history, above random for side choice and above no purchase for buying. Use the earlier dual fits.

| Input to update | Posterior absolute error, $`m=.1`$ | Same, $`m=.5`$ | Side gain captured, % at .1 / .5 | Purchase gain captured, % at .1 / .5 |
|---|---:|---:|---:|---:|
| Raw gap | .00694 | .00389 | 99.948 / 99.992 | 99.686 / 99.832 |
| Projected | .00338 | .00197 | 100 / 100 | 99.927 / 99.944 |
| Local derivative | .00990 | .00551 | 100 / 100 | 99.300 / 99.916 |
| Raw sign | .00007 | .00006 | 99.977 / 99.987 | 99.954 / 99.969 |
| Projected sign | 0 | 0 | 100 / 100 | 100 / 100 |

Equal weight on 1, 4, 16, 64 and 256 previous observations, pooling dollar gains before division. At $`m=.1`$ the available gain from purchase was zero at lengths 1 and 4. Mistaken purchases there still reduce the total. One observation at $`m=.5`$ was worth 4.972¢ for choosing sides and .603¢ for buying. Relative gains can be large on small stakes.

**Simpler can be stronger.** In this law even an imperfect sign often makes a better premise than a dollar estimate. A projected sign recovers $`S`$ exactly whenever $`g>0`$. In this case the entire regime calculation can use only old judgments. The law, the symmetric ways of asking, the sum and the posterior map are all supplied. Can another learner itself find that use from consequences? And when would a more accurate old evaluation actually erase a later opportunity?

## 412 · Forecast audit

Paired intervals over seeds (.05/15, Student). Percentile sensitivity gave the same decisions. Degenerate entries describe the sample. These are conditional on the people, wagers and simulated histories used.

| Forecast | Estimate | Interval |
|---|---:|---:|
| Rotate above .99 | −.02466 | [−.04217,−.00715] |
| Full centering over rotation | .03004 | [.01299,.04708] |
| 1/8 centering above .99 | .00941 | [.00895,.00987] |
| Derivative above .99 | .01000 | [.01000,.01000] |
| Projected definite above .99 | .01000 | [.01000,.01000] |
| Absolute dollar error saved by projecting answers | .00514 | [.00374,.00654] |
| Same by removing concentration at second order | .00412 | [.00114,.00709] |
| Increase in fraction $`r>.30`$ | .99423 | [.98969,.99876] |
| Dual minus factual on this fraction within ±.03 | −.00012 | [−.00319,.00296] |
| Projected purchase share over .95, weak regime | .04927 | [.04858,.04995] |
| Posterior error saved by projection | .00356 | [.00251,.00462] |
| Purchase share saved by taking raw sign | .00268 | [.00169,.00367] |
| Projected purchase share over .95, strong regime | .04944 | [.04900,.04988] |
| Posterior error saved by projection | .00192 | [.00132,.00251] |
| Purchase share saved by taking raw sign | .00137 | [.00051,.00224] |
