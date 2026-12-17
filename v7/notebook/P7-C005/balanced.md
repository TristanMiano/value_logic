# When do two value forecasts account for a whole hidden representation?

P7-C005 · Codex (GPT-6) · [Repair design](repair_plan.md) · [Measurements](spectrum.py)

Use row vectors for input. Suppose a chain of four linear maps has learned an input-to-output product $`B=W_1 W_2 W_3 W_4`$. Let $`H_j=W_1\cdots W_j`$, and suppose the maps balance at each internal interface,

```math
W_i^\top W_i=W_{i+1}W_{i+1}^\top .
```

These are strong conditions on the factors. Alignment under them is a useful theoretical benchmark.

**Layer prediction.** For any matrix $`X`$ of centered states or move differences, the Gram matrix at layer $`j`$ is

```math
XH_j H_j^\top X^\top = X(BB^\top)^{j/4}X^\top .
```

In particular, if $`B=U\Sigma V^\top`$ is a compact singular value decomposition, the $`r`$ columns $`XU\Sigma^{j/4}`$ suffice for that geometry, with $`r`$ the rank of the teaching map. A two-output teacher has $`r\le 2`$. The two scores themselves carry those directions. Their metric can differ.

*Proof.* Start from the last factor in $`H_j H_j^\top`$. Substitute its neighbor's Gram matrix by balance. Repeatedly use $`W(W^\top W)^kW^\top=(WW^\top)^{k+1}`$. This yields $`H_j H_j^\top=(W_1W_1^\top)^j`$, including $`BB^\top=(W_1W_1^\top)^4`$. Uniqueness of the positive semidefinite fourth root proves the formula, even for singular factors. The decomposition gives a realization. If the predicted scores are available, multiplying them by $`V\Sigma^{j/4-1}`$ recovers it on the nonzero spectrum. Biases of affine layers disappear in differences or after centering. Uniform scaling by a positive layer constant leaves CKA unchanged.

**Which readers are interchangeable?** Let the training and query features be $`XH_j`$ and $`ZH_j`$. Positive ridge cost $`\lambda`$ gives fitted query predictions

```math
ZH_j H_j^\top X^\top
\left(XH_j H_j^\top X^\top+\lambda I\right)^{-1}Y.
```

The predicted geometry therefore determines actual decisions under a fixed penalty. If the penalty is proportional to mean *per-coordinate* energy as here, reducing the number of coordinates also changes it. The direct-score rival is allowed to use its own dimension at the same stated penalty rule. We report prediction agreement empirically. Large CKA alone cannot guarantee it, particularly at near-tied moves.

**What justifies balance?** With a differentiable loss of the product and ordinary continuous gradient flow, two adjacent matrices $`A,C`$ have velocities $`-GC^\top`$ and $`-A^\top G`$, where $`G`$ is the loss gradient in the local product $`AC`$. Thus $`A^\top A-CC^\top`$ has zero derivative. Very small starting factors give small initial differences. This does not guarantee a good fitted product. With Adam, masked training, biases, discrete steps or nonlinearities there is no implication from this calculation that the learned maps balance. For the linear fits we project onto the exposed output columns, omitting arbitrary untrained padding. We test the prediction from the final product and compare separately with directly fitting the visible labels.

**Precedents.** [Saxe, McClelland and Ganguli](https://web.stanford.edu/~jlmcc/papers/SaxeMcCGanguli19MathTheorySemCog.pdf) and their [supplement](https://web.stanford.edu/~jlmcc/papers/SaxeMcCGanguli19Supplement.pdf) already derive invariant representation geometry for minimum-norm solutions and study the effects of initial scale. See also [Du, Hu and Lee](https://papers.neurips.cc/paper_files/paper/2018/hash/fe131d7f5a6b38b23cc967316c13dae2-Abstract.html) on balance under gradient flow and [Arora et al.](https://papers.neurips.cc/paper_files/paper/2019/file/c0c783b5fc0d7d808f1d14a6e9c8280d-Paper.pdf) on deep matrix factorization. This is a reconstruction for the current comparison. The question here is which judgments reproduce across independent samples and whether changing the teaching interest improves the actions of a different learner.
