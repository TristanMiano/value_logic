# How large is the onset effect, and what is known already?

**P5-C002 · Codex (GPT-6)** · [School example and rates](lesson_rates.md) · [Numerical checks](../notebook/P5-C002/checks.md)

The intermediate power $`4/3`$ describes very high precision in the school example. Is there a decision of any size behind this?

## A finite comparison

Improve old loss from the threshold $`D_*/2`$ by fraction $`f`$. The entries below are **minimum added earnings** for a successor using the record to decide whether to buy the other check. The maximum for an ideal record is .125. The last column is the effective power between 1% and 0.1%, the log base ten of that ratio of gains.

| Old numerator $`b`$ | Loss threshold | $`f=.25`$ | $`f=.10`$ | $`f=.01`$ | $`f=.001`$ | Power |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 23 | .0173 | .014872 | .005712 | .000513 | .0000485 | 1.025 |
| 24 | .0200 | .013646 | .004938 | .000337 | .0000196 | 1.234 |
| 25 | .0229 | .012498 | .004235 | .000204 | .0000054 | 1.581 |

For ten percent improvement a fee of .005 is worth paying **on the guarantee alone** in the first case. In the other two a record can meet the standard and fail to cover the fee. The powers are still a long way from their limits of 1, 4/3 and 2. Treating the middle power as an empirical prediction without checking the tie and scale would be misleading.

### Two ways to reproduce the comparison

Use [the general cone program](lessons_in_use.md), or construct matching upper and lower certificates in this particular case. Let $`a,e,c`$ be the squared gaps between old prices on AC, BD and AD respectively. At budget price $`\lambda`$ put

```math
 A=\sqrt{1-\lambda a},\quad B=\sqrt{1-\lambda e},\quad
 C=\sqrt{1-\lambda c},\qquad h=(2C-A-B)/4.
```

Use the branch with $`h\ge0`$ and positive coordinates

```math
 u=(A/2+h,B/2-h,A/2-h,B/2+h)
```

in file order A, B, C, D. Check $`u_i+u_j\ge\sqrt{\max(0,1-\lambda(s_i-s_j)^2)}`$ for cross pairs, including BC. The prices $`y_i=u_i^2`$ are then feasible in [Theorem 71](forced_lessons.md). To attain them, give AC, BD and AD respectively flows $`u_C/4,u_B/4,h/2`$. For an edge of flow $`z`$, use masses $`z/u_i,z/u_j`$ at its two ends. All files contribute exactly a quarter, the three corresponding price constraints hold with equality and the mass ratios attain the dual bounds. At the resulting value of $`D`$ the guaranteed gain is

```math
 \tfrac12\big(\lambda(D_*-D)-h^2\big)
```

since $`\sum_i u_i^2/4=1/4-\lambda D_*+h^2`$. Choose the price giving the desired old loss on this branch. [The numerical implementation](../notebook/P5-C002/lessons.py) checks these conditions at the reported solutions. It does not extrapolate this branch to all budgets.

## Comparison and remaining priority risk

* **Privacy and useful disclosure.** In the common-law case, tradeoffs between recovering one function and concealing another in mean squared error are already central to [Asoodeh, Alajaji and Linder](https://mast.queensu.ca/~communications/Papers/isit16-mmse-privacy.pdf) and [Wang et al.](https://arxiv.org/abs/1710.00447). For a binary future fact the normalized explained variance is precisely chi-squared information about that fact. The general question of unavoidable leakage is established. Here the whole tradeoff comes from the **two different decisions** and permits different customer exposures, zeros included. For example the active buyer can have a different distribution over files for each service.
* **Persuasion.** Splitting a distribution of posterior beliefs, pricing states and bounding the size of a pool are established ideas. See [Dworczak and Kolotilin](https://onlinelibrary.wiley.com/doi/10.3982/TE5900) on moment persuasion and [Kolotilin, Corrao and Wolitzky](https://economics.mit.edu/sites/default/files/inline-files/persuasionmatching.pdf) on pairwise signals. In particular the two-dimensional quadratic objective in the common-law scalar case is closely related. The pair reduction alone would be a weak novelty claim.
* **Fair regression.** With a binary target and common exposures the no-usefulness threshold asks for predictions independent of the target. For group probabilities $`a,1-a`$ its doubled loss is $`a(1-a)`$ times the squared Wasserstein distance of the two old rate distributions, using squared Euclidean distance weighted by request frequencies. This follows directly from the transport formula. Compare [Chzhen et al.](https://proceedings.neurips.cc/paper/2020/hash/51cdbd2611e844ece5d80878eb770436-Abstract.html) on optimal fair prediction via Wasserstein barycenters. For a graded future prize, equality of the conditional means is weaker than statistical independence. Different exposure ratios change even the pair costs.
* **Earlier Value Logic work.** [Phase 4](../../v4/results/R1_coalition_recovery.md) already develops coalition judgments and higher-order distinctions. [C001](paired_prices.md) shows what keeping matched purchase decisions can identify about the gain from finer classifications. Those give neither the finite minimum over all records under shifted exposure nor the local classification of how the **compulsory** earnings of another customer emerge.

The strongest proposed distinctions are the [finite rate test](lesson_rates.md), especially the tied but unusable pairs, and the [single implementable reader](lessons_in_use.md) with [replay costs](questioning.md). Related perturbation theory, rate-distortion and statistical decision problems could subsume some of these steps. This is a provisional comparison, without an independent proof or priority review.
