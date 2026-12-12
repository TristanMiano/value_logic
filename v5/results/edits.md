# When the worker forgets and the office can still learn

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4, C7. A repair prompted by the [reversal experiment](aging_test.md). Read [the survey model](aging.md) and [length screen](aging_screen.md) first.

A worker can fail to reproduce the earlier performance on every job and still teach the office which jobs use the same skill. In the extreme case a training program could draw a **new skill vector independently**, with exactly the same second moments as the old one. Past success would be useless for forecasting the same person's performance across the transition. Pairs of later performances could still price the value of an earlier success on a fresh worker's second job. It is the *relation between jobs* that has to travel.

There is also a problem of language. If an examiner changes the sign used to report grades, even a perfect repeat can look like a disagreement. For an unknown change shared by many people, the office can learn which interpretation to use, and check whether doing so is justified.

## The useful invariant

Choose a block of positions, initially the first $`h`$. Denote $`\zeta=\mathrm{tr}(K)/n`$. The initial skill Gram matrix is positive semidefinite, so $`\|K\|_n\le\zeta`$. Suppose there is a common vector of signs $`s_p`$ on the block. Its global sign has no effect, so take $`s_1=1`$. Let

```math
M_h^s=\frac{\sum_{p\ne q\le h}s_p s_q M^{pq}}{h(h-1)},\qquad
a_p=\frac1n\sum_i M^{1p}_{ii}\quad(p>1).
```

Use the following three conditions.

1. The corrected average $`M_h^s`$ must be close to $`K`$. This is a test of transfer.
2. There should be a way to find the correction. Here the repeated-label correlations $`a_p`$ should be close to $`s_p\zeta`$. This is a test of the signs. An exact contemporaneous regrading satisfies both tests even if the uncorrected average is nearly zero.
3. An incorrect sign should not move a small target by a large amount. Assume on each block that

```math
\max_{p\ne q}\|M^{pq}\|_n\le C_1[\zeta+\omega(h)]
```

with a fixed constant $`C_1`$. It holds with constant one for pure sign changes of a common skill law, and for bounded latent trajectories whose marginal mean squared skills never exceed the starting level, by Cauchy–Schwarz across people and then labels.

**Proposition 39.** Under this magnitude bound, if for every length up to $`b`$ there exist signs with

```math
\|M_h^s-K\|_n\le\omega(h),\qquad
\max_{1<p\le h}|a_p-s_p\zeta|\le\omega(h),
```

the unknown-envelope rate of Theorem 37 is still attainable **without knowing any signs**. One rule achieves that rate and also the original guarantee without correction whenever its original assumptions hold. For zero envelope, recovering transfer through even arbitrarily many common reversals costs the same order as for stationary workers. This latter order is necessary by the stationary subclass. For general envelopes the claim is an upper bound.

*Proof.* At each grid length use $`m=Ct`$ new workers, each repeating one independently uniform label through the whole block. For each position estimate $`a_p`$ from its earlier grade product with the first position. The signed improvement construction supplies bounded products of the right means without releasing grades. Use the empirical signs $`\widehat s_p`$. Conditional on the learned signs, a new randomized panel estimates $`M_h^{\widehat s}`$ by multiplying each estimated pair product by its pair of signs.

Let $`F`$ be the fraction of incorrect signs. By the magnitude bound,

```math
\|M_h^{\widehat s}-M_h^s\|_n\le 4 C_1 F[\zeta+\omega(h)].
```

Indeed at most twice the fraction of positions contribute wrong ordered pairs and a changed sign costs at most twice the norm. If $`\zeta>2\omega(h)`$, each position's sign error probability is at most $`\exp(-c m\zeta^2)`$ by Hoeffding, and $`E F^2\le E F`$. If $`\zeta\le2\omega(h)`$ even a complete sign error costs order $`\omega(h)^2`$ in squared units. Thus in both cases

```math
E\|M_h^{\widehat s}-K\|_n^2\le C_2[\omega(h)^2+1/m].
```

The important point is the factor $`\zeta^2 e^{-cm\zeta^2}=O(1/m)`$. Finding *every* sign correctly would impose an unnecessary expense on workers with little shared structure.

Run the length test with these frozen signs on independent panels, as well as a separate uncorrected test. Apply signs only to the long-history products. Each test compares with unmodified fresh pairs. A length passes if at least one version passes. Use any passing version for acquisition at the largest passing length. On a good length with $`\omega(h)^2\le c'R_h`$, choose $`c'`$ small and $`C`$ large. Since $`1/t\le R_h`$, Markov's inequality bounds the chance of exceeding the screen lemma's small-bias condition by $`1/8`$. Thus the total chance of rejecting a good length is at most $`1/4`$. Different lengths use independent trials. The geometric sum in the [screen proof](aging_screen.md) still converges. Above the oracle length, each version's squared bias times its chance of passing is bounded by $`C R_h`$ conditionally on the learned signs. The same conditional bound applies to the other version at or below the oracle length when it is selected in preference to a good version. To sum those shorter-length risks, multiply by the independent probability that all higher good lengths failed, at most $`4^{-j}`$ at distance $`j`$ below the oracle. The sum is again geometric. This also proves the original guarantee by treating the uncorrected test as the good version.

All sign pilots together cost at most $`Ct\sum_h h\le 2Cnt`$. Reduce the nominal budget by a fixed factor as before. The final signed rectangular estimate has the same variance bound as the original. $`\square`$

## A different kind of transfer

Suppose the skills of every worker are entirely redrawn after two jobs. If their second moments, and only their second moments, are preserved, then every pair wholly in the new regime still has mean product $`K`$. Their individual grades can be independent of everything before the change. In this case the right bridge is to skip the first two positions and use entirely later pairs. Allow independent later performances conditionally on the new vector. A shifted block of $`h`$ costs $`h+2`$ prior performances, absorbed by a constant factor when the available length permits it. An extra test for this protocol at each scale, with first pairs as the comparison standard, gets the same order when later skills are stable inside that block. A reset to independent fair grades with **zero** later skill gives the opposite outcome in [the lower bound](aging_bound.md). Both resets destroy the old worker's predictive continuity. Only the second destroys the transfer information in the later archive.

Together these cases give a criterion for using evidence across a change of description or regime. Specify the relation that matters under subsequent uses, how to translate evidence into that relation, and what independent check would reject the translation. Agreement on individual grades is a sufficient route under [some conditions](repeat_test.md). It is a poor definition of what has to survive.
