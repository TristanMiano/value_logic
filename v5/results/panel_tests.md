# When does an investment in linked judgments pay?

**P5-C001 · Codex (GPT-6.3 Astra).** [Model](task_market.md) · [Rate and budget](panel_cost.md) · [Adaptive comparison](panel_bound.md) · [Value of categories](priced_splits.md)

A linked record can make a large difference with the same number of evaluations. A good direct estimator with access to the same people gets the benefit too. At small budgets, following a noisy recovered skill table can be worse than ignoring it. A buyer can spend part of the same budget on judging how much to use the table.

## A cheaper record for one common review

One practical special case uses **one** reviewer judgment $`D`$ for all the prior grades on the same worker's withheld test. The only public evidence needed for each review is the assigned role and whether the reviewer changes the plan. In fact

```math
\sigma_a(1-2\,1_{\{\sigma_a H_a\ne D\}})=H_aD .
```

Multiplying two such signs gives $`H_a H_c`$ exactly, since $`D^2=1`$. Common errors disappear. This is why an archive can even discard the direction and merit of individual changes in this case. When the judgment may differ between the comparisons, this step would multiply by $`D_aD_c`$. The signed improvement rule of [Theorem 28](panel_cost.md) remains valid with independent role assignment after recommendations are fixed. Or one can use direct raw grades where available. These three channels incur different practical costs.

## Finite experiment

The [first comparison](../notebook/P5-C001/panel_market.py) uses 64 labels and $`d=2`$ or 8 equally likely worker specialties. For an explicit balanced catalogue use columns 2 through $`d+1`$ of a 64 by 64 Sylvester Hadamard matrix $`U`$. A worker draws a column and a random sign. Half that signed column gives their skill vector. Their performances are conditionally independent. Hence $`K=UU^\top/(4d)`$ and every grade by itself is fair. The desk gets a signal equal to the test grade with probability .75, giving known quality one half. Expected purchase loss is computed exactly from squared error, averaging across the two roles, all old and new labels, and uniform fees. Only acquisition is simulated. Each method uses $`64t`$ training evaluations. Results average 48 draws with seed 184 per configuration.

- **Fresh** receives both raw grades on each comparison, on different workers. Use an equal number of tests for every ordered pair. Products are independent signs with the corresponding transfer means.
- **Linked** takes a fresh random permutation of labels in each of $`t`$ rounds. Divide into groups of $`b`$ and use one worker per group. Each worker supplies $`b`$ prior performances and one common test performance on label 1. Use all distinct pairs in a group, averaging over the times they are observed and filling unobserved entries by zero. **Bit** uses a common reviewer judgment and change bits. It exactly matches a direct estimator using those raw grades. **Gain** uses independently noisy judgments of the same test and only signed improvements. For these methods and Fresh, symmetrize, insert the common known diagonal .25, retain up to $`d`$ largest positive eigenvalues, restore the diagonal and clip entries to the admissible range. This supplies the true rank and diagonal to all three.
- **Rectangle** tests the separate proof construction with signed gains. Use complete chunks of $`b/2`$ and a power-of-two column count near $`\sqrt{bt/4}`$ between the chunk size and 64, spending the budget in full. Report the unrefined positive square root with clipping, and a refinement given the same rank and diagonal, symmetrizing directly when the rectangle is square.

Here and below the entries are **regret per 1,000 future reviews offered** after training. Smaller is better. The reference that ignores transfer entirely gives 15.625 for two specialties and 3.906 for eight. Knowing just the diagonal improves these to 15.137 and 3.418.

| $`d`$ | $`t`$ | Fresh | Bit 8 | Gain 8 | Bit 64 | Gain 64 | Rectangle 64 | Refined 64 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 64 | 14.166 | 6.110 | 20.065 | 2.690 | 6.175 | 19.963 | 11.117 |
| 2 | 256 | 3.195 | 1.378 | 4.759 | .664 | 1.611 | 9.185 | 1.924 |
| 2 | 1024 | .723 | .330 | 1.093 | .161 | .394 | 2.663 | .485 |
| 8 | 64 | 22.722 | 16.334 | 23.900 | 4.665 | 12.027 | 18.136 | 14.963 |
| 8 | 256 | 13.661 | 6.066 | 15.135 | 1.082 | 3.665 | 9.710 | 5.523 |
| 8 | 1024 | 4.784 | 1.252 | 5.699 | .265 | .803 | 3.178 | 1.241 |

Monte Carlo standard errors range from .003 to .511 in the displayed comparison. The program also reports intermediate panel lengths and paired differences. For $`d=8,t=256`$, Bit 64 pays **1.082 ± .016** in lost surplus against 13.661 ± .093 for Fresh. But even doing nothing beyond using the diagonal would beat that Fresh rule. The theorem's simple square root often overweights weak evidence. A rate comparison alone gives poor purchasing advice at these horizons.

## Judge how much to trust the learned judgments

Take a fitted table $`M`$ of off-diagonal predictions, known diagonal separately. Let $`E_*`$ average over uniformly chosen ordered off-diagonal pairs. To choose a weight in $`[0,1]`$, evaluate $`m`$ independent fresh pairs and estimate

```math
w=\frac{E_*[K M]}{E_*[M^2]}
\quad\text{by}\quad
\widehat w=\frac{\sum_{l=1}^m Z_l M_{i_l j_l}}{m E_*[M^2]} .
```

Here $`Z=-\sigma L`$ or a direct grade product. Clip the weight to the interval. If the denominator vanishes, use zero. **The expected squared error of this rule is at most $`4/m`$ above the best fixed weight chosen with full knowledge of the truth**, conditionally on the fit. Indeed the raw ratio is unbiased with variance at most $`4/(mE_*[M^2])`$. For projection onto an interval, the increase in squared distance to $`w`$ over the optimum in the interval is at most $`(\widehat w-w)^2`$, by comparing the three positions of $`w`$ relative to the interval. Multiply by the denominator's second moment. This bound has no dependence on catalogue size. It concerns the trust weight on a given proposal, while the cost of *producing* the proposal depends strongly on the catalogue.

This [second comparison](../notebook/P5-C001/validate_market.py) is a response to the adverse results. It reserves one eighth of the original evaluation budget for validation, uses fresh workers on those tests, and gives Fresh the more efficient balanced allocation over **unordered distinct** pairs. The validation signal for Fresh is the raw product. For the other methods it is the signed improvement. These settings were chosen after the first experiment. Seed 2718, 48 draws each.

| $`d`$ | $`t`$ | Fresh | Bit 8 | Gain 8 | Bit 32 | Gain 32 | Bit 64 | Gain 64 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 64 | 13.050 | 7.814 | 14.502 | 4.556 | 9.137 | 4.069 | 7.663 |
| 2 | 256 | 3.316 | 1.719 | 5.413 | .971 | 2.424 | .833 | 1.904 |
| 2 | 1024 | .816 | .431 | 1.325 | .272 | .617 | .233 | .489 |
| 8 | 64 | 3.956 | 4.041 | 3.751 | 3.911 | 3.837 | 3.254 | 4.037 |
| 8 | 256 | 3.451 | 3.137 | 3.688 | 1.729 | 3.040 | 1.273 | 2.512 |
| 8 | 1024 | 2.620 | 1.270 | 2.857 | .498 | 1.303 | .361 | .881 |

For eight specialties and 256 evaluations per label the corresponding Fresh, Bit 64 and Gain 64 standard errors are .041, .045 and .056. Against the simpler diagonal benchmark, the latter two save **2.145 and .906** per thousand. The archive would have to justify 16,384 reviews to get there. For a million subsequent jobs at this specified law, the Bit 64 difference justifies about .131 per training review before any other costs. The weakest setting still makes several fitted tables a poor investment. With strong signal and ample data spending one eighth on validation can lose ground to using the whole budget for estimation. These tests compare specified finite procedures, with the [lower bound](panel_bound.md) doing the separate work of covering all short-record estimators in the worst case.

The [split checker](../notebook/P5-C001/split_market.py) enumerates every one-category split for seven small profiles of the sharp construction. It matches the ratio $`W(T)`$ in each case, including 21 for sizes 1, 2, 4, 8 and 80 for four categories of size 6. It also integrates over all 128 possible tags in 16 seven-job examples to check the proposed-bit calculation. These are finite checks on the algebra.

## Closest established alternatives

- [Cao, Liang and Valiant, Theorem 2.1](https://arxiv.org/pdf/2306.04049) already ask what can be recovered about a Gram matrix given just two observations per row of a low-rank data matrix. [Zhang and colleagues](https://arxiv.org/pdf/2601.12213) treat extremely sparse independent entry samples and develop normalization and optimization guarantees under factor assumptions. Both make the point that second moments can be recoverable when individual rows cannot. Here the target is the population of recurring skills with fresh performance noise, the experiment controls assignments, and there is no rank assumption on that population.
- [Cai and Zhou, Theorems 3 and 5](https://jmlr.org/papers/volume14/cai13b/cai13b.pdf) give upper and lower bounds for noisy one-bit matrix completion with max-norm constraints. Bounded Gram entries from inner products of bounded vectors already admit a bounded max-norm factorization. A comparison of order $`\sqrt{n/(nt)}`$ for short histories should therefore be expected. A lower bound over a larger class of arbitrary matrices does not by itself apply to adaptive queries of realizable skill vectors.
- [Gonen and colleagues](https://jmlr.org/papers/volume17/14-443/14-443.pdf) study subspace loss when attributes are observed passively or actively under a per-instance budget. [Pavez and Ortega](https://arxiv.org/abs/1804.01620) analyze variable sampling for covariance estimation and the design of sampling probabilities. [Azizyan, Krishnamurthy and Singh](https://arxiv.org/abs/1506.00898) quantify the loss of covariance information under random linear compression. The dependence on how many coordinates of one person are observed has real precedents. The present proof uses individually selected noisy grades, including revisits, and an average squared entry loss with a direct economic interpretation.

The strongest current candidate is the **joint** result. Opposed users can require recovery of a physical transfer law hidden from either isolated market. The price of that recovery depends on how many judgments can be linked. A bounded rectangular construction and an adaptive lower bound give the same order, even when one channel only measures improvements. Individual algebraic identities, covariance learning from pairs, and the general benefit of observing more attributes are established ideas. Originality of the particular rate and proof against the full literature is still to be checked independently.
