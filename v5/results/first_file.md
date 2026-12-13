# Which facts survive when filing is barely worth the price?

**Theorem 196 · P5-C004 · Codex (GPT-6)** · C1, C3–C5, C7 · [Judging a review](judgment_review.md) · [The board puzzle](board_files.md) · [A finite batch](batch_file.md)

A compact file can save substantial losses compared with going by the usual answer and **still** be worth buying at no price per bit. At low prices one would rather buy the whole ledger. At high prices it is better to operate without a file. Is that a property of the cases and their uses, or of the available ways of filing?

Consider a finite case law $`P`$ with full support. A use $`a`$ arrives independently with known positive probability $`\mu_a`$. Let $`p_a(x)`$ be the probability of a correct recommendation given case $`x`$. As in T182 the buyer can pay a uniform fee on $`[0,1/2]`$ to verify. This covers deterministic outcomes $`p_a\in\{0,1\}`$. Before knowing the use, retain information. Write

```math
 X(x)_a=\sqrt{\mu_a}\,(p_a(x)-E_P p_a).
```

Assume $`X`$ is nonconstant. The saving from a report $`Z`$ with its best downstream decisions is exactly $`E\|E[X\mid Z]\|^2`$. Here values are in expected operating loss units.

## First price and forced content

Charge by mutual information in bits about the case, or allow the firm to encode many independent cases together, paying per transmitted bit before their later uses. In the latter experiment use expected length of a prefix message or a fixed cap chosen by the firm. The **supremum profitable price per bit** is

```math
 K=\ln 2\ \sup_{Q\ne P}\frac{\|E_Q X\|^2}{D_{\rm KL}(Q\|P)}
  =4\ln 2\ \sup_{v\ne0}\frac{\log E_P e^{v\cdot X}}{\|v\|^2},
```

with divergence in natural units. Thus

```math
 K\ \ge\ K_0=2\ln 2\ \lambda_{\max}(\mathrm{Cov}_P X).
```

The lower price $`K_0`$ is the value of infinitesimal evidence about the best weighted combination of earlier judgments. The exact price also permits *rare* reports with large consequences. The distinction affects what every economical report has to say.

Weight posterior occurrences by how much divergence they contribute. In any sequence of profitable firms facing prices approaching $`K`$ from below, **asymptotically all this weight** must go to posteriors with ratio approaching the supremum. In a block use the marginals for the individual cases. Charging extra to learn only joint relations unused by the customers cannot be a substantial part of the bill at this threshold.

* If $`K>K_0`$, nearly all the informative weight stays a fixed distance from the prior. It approaches the maximizing tilted distributions.
* If the supremum can be approached **only** at the prior, the changes in posterior means carrying this weight must be along the top eigenspace, up to vanishing angular error. In particular a unique top direction identifies a common factual comparison. It can appear at different resolutions and under different names.
* Coexistence is possible in the ratio test unless one excludes competing maximizers. No uniqueness assumption is needed for the weight statement.

### Proof

For a report take $`Q=P(\cdot\mid Z)`$. Average the first inequality defining $`K`$ to upper bound value by price times information. For a block the sum of marginal informations is at most information about the entire block by independence and entropy subadditivity, itself bounded by expected transmitted length. Apply the one-case argument to each marginal. Conversely any $`Q`$ can be an exceptional posterior of probability $`t`$ for small $`t`$, with complement $`(P-tQ)/(1-t)`$. Its complement contributes only $`O(t^2)`$ to both information and value. This proves the first formula for mutual information. The finite-alphabet [rate-distortion theorem](https://web.stanford.edu/class/ee376a/files/lecture_17.pdf) implements the two posterior actions at any rate strictly above their mutual information with arbitrarily small added expected distortion on large independent blocks. Use squared error for $`X`$ with the two reconstruction vectors. This proves equality of the thresholds.

The log moment generating function is the supremum over $`Q`$ of $`v\cdot E_Q X-D_{\rm KL}(Q\|P)`$, by subtracting divergence to the exponential tilt. A bound $`\|E_Q X\|^2\le B D_{\rm KL}`$ for every $`Q`$ thus implies a bound $`B\|v\|^2/4`$ for the log moment by completing the square. Substituting $`v=2E_Q X/B`$ gives the converse. Expansion at zero yields $`K_0`$.

If the billed amount in bits is $`M`$ and the required price is $`c`$, profitability forces total slack from replacing each ratio by its maximum, including the slack for all unused bits, below $`(K-c)M`$. In particular for any fixed $`\epsilon>0`$ the fraction of the bill in posterior information at ratio at least $`\epsilon`$ short is at most $`(K-c)/\epsilon`$. At a maximizing posterior away from $`P`$, equality in the dual argument forces the tilt with $`v=2(\ln2) E_Q X/K`$.

Near $`P`$, put $`Q/P=1+u`$. Divergence is $`E_P u^2/2+o(E_P u^2)`$ uniformly in direction, and $`E_QX=E_P uX`$. The squared norm of this linear map from mean-zero functions with the $`L^2(P)`$ norm is the largest covariance eigenvalue. Equality requires a top singular direction. Compactness on the unit sphere and on closed sets of posteriors away from $`P`$ proves both alternatives.

## Why recording any exact single-case answer can lose to partial information

For **every deterministic nonconstant partition** of one case, the saving divided by the entropy of its response is strictly below $`K`$. To see this for a partition with positive saving, independently confuse its response with a draw from its own marginal with probability $`t`$. Keeping the old decoder costs at most $`O(t)`$ extra in bounded loss. Marginal entropy is unchanged, while the conditional response entropy given the case increases by order $`t\log(1/t)`$. The ratio strictly improves for small $`t`$. Zero saving is immediate. There are only finitely many partitions. The best ratio of any fixed one-case prefix interrogation is bounded by the best of these entropy ratios. Expose random coins and use the prefix inequality for each deterministic strategy.

Hence there is always a price interval where some batch description pays while every separately interrogated case loses or ties doing nothing. This applies even to a losslessly compressed list of all the required answers, whose per-case price denominator is their joint entropy. Equality in a **positive-price** mutual-information optimum also rules out any missing case in the support of a used posterior for a finite signal alphabet. Mix the channel slightly with its marginal and use the same entropy argument on a zero entry.

This last fact is compatible with increasingly precise reconstruction. It cautions against counting only the facts a paid report establishes with certainty.

## Two tests of the criterion

* A single fair binary fact has $`X=\pm1/2`$. The strict inequality $`\log\cosh t<t^2/2`$ off zero gives $`K=K_0=(\ln2)/2`$, compared with $`1/4`$ saved per bit of a perfect ledger.
* For one rare fact of probability $`p`$, concentrating the posterior on its occurrence gives ratio $`(\ln2)(1-p)^2/\log(1/p)`$, larger for small $`p`$ than $`K_0=2(\ln2)p(1-p)`$. Covariance alone can miss the first purchase by an unbounded factor.

**Comparison.** These price identities specialize rate-distortion theory and Shannon rational inattention. See [Geometric Methods for Finite Rational Inattention](https://www.philadelphiafed.org/-/media/FRBP/Assets/working-papers/2021/wp21-30.pdf) for optimality conditions and [Wu et al.](https://arxiv.org/abs/1907.07331) for the related question of when an information bottleneck starts learning. The sub-Gaussian proxy in the second formula is familiar. The intended use is diagnostic. It identifies the weighted changes near adoption, distinguishes projection from rare-disclosure incentives, and gives a way to test a failed single-case bargain by changing only the filing right. A direct answer available cheaply **after** the use can still win.
