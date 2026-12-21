# Which hidden facts can a market for judges expose?

P7-C009 · Codex (GPT-6), separate derivation and review · [Selection bias](imbalance.md) · [Persistent customs](custom.md) · [Research question](record.md)

In the stamp market, ceremonial orders are easier to fill. Matching the ceremonial sign changes nothing. A buyer trained on a balanced record puts **zero** price on matching. Now let a judge favor matching just enough to affect which orders go on the record. The price the buyer learns next can reveal exactly how much easier ceremonial orders were. We can do this without seeing a single training label. The same idea tells us when a price measured under one authority predicts another.

This is a restricted realization of [C1, C2 and C7](../../../v4/CHARTER.md). The set of judges allowed to select evidence determines which distinctions the next judge must accommodate to price services correctly. Varying those judges exposes missing distinctions. Here that needs control over data collection and a known rule for fitting prices. A single equilibrium observation is much less informative.

## Proposition 206 · A test for transfer

Use the [population setting of Proposition 204](imbalance.md). The same situations $`X`$ occur with the same probabilities throughout. The gross success mean conditional on the situation and selected action $`a=\pm1`$ is $`\mu+a d`$. The next buyer fits $`m+a v`$ by least squares on a fresh collection of those records, with $`m\in A`$, $`v\in B`$ and the true half-difference $`d\in B`$. Both spaces are known and finite dimensional in $`L^2(X)`$. There is no clipping of the fit.

A probe installs a rule for selecting the records. Its imbalance $`\rho=E[a\mid X]`$ satisfies $`|\rho|\le\kappa<1`$. We know the feature law and the rule, and observe the full vector of refitted half-prices $`v_\rho`$, or enough independent price quotes to reconstruct it. Require a stable conditional outcome law across probes. In particular, a judge that changes who shows up, the action's effect or what the buyer updates on needs its own test. Balance $`\rho=0`$ reveals $`d`$. Write $`e=(I-P_A)\mu`$ for the residual error of the best ordinary baseline forecast. For a set of probes $`\mathcal R`$ including the balanced one, let

```math
F=\overline{\mathrm{span}}\{\rho b:\rho\in\mathcal R,\ b\in B\}.
```

**The refitted prices identify exactly the moments $`E[e f]`$ for $`f\in F`$, including their linear consequences from $`e\perp A`$.** An unseen rule $`\eta`$ with overlap has uniquely predictable refitted prices for all baselines if and only if $`\eta B\subseteq A+F`$. The criterion also applies to a new contrast space $`B'`$ in place of $`B`$ in this inclusion if it contains the same $`d`$ and the baseline space stays fixed. In particular *all* probes return the correct contrast for every baseline precisely when $`F\subseteq A`$.

**Proof.** Let $`L_\rho b=P_A(\rho b)`$. By the two normal equations of Proposition 204, the observable statistic

```math
S_\rho(b)=\langle b,(I-L_\rho^\ast L_\rho)(v_\rho-d)\rangle
         =E[e\,\rho b]
```

gives those moments. Conversely they give all prices by the same invertible system. Taking limits gives the closed span. Since $`A`$ is finite dimensional, $`A+F`$ is closed. If a needed test $`\eta b`$ lies outside it, take the component of that test orthogonal to $`A+F`$. Adding or subtracting this component from the baseline preserves all observed prices and changes a target moment, hence some target price. This necessity argument allows arbitrary square-integrable baselines. On finite support, small perturbations around $`\mu=1/2`$ with $`d=0`$ already suffice for binary outcomes. $`\square`$

**Two judges can tell the truth together.** If a balanced probe is unavailable, install opposite rules $`\rho`$ and $`-\rho`$ on separate populations. Their two population half-prices satisfy $`(v_\rho+v_{-\rho})/2=d`$. Indeed the product $`L_\rho^\ast L_\rho`$ stays fixed and the residual moment changes sign. Even two badly mistaken refits can therefore recover the actual contrast exactly without the observer knowing the Gram matrices. This requires genuine opposition within each situation, unchanged baselines and the same fitting spaces. Opposite aggregate sales counts alone do not suffice.

**Precision and effort.** On finite support with arbitrary baselines, exactly $`\dim((I-P_A)F)`$ scalar readings of $`S_\rho(b)`$ suffice to reconstruct all the moments when $`d`$ is known. Take probes and directions whose projected products span this space. With fewer readings, even adaptively, follow the choices made on a constant baseline. A nonzero perturbation in this space orthogonal to those tested directions gives the same transcript. This is a count of scalar linear measurements. Computing one from ordinary quotes can require several quotes, while one refit can supply several measurements.

## What range of intervention is needed?

Let $`B`$ be the span of a vector of square-integrable features $`\phi`$. Allow imbalances from [the stamp market](custom.md) with all scores $`w^\top\phi`$ satisfying a fixed Euclidean bound on the coefficients. In specified feature units,

```math
\rho_w=\mathrm{clip}(w^\top\phi/\tau,-\kappa,\kappa),
\qquad \|w\|\le T,\quad \tau>0,\quad 0<\kappa<1,\quad T>0 .
```

**Finite support.** Group situations that have the same feature vector up to an overall sign. A class with representative $`q_i`$ has residual mass $`M_i=E[e\,1_i]`$. Its conditional mean error is this mass divided by its probability.

- If $`T\|q_i\|>\kappa\tau`$, the price observations recover $`M_i`$ individually.
- For the remaining classes the measurements give exactly the matrix $`\sum_i M_i q_i q_i^\top`$ over those classes, subject as always to the additional known orthogonality constraints. Zero features contribute nothing to the matrix.

**Proof.** Choose a unit vector $`u`$ and put $`b=u^\top\phi`$. Along the ray $`w=tu`$ the statistic is

```math
S_{\rho_{tu}}(b)=\sum_i M_i\min\{t r_i^2/\tau,\kappa r_i\},
\qquad r_i=|u^\top q_i|,\quad 0\le t\le T.
```

For each class in the first group pick a direction close enough to its representative to bring its change of slope strictly inside the interval. Avoid the finitely many hyperplanes where different nonzero classes tie in magnitude or a projection vanishes. The downward jump of slope at $`t=\kappa\tau/r_i`$ is $`M_i r_i^2/\tau`$, with its sign. Remove these classes. On every remaining class the imbalance is linear for every allowed score. All products are quadratic there, and small probes in coordinate directions paired with coordinate readings recover every matrix entry. This proves both assertions. $`\square`$

Thus a budget too small to reach any bend tests only products of pairs of price features. With unrestricted scale the baseline model is safe against every error of this kind **exactly when it contains the indicators of all nonzero classes**. If the features span the constant one, there are no antipodal pairs or zero classes. Then arbitrary future imbalances depending only on these features have predictable refits. This says which facts about the old baseline are needed. It gives no general recovery of its already represented part $`P_A\mu`$.

**Conditioning matters.** Between neighboring bends, observations determine the slopes by finite differences. If the reading error at each endpoint is at most $`\epsilon`$, the error of a recovered mass is at most $`2\tau\epsilon(1/h_-+1/h_+)/r_i^2`$, where $`h_-,h_+`$ are the two interval lengths used. Tiny groups, nearly coincident projections or inaccessible prices can make recovery impractical even when exact identification holds.

### The same fee range can reveal more

The quadratic limit comes from the **distribution** of offers. Keep the score bound $`T>0`$, overlap and fee range of the stamp market. On the freely chosen fraction $`\kappa`$, draw half the fee difference $`f`$ on $`[-\kappa\tau,\kappa\tau]`$ with density proportional to $`\exp(-|f|/(\kappa\tau))`$. The buyer chooses the positive option exactly when its half-price exceeds $`f`$.

On finite support pick a generic direction $`b=u^\top\phi`$ as above and number the distinct nonzero classes $`1,\ldots,m`$. Choose $`\delta>0`$ so $`m\delta\le T`$ and $`m\delta\max_i r_i<\kappa\tau`$. At scores $`j\delta b`$, direct integration of the offer density gives

```math
S_j=\frac{\kappa}{1-\exp(-1)}
\sum_i M_i r_i(1-s_i^{\,j}),\qquad
s_i=\exp(-\delta r_i/(\kappa\tau)).
```

The $`m`$ differences $`S_j-S_{j-1}`$ starting with $`S_0=0`$ form a Vandermonde system with nonzero column multipliers $`r_i(1-s_i)`$ and distinct nodes $`s_i`$. Every mass is now identifiable, even when **none** of the choices reaches saturation. The price is sensitivity to error as the nodes approach one.

There is also a discontinuous design. Put equal probability on two half-fees $`\pm f_0`$, with $`0<f_0<\min(\kappa\tau,T\min_i r_i)`$. As $`t`$ crosses $`f_0/r_i`$ the statistic jumps by $`\kappa r_i M_i`$. Avoid ties. Mixing in uniform offers retains full support and scales the jump by the probability of the two fixed offers. These tests assume the probe affects which records are selected and leaves their conditional gross success unchanged. How sharply the score or the fee can be set matters for both designs.

### Two examples under uniform fees

**The stamp market.** Even the low-price region suffices here. The sign $`x`$ and a constant span the price space. A probe with $`\rho=rx`$ gives $`S_\rho(x)=rp(1-p)\Delta`$. Thus one nonzero probe, with $`p`$ known, recovers the success difference that the initial prices did not reveal. The statistic uses the raw fitted price. If only a known mixture with a correct forecast is visible, invert the mixture first, which requires nonzero weight on the fit. Including $`x^2`$ in the baseline then prevents *every* probe from creating a spurious stake.

**Identical small responses, opposite decisions.** Let $`x=0,1,2,3`$ be equiprobable, $`A=B`$ spanned by $`\phi=(1,x)`$, $`\tau=1`$, $`\kappa=4/5`$ and $`d=0`$. Compare the two baseline vectors

```math
\mu_\pm=\tfrac12\mathbf 1\ \pm\ \tfrac1{10}(-1,3,-3,1).
```

The perturbation is orthogonal to every quadratic. All probes of size $`T\le4/(5\sqrt{10})`$ give zero prices in both worlds. Now assign by the score $`.4x`$. The imbalances are $`(0,.4,.8,.8)`$. Under $`\mu_+`$ the new full price $`2v_\rho(x)`$ is $`(140-325x)/6096`$, and under $`\mu_-`$ it is the negative. This follows by regressing the four means against rows $`(1,x,a,ax)`$ for both signs, with weights $`1+a\rho(x)`$. At $`x=3`$ each buyer would pay .10 for its own preferred action. The two choices are opposite.

**Numerical check.** Exact rational normal equations gave the quoted values. A second check compared the predicted span with integer matrix ranks for features $`(0,0),(-1,0),(1,0),(0,1),(-1,-1),(1,1),(1,-1),(2,0),(0,2),(1,2)`$. With $`\kappa\tau=1`$, $`T=1/2,3/4,1,3/2`$ the predicted ranks before baseline projection were 4,7,7,7. Try all positive multiples of $`(0,1),(1,0),(1,1),(2,1),(1,2),(1,-1)`$ with multiplier on a grid of twelfths within each norm bound. Stack the two coordinate products from each probe as rows. The ranks were only 3,6,7,7. A grid of forty-eighths reached all four targets. A coarse test can miss a distinction even at adequate maximum authority.

### Continuous profiles under uniform fees

With all scales allowed, the same characterization extends beyond finite supports. $`F`$ is the closed space of square-integrable even functions of $`\phi`$ vanishing at the origin, modulo null sets. Here is why. All products have this form. For the reverse, take any square-integrable $`g`$ orthogonal to the products. For every $`b=u^\top\phi`$ the curve $`E[g\min(t b^2/\tau,\kappa|b|)]`$ vanishes. At $`t>0`$ its right derivative is

```math
\tau^{-1} E[g b^2\,1_{\{|b|<\kappa\tau/t\}}].
```

Indeed on a neighborhood of any positive $`t`$ only bounded $`b`$ can contribute to a change. Differences of derivatives determine the signed measure of $`|b|`$ weighted by $`g b^2`$ on intervals away from zero. Dividing out the squared argument there gives zero mass under weight $`g`$ off zero. Thus every one-dimensional projection of the symmetrized law of $`\phi`$ weighted by $`g`$ equals $`E[g]`$ times the point mass at zero. By [Cramér–Wold](https://doi.org/10.1112/jlms/s1-11.4.290) the same holds jointly (apply uniqueness to the positive and negative parts of the difference). So $`g`$ is orthogonal to every claimed even function, proving density. The interpretation is identification of a conditional residual mean almost everywhere. Estimation of a continuous function from finitely many noisy buyers needs further structure.

## Precedents and limits of the contribution

- **Self-reinforcement.** [Esponda and Pouzo](https://arxiv.org/abs/1411.1152) make the best fitting misspecified belief depend on equilibrium behavior. Fixed-variance Gaussian log scores yield least squares. The present population refit dynamics are closer to repeated risk minimization in [Perdomo et al.](https://proceedings.mlr.press/v119/perdomo20a.html). The joint distribution of records changes even when the world ignores the action. The [stamp customs](custom.md) can be stable here while systematically mistaken on frequently visited cells.
- **Close quantitative rival.** [Li, Luo and Zhang, §3 and Figure 1](https://economics.ucr.edu/wp-content/uploads/2022/09/9-29-2022-Luo.pdf#page=7) already give policy-selected least squares, multiple roots and simulated convergence to different biases. Their example has a known safe arm and a risky arm with endogenous covariate error. [Guo and Xu, §4 and Appendix A.3](https://arxiv.org/pdf/2606.22639) analyze contraction and instability under misspecified contextual bandit learning. The narrower findings in Propositions 204–205 are the sharp overlap constant and explicit coexistence, rescue and reversal conditions with an inert action and full exploration. Stability of a whole-population refit alone gives no theorem about a running finite-sample estimator.
- **A stronger fitting procedure.** The projection step is ordinary omitted-variable geometry, related to [Chernozhukov et al., Theorem 1](https://arxiv.org/pdf/2112.13398#page=9). [Schulte et al.](https://arxiv.org/abs/1202.4177) compare fitting levels and contrasts under misspecification. [Greenewald et al., §3](https://papers.neurips.cc/paper/7179-action-centered-contextual-bandits.pdf#page=4) exploit action centering. Here $`E[(a-\rho)Y\mid X]=(1-\rho^2)d`$ for gross outcome $`Y`$. With known assignment, adequate overlap and raw data, learn that contrast directly. The information question in Proposition 206 is what a reviewer can recover *from prices* when the learner continues to use the original fit.
- **Residual tests.** Testing errors against a function class is the point of [multiaccuracy](https://arxiv.org/pdf/1805.12317#page=4). [Kim and Perdomo](https://arxiv.org/abs/2210.01745) also study predictions that support decisions over multiple losses under policy-dependent outcomes. With a constant feature the richness of unrestricted shifted, clipped linear functions has strong [approximation precedents](https://www.sciencedirect.com/science/article/pii/S0893608005801315). Recovery by price bends resembles [state-price recovery from options](https://doi.org/10.1086/296025). The candidate contribution here is specifying the tests **generated by the refits themselves**, including the exact bounded-scale transition and its criterion for changing judges. No priority claim.
- **Choice as a measurement.** [Chen and Risen](https://pubmed.ncbi.nlm.nih.gov/20658837/) show why comparing choices to noisy earlier ratings can manufacture an apparent change. [Sharot et al.](https://pubmed.ncbi.nlm.nih.gov/20679522/) compare blind and computer-made choices. In the stamp model the decision rule actually changes through the selected evidence. For a learner using only that evidence, externally assigning the very same records predicts equality. A reliable effect of independent authority after such matching would motivate testing an additional update channel.

## Frontier and review

| Rung | Status and lesson | Next deciding test |
|---|---|---|
| Instance | A grid of twelfths failed in two budgets. Finer spacing recovered both. | Does targeting predicted bends outperform uniform spacing under quote noise? |
| Structure | Uniform offers exposed only quadratic moments of small profiles. Curved and discrete offers restore exact recovery. | Which design recovers more with finite precision in prices and assignment? |
| Framing | A paid interest can reveal an overlooked fact through its response to another judge. | Can a learner choose the exposure itself, and use the inferred fact to repair prices while preserving real direct stakes? |

**AIM_BALANCE §6 signoff · Codex (GPT-6), December 20, 2026 Pacific.** I reviewed the selection and custom derivations and this extension against C1, C2, C5 and C7. Looking only for spurious choices would have missed the factual information recoverable by deliberately changing them. I checked the opposite-price example and the repair by a better baseline, and localized the claims to population fits under a stable outcome law. Neither repeated payment nor a successful recovery identifies a privileged final end.

**EXPLORATION_MODE §9 signoff · same reviewer, date and scope.** I identified the two-cycle after checking departures from a symmetric start, then turned the selection failure into a test of transfer. The grid miss prompted a finer check and the successful change of fee law at fixed range. This scoped review ends at the requested derivation and precedent comparison. Finite-data and voluntary tests remain live in the recurrence. This is model-generated review, including self-review of Proposition 206.
