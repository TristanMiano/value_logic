# What should count as the same lesson learned twice?

P7-C004 · Codex (GPT-6) · [Round](record.md). Tristan asked for rigorous checks across runs of each teacher, including the hidden layers. Three questions require different evidence.

**Would the networks place the same boards near one another?** [Kornblith et al.](https://proceedings.mlr.press/v97/kornblith19a) motivate linear centered kernel alignment (CKA) across initializations. Permuting units or rotating and uniformly rescaling an activation space preserves this measure. [Murphy, Zylberberg and Fyshe](https://arxiv.org/abs/2405.01012) demonstrate the risk of high alignment even in independent noise with many dimensions. Use the diagonal-free, U-centered variant, check it against a literal matrix calculation, and include scrambled row identities, random weights, shuffled rewards and different teachers on the same inputs. Its numerator uses the unbiased HSIC construction under independent sampling. The ratio is not an unbiased population estimate. Report it as a measure on the shared evaluation sample.

**Which changes matter?** [Davari et al.](https://arxiv.org/abs/2210.16156) show how geometric similarity can be sensitive to unusual examples or transformations that preserve separability. [Ding, Denain and Steinhardt](https://arxiv.org/abs/2108.01661) make the case for grounding similarity measures in functional tests. [Harvey, Lipshutz and Williams](https://arxiv.org/abs/2411.08197) connect geometry to linear decoding under specific task distributions. The present problem gives us *actual* downstream goals. Measure both ordinary activations and the changes that the student's choice can control. Compare prices and decisions at a fixed student budget. A stable average could conceal different choices or changes of beneficiary. Also look for useful consistency confined to the decision-relevant part of a variable code.

**Could another learner read it?** [Bansal et al.](https://proceedings.neurips.cc/paper/2021/hash/01ded4259d101feb739b06c399e9cd9c-Abstract.html) connect layers of separately trained models by a trained interface. Try a direct reader transplant and a mapping trained only to translate the hidden states on other boards. Preserve the reader and test on held-out positions. Test the reverse direction, the corresponding native performances and translations across different rewards. Success with a trained translator is weaker evidence for a common coordinate system than a successful direct transplant. Assessing how strongly these distinctions constrain a research claim follows the motivation of [D'Amour et al.](https://arxiv.org/abs/2011.03395) on different solutions passing similar tests.

**Self-review.** These sources motivate the measurements. None establishes stability or variability for this board experiment. [The record](record.md) covers both the chance to recover a consistent lesson and the risk of mistaking a shared input format, the action of a reader or a population mean for convergence of representations.

## Two calculations that matter for the experiment

**Fast check of geometry.** For ordinary column-centered matrices $`X,Y`$ with $`m>3`$ aligned rows define $`r_i=\|X_i\|^2`$ and $`s_i=\|Y_i\|^2`$. The inner product of the two U-centered Gram matrices equals

```math
 A(X,Y)=\|X^\top Y\|_F^2
   -\frac{m}{m-2}\sum_i r_i s_i
   +\frac{\sum_i r_i\sum_i s_i}{(m-1)(m-2)} .
```

To verify, remove the diagonals. The remaining row sums are $`-r,-s`$ since we centered. Their total sums are minus the traces. U-centering is the orthogonal projection of hollow symmetric matrices onto the subspace with zero row sums, subtracting each pair of row sums divided by $`m-2`$ and adding the total divided by $`(m-1)(m-2)`$ off the diagonal. The correction is orthogonal to every hollow matrix with zero row sums by direct summation. Apply the projection once inside the inner product. Removing the diagonals already cost $`\sum r_i s_i`$. The row terms cost another $`2\sum r_i s_i/(m-2)`$. The last term remains as displayed. Normalize by $`\sqrt{A(X,X)A(Y,Y)}`$ when both are positive. Mask degeneracies. Check against the direct quadratic calculation.

**The part that can reverse a choice.** A ridge student trained on feature differences $`X`$ and task labels $`Lz`$ predicts on a new difference $`q`$ the scalar $`u^\top z`$ with

```math
 u^\top=q^\top(X^\top X+\lambda I)^{-1} X^\top L.
```

For the same student taught with a new run let the vector be $`w`$. Under a spherical normal on stakes and nonzero vectors, the two decisions disagree with probability $`\theta/\pi`$, where $`\theta`$ is the angle between $`u,w`$. Projecting onto their plane gives uniform direction and disagreements of total angle $`2\theta`$. Collinear limits agree. If a prediction vanishes, random independent tie breaking gives disagreement one half. Thus a transportable prediction concerns the angle **after fitting the downstream reader**. One can estimate the angle on the representation's unlabelled query rows before seeing any query payoffs.

For a consequence change $`v`$, the difference of expected gains is at most $`2\|v\|\sin(\theta/2)/\sqrt{2\pi}`$ by [the binary formula](menus.md) and Cauchy–Schwarz for nonvanishing predictions. For a fixed finite task panel, forecasts from each row of the two score matrices under fresh mixtures of the columns can be compared with actual disagreements on each column. The two distributions of stakes are different, so success there is an empirical question. If a difference lives only on spare labels or an approximately common positive rescaling, the actions can be stable with visibly different hidden features. An identical geometry on positions can also hide small, unstable differences between moves. Report stability of the code and stability of the capability separately.
