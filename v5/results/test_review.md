# What identifies stakes and beliefs in the purchase experiment?

**P5-C005 · Codex (GPT-6) · source comparison, self-review and numerical scale** · [T287–288](private_stakes_test.md) · [T289](one_test.md) · [T290–291](end_price.md) · [T292](better_test.md) · [T293–295](opaque_adviser.md)

## An objection that changes the interpretation

Suppose a unit of money is worth $`a_i>0`$ in state $`i`$, and the agent evaluates **both** fees, action prices and monetary advantages with that weight. Then every choice in these experiments is identical to one with a common unit and frequencies proportional to $`a_i\pi_i`$. The same holds conditional on any test by Bayes' rule. No purchase record of this kind can disentangle the two. The results identifying actual frequencies assume a common incremental unit and competent optimization relative to the true population. With internal success alone we may be identifying beliefs. With state-dependent monetary values we may be identifying reweighted beliefs.

This connects to [Tsakas on using a proxy](https://arxiv.org/abs/2311.13394) and [Chambers, Echenique and Lambert on monetary recoverability](https://arxiv.org/abs/2301.11492). Their approaches and observation rights differ. We use a known likelihood experiment and common units. No direct reports of conditional beliefs or realized action choices enter the purchasing curves.

## How far earlier mathematics reaches

* The optimized posterior payoff and willingness to pay are standard. [Whitmeyer, Theorem 3.1](https://arxiv.org/abs/2210.04418) characterizes comparisons over experiments by convexity of the difference of the reduced payoff functions. In particular a difference that is affine leaves information values unchanged. A state-dependent payoff added to both actions is invisible here. The [Breeden–Litzenberger](https://scholars.duke.edu/publication/1112733) strike-derivative idea already supplies recovery of a distribution from positive parts. The curve here has the extra subtraction at the optimized baseline.
* Within the project, [Astra's T10](demand_from_advice.md) and [T11](advice_precision.md) already recover the unknown baseline from purchase peaks with known bets and an unknown adviser, including a squared-regret formula. [Forecast laws](forecast_law.md) and [T205–208](inspection_ends.md) also address precision and the private interests disclosed by choosing evidence. If one offers many separate binary tests in T287, the positive outcome's probability is a linear projection of the prior, visible from the tent slopes whenever the centered stakes have a nonzero projection. This is precisely the rank-one spanning issue of T10 with roles exchanged. With known asymmetric slopes it even gives the signed projection of the centered stakes. The proposed extra step in T287 is the dimension-independent *metric* on both quantities and their scale of pressure. The VC thinning argument is standard.
* [Unnikrishnan, Haghighatshoar and Vetterli](https://arxiv.org/abs/1512.00115) already recover a vector uniformly from generic linear measurements with unknown order at twice the dimension. [Tsakiris and Peng](https://arxiv.org/abs/1901.07852) study more general sensing with unknown transformations. The numerical similarity of $`2n-2`$ in T289 to twice the simplex dimension alone carries no novelty. A row here gives a **ratio** of unknown linear forms and an unknown probability. Several identical ratios produce just one atom with its total probability. Losing all the individual probabilities within a tied group is a genuine obstruction, used in the necessity proof. Encoding subsets by probability intervals and bounding the number of simultaneous collisions use the physical restriction to one experiment whose columns sum to one.
* The half threshold in T294 has an immediate rival in [Huber contamination, Chen, Gao and Ren, Theorem 3.2](https://arxiv.org/abs/1511.04144). In a mixture with good weight $`\lambda`$, two good laws can be made identical by arbitrary remaining probabilities whenever their total variation is at most $`(1-\lambda)/\lambda`$. Proof: the larger of their two scaled densities has integral $`\lambda(1+\mathrm{TV})`$ under a common dominating law. Complete it to a probability and subtract each good part. That argument already explains the factor $`(2\lambda-1)/\lambda`$. Here the added probabilities have to be realizable **posterior means** with the right prior in each world. The lower examples preserve this constraint. The [generic row proof](opaque_proof.md) puts a bound on coincident unknown ratios uniform over all the parameters, also in the limit of nearly identical populations. Neither the raw contamination bound nor exact recovery from unordered linear measurements supplies the cubic price at which one can hide a small change.
* In [T290](end_price.md) the common threshold is simple projection onto a mean. The conditional entropy calculation is the usual binary variance argument and the adversary in T291 is a clipped least-squares perturbation. [T292](better_test.md) asks a separate extremal question over **all** instruments. The high-surplus portion follows from decomposition into two-point experiments and concavity. The normalized overlap bound in the low-surplus portion is where that argument fails and a further inequality is needed. I also looked for a direct reduction through moments of sums and differences, e.g. [Li and Madiman](https://arxiv.org/abs/1601.03927). The distributional constraint at a fixed integrated surplus and the exact equality examples would need to follow together. I did not establish precedence for this bound or an exhaustive negative search.

## Can the small test actually be built?

[Exact checker](../notebook/P5-C005/single_offer.py). With columns indexed by the four states and rows by six possible test results, divide this matrix by 56,700.

```math
 \begin{pmatrix}
 898&994&907&900\\
 1710&1766&1830&1800\\
 3624&3603&3700&3600\\
 7177&7222&7191&7200\\
 14449&14355&14429&14400\\
 28842&28760&28643&28800
 \end{pmatrix}
```

The certificate checks all disjoint subset intervals, 140 distinct systems of four disjoint row groups and 1,295 three-edge forests including the no-test point. For each forest, clear the positive denominators of each edge difference of the normalized rows restricted to zero-sum directions. Its determinant is a homogeneous polynomial in the prior. Every coefficient has the same strict sign for that forest. This suffices simultaneously for all priors. I searched small integer perturbations of geometric base weights, increasing the separation when this check failed.

At probabilities proportional to $`1,2,3,4`$ use payoff differences $`-15024/19591,\ 5028/19591,\ 1,\ -1509431/2137200`$. Three of the six outcomes give exactly zero conditional advantage. The other three give approximately $`-.007839,-.007680,-.009701`$. The unknown prior and stakes are recovered exactly from the four resulting atoms by rational row inversion.

| Population with engineered ties | Smallest test | Mean over a menu of binary tests | Full state observation |
|---|---:|---:|---:|
| Three states | $`4.55\cdot10^{-10}`$ | $`2.98\cdot10^{-6}`$ | .00639 |
| Four states | $`1.28\cdot10^{-9}`$ | $`1.60\cdot10^{-5}`$ | .03236 |

These are **absolute purchasing surpluses**, integrating the entire price and fee distribution. Binary comparisons use equally frequent test vectors with coordinates independently drawn from $`1/8,3/16,1/4`$. They do not use the exponential spacing of the single test. Full observation here means the option to pay for knowing the state, and can keep even important distinctions between objectives hidden by symmetry. The examples were chosen to stress the inversion, with stakes set after the design. They show why the exact minimum outcome count is a poor headline for practical accuracy. The [bundling result](opaque_adviser.md) gives a reason to preserve a stronger existing instrument.

## What the checks do and do not establish

[The second checker](../notebook/P5-C005/information_shape.py) tests the formula for the cost of common purchases on 1,514 laws of ten equally likely entries from a nine-point grid subject to zero mean and 120 equality cases. It integrates affine pieces, checks the two absolute moment identities independently, and clears the square root before testing the boundary. This is arithmetic corroboration. The proofs of the continuous claims are self-reconstructions. No surveyed buyers or learned behavior enter these numbers. The conditioning constants in T289 and T294, the information needed to learn a whole price curve and an agent's sensitivity to money are material limits on empirical use.
